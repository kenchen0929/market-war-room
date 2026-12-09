#!/usr/bin/env python3
"""Market War Room's single entry for a pinned, public-only Agent Reach runtime."""

import argparse
import errno
from contextlib import contextmanager, nullcontext
import hashlib
import ipaddress
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from urllib.parse import parse_qsl, urlsplit
import uuid

PACKAGE = Path(__file__).resolve().parents[1]
OWNER = 'market-war-room-runtime-v1'
RELEASE_NAME = re.compile(r'^[a-f0-9]{12}-[a-f0-9]{12}$')


class RuntimeFailure(Exception):
    def __init__(self, code, message):
        self.code, self.message = code, message
        super().__init__(message)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def specification():
    spec = json.loads((PACKAGE/'runtime/upstream.json').read_text())
    if (not isinstance(spec, dict) or spec.get('repository') != 'Panniantong/Agent-Reach'
            or not re.fullmatch('[a-f0-9]{40}', spec.get('commit', ''))
            or spec.get('url') != 'https://codeload.github.com/Panniantong/Agent-Reach/tar.gz/'+spec['commit']
            or not re.fullmatch('[a-f0-9]{64}', spec.get('sha256', ''))
            or spec.get('channels') != ['web', 'github']):
        raise RuntimeFailure('INVALID_MANIFEST', 'The packaged runtime manifest is invalid.')
    for filename, key in [('dependencies.lock.txt', 'dependencies_sha256'), ('AGENT_REACH_LICENSE.txt', 'license_sha256')]:
        if digest(PACKAGE/'runtime'/filename) != spec.get(key):
            raise RuntimeFailure('INTEGRITY_FAILED', 'Packaged dependency or license hash does not match.')
    return spec


def runtime_root():
    raw = Path(os.environ.get('MWR_RUNTIME_HOME', Path.home()/'.local/share/market-war-room'))
    if not raw.is_absolute() or raw.is_symlink():
        raise RuntimeFailure('UNSAFE_PATH', 'Runtime home must be an absolute, non-symlink directory.')
    root = raw.resolve()
    # Do not claim/delete an existing home, repository, or their ancestors.
    if root in {Path.home().resolve(), PACKAGE, Path.cwd().resolve()} or root in Path.home().resolve().parents or root in PACKAGE.parents:
        raise RuntimeFailure('UNSAFE_PATH', 'Choose a dedicated runtime directory.')
    return root


def read_json(path):
    if path.is_symlink():
        raise RuntimeFailure('UNSAFE_PATH', 'Managed metadata must not be a symlink.')
    try:
        if path.stat().st_size > 65536:
            raise ValueError('large metadata')
        value = json.loads(path.read_text())
        if not isinstance(value, dict):
            raise ValueError('metadata type')
        return value
    except (OSError, ValueError):
        raise RuntimeFailure('INVALID_STATE', 'Managed metadata is missing or invalid.') from None


def write_json(path, value):
    if path.is_symlink():
        raise RuntimeFailure('UNSAFE_PATH', 'Managed metadata must not be a symlink.')
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf-8') as file:
        json.dump(value, file, indent=2)
        file.write('\n')
        temporary = Path(file.name)
    temporary.chmod(0o600)
    os.replace(temporary, path)


def owned(root, create=False):
    root = root.resolve()
    marker = root/'owner.json'
    if not root.exists():
        if not create:
            raise RuntimeFailure('NEED_SETUP', 'Run setup --yes to enable managed public research.')
        root.mkdir(mode=0o700, parents=True)
    if not marker.exists():
        if not create or any(root.iterdir()):
            raise RuntimeFailure('UNOWNED_DIRECTORY', 'Refusing a directory not created by this manager.')
        write_json(marker, {'owner': OWNER, 'root': str(root)})
    if read_json(marker) != {'owner': OWNER, 'root': str(root)}:
        raise RuntimeFailure('UNOWNED_DIRECTORY', 'Runtime ownership does not match.')
    return root


