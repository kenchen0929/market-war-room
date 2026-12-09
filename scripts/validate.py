#!/usr/bin/env python3
"""Validate this package offline using a documented, restricted YAML subset."""

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

IGNORED = {'.git', '.local', '.market', '.venv', '__pycache__', 'agent-team', 'dist'}
TEXT_SUFFIXES = {'.md', '.yaml', '.yml', '.html', '.json', '.txt'}


def parse_scalar(value):
    """Accept strings only; quoted strings use JSON or YAML single quoting."""
    value = value.strip()
    if not value:
        raise ValueError('empty scalar')
    if value.startswith('"'):
        parsed = json.loads(value)
        if not isinstance(parsed, str):
            raise ValueError('expected a string')
        return parsed
    if value.startswith("'"):
        if not re.fullmatch(r"'(?:[^']|'')*'", value):
            raise ValueError('invalid single-quoted string')
        return value[1:-1].replace("''", "'")
    if value[0] in '[{|>&*!#%@`' or ': ' in value or ' #' in value:
        raise ValueError('unsupported scalar syntax; quote the value')
    if value.lower() in {'null', '~', 'true', 'false'} or re.fullmatch(r'[-+]?\d+(?:\.\d+)?', value):
        raise ValueError('expected a string, not a YAML boolean, null or number')
    return value


def flat_strings(text, allowed):
    fields = {}
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        match = re.fullmatch(r'([a-z_][a-z_-]*):[ ]*(.*)', line)
        if not match or match[1] not in allowed:
            raise ValueError('unsupported field or YAML structure')
        key, value = match.groups()
        if key in fields:
            raise ValueError(f'duplicate field: {key}')
        fields[key] = parse_scalar(value)
    return fields


def entry_metadata(content):
    match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', content, re.S)
    if not match:
        raise ValueError('missing YAML frontmatter')
    fields = flat_strings(match[1], {'name', 'description', 'license'})
    if fields.get('name') != 'market-war-room':
        raise ValueError('name must be market-war-room')
    if fields.get('license') != 'MIT':
        raise ValueError('license must match the MIT LICENSE')
    description = fields.get('description', '')
    if not description.strip() or len(description) > 1024 or any(c in description for c in '<>'):
        raise ValueError('description must be nonempty, <=1024 characters, without angle brackets')
    return fields


def agent_metadata(content):
    """Only the interface mapping currently shipped by this project is supported."""
    lines = [line for line in content.splitlines() if line.strip() and not line.lstrip().startswith('#')]
    if not lines or lines[0] != 'interface:':
        raise ValueError('expected an interface mapping')
    if any(not line.startswith('  ') or line.startswith('   ') for line in lines[1:]):
        raise ValueError('interface fields must use exactly two spaces')
    fields = flat_strings('\n'.join(line[2:] for line in lines[1:]),
                          {'display_name', 'short_description', 'default_prompt'})
    for key in ('display_name', 'short_description', 'default_prompt'):
        if not fields.get(key, '').strip():
            raise ValueError(f'missing or empty interface field: {key}')
    if not 25 <= len(fields['short_description']) <= 64:
        raise ValueError('short_description must contain 25–64 characters')
    if '$market-war-room' not in fields['default_prompt']:
        raise ValueError('default_prompt must mention $market-war-room')
    return fields


def prose_lines(text):
    fence = None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            current = marker[1]
            if fence is None:
                fence = current
            elif current[0] == fence[0] and len(current) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield line


