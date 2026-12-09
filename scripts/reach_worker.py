#!/usr/bin/env python3
"""Private managed-worker protocol; called by mwr.py, never an upstream CLI passthrough."""

import json
import os
import socket
import ssl
import sys
import urllib.error


def read_request(stream):
    # The manager allows 2,000 Unicode characters. JSON escapes can take twelve
    # ASCII characters per code point, so a byte-sized 8 KiB read is too small.
    payload = stream.read(32769)
    if len(payload) > 32768:
        raise ValueError('request exceeds protocol limit')
    request = json.loads(payload)
    if not isinstance(request, dict):
        raise ValueError('expected request object')
    return request


def execute(request):
    import certifi
    # Use the hash-locked CA bundle; never disable HTTPS verification or import host credentials.
    os.environ['SSL_CERT_FILE'] = certifi.where()
    import agent_reach
    from agent_reach.channels.web import WebChannel
    from agent_reach.channels.github import GitHubChannel
    from agent_reach.runtime.result import ReachError, classify
    from agent_reach.runtime.run import http_request

    if request['action'] == 'probe':
        return {'ok': True, 'version': agent_reach.__version__, 'channels': ['web', 'github']}
    channel, action = request['channel'], request['action']
    if channel not in {'web', 'github'} or action not in {'search', 'read'}:
        return {'ok': False, 'error': {'code': 'UNSUPPORTED_ACTION'}}
    timeout = request['timeout']
    try:
        if channel == 'web':
            backend = 'exa' if action == 'search' else 'jina'
            if action == 'search':
                items = WebChannel()._exa_search(query=request['value'], limit=request['limit'], timeout=timeout)
            else:
                items = WebChannel()._jina_read(target=request['value'], timeout=timeout)
        else:
            backend = 'github-api-anonymous'
            def public_get(path, seconds, accept='application/vnd.github+json'):
                # Never call upstream _api_get/gh: those may reuse user tokens/config.
                if not path.startswith(('/repos/', '/search/repositories?')) or '..' in path:
                    raise ReachError('BAD_INPUT', 'unsupported GitHub API path')
                try:
                    return http_request('https://api.github.com'+path, timeout=seconds,
                                        headers={'Accept': accept, 'User-Agent': 'market-war-room'})
                except urllib.error.HTTPError as error:
                    if error.code == 404:
                        raise ReachError('NOT_FOUND', 'Public GitHub resource not found') from None
                    if error.code == 429 or (error.code == 403 and error.headers.get('X-RateLimit-Remaining') == '0'):
                        raise ReachError('RATE_LIMITED', 'Anonymous GitHub limit reached') from None
                    if error.code == 403:
                        raise ReachError('PLATFORM_BLOCKED', 'Public GitHub request denied') from None
                    raise
            if action == 'search':
                items = GitHubChannel._search(public_get, request['value'], request['limit'], timeout)
            else:
                items = GitHubChannel._read(public_get, request['value'], timeout)
        cleaned = []
        for item in items[:request['limit']]:
            cleaned.append({key: str(item[key])[:50000] if item.get(key) is not None else None
                            for key in ('title', 'url', 'author', 'published_at', 'text')})
        return {'ok': True, 'provider': 'agent-reach', 'version': agent_reach.__version__,
                'channel': channel, 'action': action, 'backend': backend, 'items': cleaned,
                'scope': 'public-search-leads' if action == 'search' else 'public-material',
                'completeness_verified': False}
    except Exception as error:
        cause = error.reason if isinstance(error, urllib.error.URLError) else error
        if isinstance(cause, ssl.SSLCertVerificationError):
            return {'ok': False, 'error': {'code': 'TLS_VERIFICATION_FAILED'}}
        if isinstance(cause, socket.gaierror):
            return {'ok': False, 'error': {'code': 'NETWORK_UNAVAILABLE'}}
        mapped = classify(error)
        # Exception messages can repeat query/URL or environment data; emit code only.
        return {'ok': False, 'channel': channel, 'action': action, 'error': {'code': mapped.code}}


if __name__ == '__main__':
    try:
        data = read_request(sys.stdin)
        result = execute(data)
    except Exception:
        result = {'ok': False, 'error': {'code': 'WORKER_FAILED'}}
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(0 if result['ok'] else 1)