def clean_environment():
    # No tokens, cookies, proxy credentials, PYTHONPATH or account config inherited.
    allowed = ('SYSTEMROOT', 'WINDIR', 'TEMP', 'TMP', 'TMPDIR', 'LANG', 'LC_ALL')
    env = {key: os.environ[key] for key in allowed if key in os.environ}
    env.update(PATH=os.defpath, PYTHONNOUSERSITE='1', PYTHONDONTWRITEBYTECODE='1',
               PYTHONIOENCODING='utf-8', PIP_CONFIG_FILE=os.devnull)
    return env


def python_at(release):
    return release/('venv/Scripts/python.exe' if os.name == 'nt' else 'venv/bin/python')


def fingerprint(spec):
    material = spec['commit']+spec['dependencies_sha256']+digest(PACKAGE/'scripts/reach_worker.py')
    return hashlib.sha256(material.encode()).hexdigest()[:12]


@contextmanager
def lifecycle(root, create=False):
    owned(root, create=create)
    lock = root/'operation.lock'
    try:
        lock.mkdir(mode=0o700)
    except FileExistsError:
        raise RuntimeFailure('RUNTIME_BUSY', 'Another lifecycle operation is active; no retry was attempted.') from None
    try:
        yield
    finally:
        if lock.exists():
            lock.rmdir()


def remove_tree(path):
    for attempt in range(3):
        try:
            shutil.rmtree(path)
            return
        except OSError as error:
            if error.errno != errno.ENOTEMPTY or attempt == 2:
                raise


def remove_runtime(root):
    owned(root)
    try:
        # Keep ownership/lock metadata until payload removal succeeds. File
        # viewers can recreate directory metadata during recursive deletion.
        for child in root.iterdir():
            if child.name in {'owner.json', 'operation.lock'}:
                continue
            if child.is_dir() and not child.is_symlink():
                remove_tree(child)
            else:
                child.unlink()
        remove_tree(root)
    except OSError:
        if root.is_dir() and not root.is_symlink():
            write_json(root/'owner.json', {'owner': OWNER, 'root': str(root.resolve())})
        raise RuntimeFailure('REMOVE_FAILED', 'Removal was incomplete; ownership is retained. Close runtime file viewers, check permissions and retry remove --yes.') from None


def create_environment(release):
    # Reuse a supported installed interpreter; never download another Python.
    candidates = [sys.executable]+[shutil.which('python'+version) for version in ('3.13','3.12','3.11','3.10')]
    for executable in dict.fromkeys(path for path in candidates if path):
        try:
            probe = subprocess.run([executable, '-I', '-c',
                'import json,sys;print(json.dumps([sys.implementation.name,list(sys.version_info[:2]),getattr(sys,"abiflags","")]))'],
                capture_output=True, text=True, env=clean_environment(), timeout=10)
            implementation, version, abi = json.loads(probe.stdout)
            if implementation != 'cpython' or not [3,10] <= version <= [3,13] or 't' in abi:
                continue
            created = subprocess.run([executable, '-I', '-m', 'venv', str(release/'venv')],
                capture_output=True, text=True, env=clean_environment(), timeout=60)
            if created.returncode:
                raise RuntimeFailure('VENV_FAILED', 'The selected Python could not create a venv with pip.')
            return
        except (OSError, ValueError, subprocess.TimeoutExpired):
            continue
    raise RuntimeFailure('PYTHON_REQUIRED', 'Online setup needs an installed standard CPython 3.10–3.13 with venv/pip; none was installed automatically.')