def headings(text):
    anchors, counts = set(), {}
    for line in prose_lines(text):
        match = re.match(r'^#{1,6}\s+(.+?)\s*#*\s*$', line)
        if match:
            title = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', match[1]).lower().replace('`', '')
            slug = re.sub(r'[^\w\-\s]', '', title).replace(' ', '-')
            count = counts.get(slug, 0)
            counts[slug] = count + 1
            anchors.add(f'{slug}-{count}' if count else slug)
    anchors.update(re.findall(r'<a\s+id=["\']([^"\']+)["\']\s*>', text))
    return anchors


def public_files(root):
    for path in sorted(root.rglob('*')):
        relative = path.relative_to(root)
        if not any(part in IGNORED for part in relative.parts) and (path.is_file() or path.is_symlink()):
            yield path


def validate(root):
    root = Path(root).resolve()
    errors, texts = [], {}
    required = ('SKILL.md', 'LICENSE', 'agents/openai.yaml', 'references/scope.md',
                'references/team.md', 'references/execution-limits.md',
                'references/completion.md', 'references/market-war-room-report-instructions.md',
                'references/managed-runtime.md', 'scripts/mwr.py', 'scripts/reach_worker.py',
                'runtime/upstream.json', 'runtime/dependencies.in', 'runtime/dependencies.lock.txt',
                'runtime/AGENT_REACH_LICENSE.txt', 'THIRD_PARTY_NOTICES.md')
    for name in required:
        if not (root / name).is_file():
            errors.append(f'Missing required file: {name}')
    for path in public_files(root):
        name = str(path.relative_to(root))
        if not path.resolve().is_relative_to(root):
            errors.append(f'File escapes package: {name}')
            continue
        if path.suffix not in TEXT_SUFFIXES and path.name != 'LICENSE':
            continue
        try:
            texts[path] = path.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as error:
            errors.append(f'Cannot read {name}: {type(error).__name__}')
    for path, content in texts.items():
        name = str(path.relative_to(root))
        if re.search(r'/(?:Users|home)/[\w.-]+/|[A-Za-z]:\\Users\\', content):
            errors.append(f'Personal absolute path in {name}')
        if re.search(r'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----)', content):
            errors.append(f'Possible credential in {name}')
        if path.name == 'SKILL.md' or re.fullmatch(r'SKILL\.[\w-]+\.md', path.name):
            try:
                entry_metadata(content)
            except (ValueError, TypeError) as error:
                errors.append(f'Invalid metadata in {name}: {error}')
        if name == 'agents/openai.yaml':
            try:
                agent_metadata(content)
            except (ValueError, TypeError) as error:
                errors.append(f'Invalid agent YAML in {name}: {error}')
        if path.suffix != '.md':
            continue
        for target in re.findall(r'\]\((<[^>]+>|[^\s)]+)\)', '\n'.join(prose_lines(content))):
            target = target.strip('<>')
            try:
                url = urlsplit(target)
            except ValueError:
                errors.append(f'Malformed link in {name}: {target}')
                continue
            if url.scheme or url.netloc:
                if url.scheme not in {'https', 'http', 'mailto'} or url.username or url.password:
                    errors.append(f'Unsafe link in {name}: use a public HTTP(S) or mailto destination')
                continue
            destination = (path.parent / unquote(url.path)).resolve() if url.path else path.resolve()
            if not destination.is_relative_to(root):
                errors.append(f'Link escapes package in {name}: {target}')
            elif not destination.exists():
                errors.append(f'Broken local link in {name}: {target}')
            elif url.fragment and destination.suffix == '.md' and destination in texts:
                if unquote(url.fragment) not in headings(texts[destination]):
                    errors.append(f'Missing heading anchor in {name}: {target}')
    manifest_text = texts.get(root / 'runtime/upstream.json')
    if manifest_text is not None:
        try:
            manifest = json.loads(manifest_text)
            if (manifest['repository'] != 'Panniantong/Agent-Reach'
                    or not re.fullmatch(r'[a-f0-9]{40}', manifest['commit'])
                    or manifest['url'] != 'https://codeload.github.com/Panniantong/Agent-Reach/tar.gz/'+manifest['commit']
                    or not re.fullmatch(r'[a-f0-9]{64}', manifest['sha256'])
                    or manifest['channels'] != ['web', 'github']):
                raise ValueError('unsupported source or channels')
            for filename, key in [('dependencies.lock.txt', 'dependencies_sha256'), ('AGENT_REACH_LICENSE.txt', 'license_sha256')]:
                content = texts.get(root/'runtime'/filename)
                if content is not None and hashlib.sha256(content.encode('utf-8')).hexdigest() != manifest[key]:
                    errors.append(f'Runtime integrity mismatch: {filename}')
        except (ValueError, TypeError, KeyError):
            errors.append('Invalid managed runtime manifest')
    license_text = texts.get(root / 'LICENSE', '')
    if (root / 'LICENSE').is_file() and not all(part in license_text for part in
                               ('MIT License', 'Permission is hereby granted, free of charge,',
                                'The above copyright notice and this permission notice',
                                'THE SOFTWARE IS PROVIDED "AS IS"')):
        errors.append('LICENSE does not contain the expected MIT notice')
    en, zh = root / 'SKILL.md', root / 'SKILL.zh-TW.md'
    if en in texts and zh in texts:
        try:
            if entry_metadata(texts[en]) != entry_metadata(texts[zh]):
                errors.append('English and Traditional Chinese entry metadata differ')
        except ValueError:
            pass  # Already reported per file.
    return errors


def main():
    if len(sys.argv) > 2:
        print('Usage: python3 scripts/validate.py [package-directory]', file=sys.stderr)
        return 2
    root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]
    errors = validate(root)
    for error in errors:
        print(f'ERROR: {error}', file=sys.stderr)
    if errors:
        return 1
    print('Package checks passed (metadata, public files, local links/anchors, portability, MIT notice).')
    print('No research, network, browser or comprehensive security/license audit was performed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
