"""Opt-in anonymous OAuth consent interoperability check against an authorized MCP.

Registers one public verification client, follows the actual consent form, invokes
only reference tools, refreshes its grant and revokes it. No citizen account,
complaint, model call or external message is created. Tokens remain in memory.
This does not establish a ChatGPT workspace connection or real citizen login.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import secrets
from urllib.parse import parse_qs, urlencode, urlsplit

import httpx


class VerificationError(Exception):
    """Only a fixed stage name; never attach a response body or credential."""


def bare_origin(value):
    url = urlsplit(value)
    if (url.scheme != 'https' or not url.hostname or url.username or url.password
            or url.path not in {'', '/'} or url.query or url.fragment):
        raise argparse.ArgumentTypeError('Use an authorized bare HTTPS origin')
    return value.rstrip('/')


def run_verification(client, origin):
    origin = bare_origin(origin)
    resource = origin + '/mcp'
    callback = 'http://127.0.0.1:49189/oauth/callback'
    checks = []
    live_tokens = []
    endpoints = {}
    client_id = None

    def check(condition, stage):
        if not condition:
            raise VerificationError(stage)
        checks.append(stage)

    def endpoint(value):
        url = urlsplit(value)
        if url.scheme + '://' + url.netloc != origin or url.fragment or url.username or url.password:
            raise VerificationError('discovery_endpoint_origin')
        return value

    def rpc(token, method, params, request_id=1, expected=200):
        response = client.post(resource, headers={
            'Authorization': 'Bearer ' + token,
            'Accept': 'application/json, text/event-stream',
            'MCP-Protocol-Version': '2025-03-26',
        }, json={'jsonrpc': '2.0', 'id': request_id, 'method': method, 'params': params})
        check(response.status_code == expected, 'mcp_' + method.replace('/', '_') + '_http_' + str(expected))
        return response.json() if response.status_code == 200 else None

    try:
        response = client.get(origin + '/.well-known/oauth-authorization-server')
        check(response.status_code == 200, 'authorization_discovery')
        metadata = response.json()
        endpoints = {key: endpoint(metadata[key]) for key in [
            'authorization_endpoint', 'registration_endpoint', 'token_endpoint', 'revocation_endpoint'
        ]}
        check('S256' in metadata.get('code_challenge_methods_supported', []), 'pkce_s256_advertised')
        protected = client.get(origin + '/.well-known/oauth-protected-resource/mcp')
        check(protected.status_code == 200 and protected.json()['resource'] == resource, 'resource_discovery')
        response = client.post(resource, headers={'Accept': 'application/json, text/event-stream'},
                               json={'jsonrpc': '2.0', 'id': 1, 'method': 'tools/list', 'params': {}})
        check(response.status_code == 401, 'unauthenticated_tools_denied')
        registration = client.post(endpoints['registration_endpoint'], json={
            'client_name': 'Nivaran protocol deployment verification', 'redirect_uris': [callback],
            'token_endpoint_auth_method': 'none', 'scope': 'reference',
            'grant_types': ['authorization_code', 'refresh_token'], 'response_types': ['code'],
        })
        check(registration.status_code == 201, 'public_client_registration')
        client_id = registration.json()['client_id']
        verifier = secrets.token_urlsafe(48)
        challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
        state = secrets.token_urlsafe(24)
        authorization = client.get(endpoints['authorization_endpoint'], params={
            'client_id': client_id, 'redirect_uri': callback, 'response_type': 'code', 'scope': 'reference',
            'code_challenge': challenge, 'code_challenge_method': 'S256', 'resource': resource, 'state': state,
        })
        check(authorization.status_code in {302, 303, 307}, 'authorize_redirect')
        consent_url = endpoint(authorization.headers['location'])
        page = client.get(consent_url)
        check(page.status_code == 200, 'consent_form')
        nonce = re.search(r'name="csrf" value="([^"]+)"', page.text)
        check(bool(nonce) and 'Continue anonymously' in page.text, 'anonymous_consent_available')
        consent = client.post(consent_url, data={'mode': 'anonymous', 'csrf': nonce.group(1)})
        check(consent.status_code == 303, 'anonymous_consent_completed')
        redirect = urlsplit(consent.headers['location'])
        check(redirect.scheme + '://' + redirect.netloc + redirect.path == callback, 'registered_callback_preserved')
        parameters = parse_qs(redirect.query)
        check(parameters.get('state') == [state], 'client_state_preserved')
        grant = {'grant_type': 'authorization_code', 'client_id': client_id, 'code': parameters['code'][0],
                 'code_verifier': verifier, 'redirect_uri': callback, 'resource': resource}
        exchange = client.post(endpoints['token_endpoint'], data=grant)
        check(exchange.status_code == 200, 'authorization_code_exchange')
        token = exchange.json()
        live_tokens.extend([token['access_token'], token['refresh_token']])
        replay = client.post(endpoints['token_endpoint'], data=grant)
        check(replay.status_code == 400, 'authorization_code_replay_denied')
        listing = rpc(token['access_token'], 'tools/list', {})
        names = {item['name'] for item in listing['result']['tools']}
        check({'get_categories', 'get_departments', 'get_locations'} <= names, 'reference_tools_discovered')
        categories = rpc(token['access_token'], 'tools/call', {'name': 'get_categories', 'arguments': {}}, 2)
        check(not categories.get('error') and not categories['result'].get('isError'), 'live_category_tool')
        value = categories['result'].get('structuredContent')
        if value is None:
            value = json.loads(next(item['text'] for item in categories['result']['content'] if item['type'] == 'text'))
        count = len(value['categories'])
        check(count > 0, 'nonempty_live_catalog')
        refreshed = client.post(endpoints['token_endpoint'], data={
            'grant_type': 'refresh_token', 'client_id': client_id, 'refresh_token': token['refresh_token'],
            'scope': 'reference', 'resource': resource,
        })
        check(refreshed.status_code == 200, 'refresh_exchange')
        rotated = refreshed.json()
        live_tokens.extend([rotated['access_token'], rotated['refresh_token']])
        rpc(token['access_token'], 'tools/list', {}, expected=401)
        rpc(rotated['access_token'], 'tools/list', {}, 3)
        revoked = client.post(endpoints['revocation_endpoint'], data={
            'client_id': client_id, 'token': rotated['access_token'], 'token_type_hint': 'access_token',
        })
        check(revoked.status_code == 200, 'access_revocation')
        rpc(rotated['access_token'], 'tools/list', {}, expected=401)
        refresh_after_revoke = client.post(endpoints['token_endpoint'], data={
            'grant_type': 'refresh_token', 'client_id': client_id, 'refresh_token': rotated['refresh_token'],
            'scope': 'reference', 'resource': resource,
        })
        check(refresh_after_revoke.status_code == 400, 'revoked_family_refresh_denied')
        return {'passed': True, 'checks': checks, 'tool_count': len(names), 'category_count': count,
                'scope': 'Public anonymous OAuth consent/PKCE, reference tool, refresh and revoke; no account login, complaint or model call',
                'actual_chatgpt_connection_verified': False,
                'registration_note': 'One verification client metadata record remains; issued access/refresh grants revoked.'}
    finally:
        # Best-effort revocation also runs after any intermediate verification failure.
        if client_id and endpoints.get('revocation_endpoint'):
            for token in live_tokens:
                try:
                    client.post(endpoints['revocation_endpoint'], data={'client_id': client_id, 'token': token})
                except httpx.HTTPError:
                    pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--origin', type=bare_origin, required=True)
    parser.add_argument('--allow-anonymous-consent', action='store_true', required=True,
                        help='Explicitly permit registration and one synthetic anonymous consent grant')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        with httpx.Client(timeout=30, follow_redirects=False, trust_env=False) as client:
            report = run_verification(client, args.origin)
    except VerificationError as error:
        report = {'passed': False, 'failed_stage': str(error)}
    except (httpx.HTTPError, ValueError, KeyError, TypeError, StopIteration) as error:
        report = {'passed': False, 'failure_class': type(error).__name__}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    raise SystemExit(not report['passed'])


if __name__ == '__main__':
    main()