def call_worker(release, request, timeout=10):
    worker = release/'reach_worker.py'
    receipt = read_json(release/'receipt.json')
    if worker.is_symlink() or digest(worker) != receipt.get('worker_sha256'):
        raise RuntimeFailure('INTEGRITY_FAILED', 'Managed worker hash does not match.')
    try:
        run = subprocess.run([str(python_at(release)), '-I', str(worker)], input=json.dumps(request),
                             capture_output=True, text=True, env=clean_environment(), cwd=release, timeout=timeout)
        if len(run.stdout) > 1_000_000:
            raise RuntimeFailure('OUTPUT_LIMIT', 'Provider output exceeded the limit.')
        result = json.loads(run.stdout)
        if not isinstance(result, dict) or not isinstance(result.get('ok'), bool):
            raise ValueError('invalid envelope')
        return result
    except subprocess.TimeoutExpired:
        raise RuntimeFailure('TIMEOUT', 'The public request exceeded its deadline; no fallback was attempted.') from None
    except (OSError, ValueError):
        raise RuntimeFailure('WORKER_FAILED', 'Managed worker did not return a valid result.') from None


def active_release(root, spec, require_enabled=True):
    owned(root)
    if not (root/'config.json').exists():
        raise RuntimeFailure('NEED_SETUP', 'No active runtime; retry setup --yes.')
    config = read_json(root/'config.json')
    name = config.get('active', '')
    if not isinstance(name, str) or not RELEASE_NAME.fullmatch(name):
        raise RuntimeFailure('INVALID_STATE', 'Invalid active runtime identifier.')
    release = root/'releases'/name
    if release.is_symlink() or release.parent.is_symlink():
        raise RuntimeFailure('UNSAFE_PATH', 'Managed releases must not be symlinks.')
    receipt = read_json(release/'receipt.json')
    if receipt.get('fingerprint') != fingerprint(spec):
        raise RuntimeFailure('UPDATE_REQUIRED', 'Run update --yes for this package/interpreter version.')
    if require_enabled and not config.get('online_enabled'):
        raise RuntimeFailure('ONLINE_DISABLED', 'Online research is disabled; setup --yes enables it.')
    return release


def install(root, spec, online_enabled=True):
    owned(root, create=True)
    releases = root/'releases'
    if releases.is_symlink():
        raise RuntimeFailure('UNSAFE_PATH', 'Managed releases must not be symlinks.')
    releases.mkdir(mode=0o700, exist_ok=True)
    release = releases/(fingerprint(spec)+'-'+uuid.uuid4().hex[:12])
    release.mkdir(mode=0o700)
    try:
        archive = release/'agent-reach.tar.gz'
        request = urllib.request.Request(spec['url'], headers={'User-Agent': 'market-war-room'})
        with urllib.request.urlopen(request, timeout=45) as response:
            payload = response.read(20_000_001)
        if len(payload)>20_000_000 or hashlib.sha256(payload).hexdigest()!=spec['sha256']:
            raise RuntimeFailure('INTEGRITY_FAILED', 'Upstream archive hash or size does not match.')
        archive.write_bytes(payload)
        create_environment(release)
        pip = [str(python_at(release)), '-I', '-m', 'pip', '--isolated', '--disable-pip-version-check']
        steps = [pip+['install', '--no-input', '--no-cache-dir', '--only-binary=:all:', '--require-hashes',
                      '--index-url', 'https://pypi.org/simple', '-r', str(PACKAGE/'runtime/dependencies.lock.txt')],
                 pip+['install', '--no-input', '--no-cache-dir', '--no-deps', '--no-build-isolation', '--no-index', str(archive)],
                 pip+['check']]
        for argv in steps:
            run = subprocess.run(argv, capture_output=True, text=True, env=clean_environment(), cwd=release, timeout=240)
            if run.returncode:
                # Installer diagnostics are private; research query/results are never logged.
                diagnostic = root/'last-install-error.log'
                if not diagnostic.is_symlink():
                    with tempfile.NamedTemporaryFile('w', dir=root, delete=False, encoding='utf-8') as log:
                        log.write(run.stderr[-12000:])
                        log_path = Path(log.name)
                    log_path.chmod(0o600)
                    os.replace(log_path, diagnostic)
                raise RuntimeFailure('INSTALL_FAILED', 'Pinned dependency/build check failed; the previous active runtime is unchanged.')
        shutil.copy2(PACKAGE/'scripts/reach_worker.py', release/'reach_worker.py')
        shutil.copy2(PACKAGE/'runtime/AGENT_REACH_LICENSE.txt', release/'AGENT_REACH_LICENSE.txt')
        write_json(release/'receipt.json', {'owner': OWNER, 'fingerprint': fingerprint(spec),
                   'commit': spec['commit'], 'version': spec['version'], 'worker_sha256': digest(release/'reach_worker.py')})
        probe = call_worker(release, {'action': 'probe'})
        if not probe.get('ok') or probe.get('version') != spec['version']:
            raise RuntimeFailure('INCOMPATIBLE_RUNTIME', 'Pinned public interfaces did not pass the import probe.')
        write_json(root/'config.json', {'active': release.name, 'online_enabled': online_enabled})
    except BaseException:
        # Only this newly allocated, manager-owned candidate is cleaned up.
        try:
            remove_tree(release)
        except OSError:
            pass  # An inactive residue is safer than masking the original failure.
        raise
    return {'ok': True, 'status': 'enabled' if online_enabled else 'disabled', 'provider': 'agent-reach', 'version': spec['version'],
            'commit': spec['commit'], 'channels': spec['channels'], 'live_access': 'not_verified'}


def validate_input(channel, action, value):
    if not value or len(value)>2000 or any(ord(c)<32 for c in value):
        raise RuntimeFailure('BAD_INPUT', 'Provide a bounded public query or URL without control characters.')
    if action == 'search':
        return value
    if channel == 'github' and re.fullmatch(r'[A-Za-z0-9][\w.-]*/[A-Za-z0-9][\w.-]*', value):
        return value
    try:
        url = urlsplit(value)
        host = (url.hostname or '').lower().rstrip('.')
        if (url.scheme != 'https' or not host or url.port not in (None,443) or url.username or url.password
                or url.fragment or '\\' in value or '%' in host or '.' not in host
                or host.endswith(('.local','.internal','.localhost','.home.arpa','.lan','.localdomain'))
                or all(part.isdigit() for part in host.split('.'))):
            raise ValueError('private/invalid URL')
        try:
            ipaddress.ip_address(host)
        except ValueError:
            pass
        else:
            raise ValueError('IP targets unsupported')
        if any(key.lower() in {'token','key','api_key','access_token','signature','sig','x-amz-signature'} for key,_ in parse_qsl(url.query)):
            raise ValueError('access-bearing query')
        if channel == 'github' and (host != 'github.com' or not re.fullmatch(r'/[A-Za-z0-9][\w.-]*/[A-Za-z0-9][\w.-]*(?:/(?:issues|pull)/[1-9][0-9]*)?/?',url.path) or url.query):
            raise ValueError('not a public GitHub target')
    except ValueError:
        raise RuntimeFailure('BAD_INPUT', 'Only public HTTPS URLs (or owner/repo for GitHub) are supported; credentials and private/IP targets are refused.') from None
    return value


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    for name in ('setup','update','remove'):
        sub.add_parser(name).add_argument('--yes',action='store_true',help='Explicitly approve this lifecycle operation')
    sub.add_parser('status')
    sub.add_parser('disable')
    doctor=sub.add_parser('doctor');doctor.add_argument('--live',action='store_true',help='Make fixed public GitHub and web read probes')
    for action in ('search','read'):
        p=sub.add_parser(action);p.add_argument('value');p.add_argument('--channel',choices=['web','github'],default='web')
        p.add_argument('--public-input',action='store_true',help='Confirm input may be shared with the public provider')
        p.add_argument('--limit',type=int,default=5);p.add_argument('--timeout',type=float,default=20)
    args=parser.parse_args(argv)
    try:
        spec=specification();root=runtime_root()
        needs_lock = args.command == 'disable' or (args.command in {'setup','update','remove'} and args.yes)
        with lifecycle(root, create=args.command in {'setup','update'}) if needs_lock else nullcontext():
            if args.command in {'setup','update','remove'} and not args.yes:
                result={'ok':True,'plan_only':True,'operation':args.command,'provider':'agent-reach','commit':spec['commit'],
                        'runtime_home':str(root),
                        'channels':spec['channels'],'notice':'Setup/update downloads reviewed upstream and locked PyPI dependencies into a dedicated environment. Public queries go to Exa, URLs to Jina, and GitHub reads to GitHub. No account or second skill is installed. Remove deletes only this manager-owned runtime. Re-run with --yes to consent.'}
            elif args.command in {'setup','update'}:
                enabled = True
                if args.command == 'update' and (root/'config.json').exists():
                    enabled = read_json(root/'config.json').get('online_enabled')
                    if not isinstance(enabled, bool):
                        raise RuntimeFailure('INVALID_STATE', 'Online enablement must be a boolean.')
                try:
                    release=active_release(root,spec,require_enabled=False)
                    if call_worker(release,{'action':'probe'}).get('ok'):
                        config=read_json(root/'config.json');config['online_enabled']=enabled;write_json(root/'config.json',config)
                        result={'ok':True,'status':'enabled' if enabled else 'disabled','changed':False,'version':spec['version']}
                    else:result=install(root,spec,online_enabled=enabled)
                except RuntimeFailure as error:
                    if error.code not in {'NEED_SETUP','UPDATE_REQUIRED','ONLINE_DISABLED'}:raise
                    result=install(root,spec,online_enabled=enabled)
            elif args.command=='remove':
                remove_runtime(root);result={'ok':True,'status':'removed'}
            elif args.command=='disable':
                owned(root);config=read_json(root/'config.json');config['online_enabled']=False;write_json(root/'config.json',config)
                result={'ok':True,'status':'disabled'}
            elif args.command=='status':
                release=active_release(root,spec,require_enabled=False);config=read_json(root/'config.json')
                result={'ok':True,'status':'enabled' if config['online_enabled'] else 'disabled','provider':'agent-reach',
                        'version':spec['version'],'commit':spec['commit'],'channels':spec['channels'],'live_access':'not_verified'}
            elif args.command=='doctor':
                release=active_release(root,spec);result=call_worker(release,{'action':'probe'})
                result['live_access']='not_verified'
                if args.live:
                    result['checks']={}
                    for channel,value in [('github','Panniantong/Agent-Reach'),('web','https://example.com')]:
                        result['checks'][channel]=call_worker(release,{'action':'read','channel':channel,'value':value,'timeout':15,'limit':1},timeout=17)
                    result['ok']=all(row.get('ok') for row in result['checks'].values())
                    result['live_access']='observed_probes_only'
            else:
                if not args.public_input:raise RuntimeFailure('PUBLIC_INPUT_REQUIRED','Confirm shareable input with --public-input; never pass private materials.')
                if not 1<=args.limit<=10 or not math.isfinite(args.timeout) or not 1<=args.timeout<=60:
                    raise RuntimeFailure('BAD_INPUT','Limit must be 1–10 and timeout 1–60 seconds.')
                value=validate_input(args.channel,args.command,args.value)
                release=active_release(root,spec)
                result=call_worker(release,{'action':args.command,'channel':args.channel,'value':value,'limit':args.limit,'timeout':args.timeout},timeout=args.timeout+2)
        print(json.dumps(result,ensure_ascii=False))
        return 0 if result.get('ok') else 1
    except RuntimeFailure as error:
        print(json.dumps({'ok':False,'error':{'code':error.code,'message':error.message}}));return 1
    except (OSError, ValueError, subprocess.SubprocessError):
        print(json.dumps({'ok':False,'error':{'code':'RUNTIME_FAILED','message':'Operation failed; no account repair or fallback was attempted.'}}));return 1


if __name__=='__main__':
    raise SystemExit(main())
