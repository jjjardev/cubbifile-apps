#!/usr/bin/env python3
# Monofile-Builder: 1
# Intent: Decode a JWT and optionally verify HS256/384/512 signatures. Token itself is never logged.
# App-Id: com.jjjardev.jwttool
# App-Version: 1.0
# Schema-Version: 1
# MinHost: 1.0
# Permissions: none
# Network: deny
# Changelog: 1.0 original Monofile-native tool (stdlib only)
# monofile-manifest: {"id":"com.jjjardev.jwttool","name":"JWT Tool","version":"1.0","minHost":"1.0","runtime":["python"],"permissions":[],"network":{"mode":"deny","allowlist":[]},"schema":{"version":1,"migrations":[{"to":1,"sql":"CREATE TABLE audit_log (id INTEGER PRIMARY KEY, action TEXT NOT NULL, fingerprint TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT (datetime('now')));"}]}}
import base64
import hashlib
import hmac
import json
import sys

try:
    import monofile
except Exception:  # host-side testing without the Monofile runtime
    monofile = None

_ALG_HASH = {"HS256": hashlib.sha256, "HS384": hashlib.sha384, "HS512": hashlib.sha512}


def _fingerprint(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()[:12]


def _log(action: str, token: str) -> None:
    if monofile is None:
        return
    try:
        monofile.db.query(
            "INSERT INTO audit_log(action, fingerprint) VALUES(?, ?)",
            [action, _fingerprint(token)],
        )
    except Exception:
        pass


def _b64url_decode(segment: str) -> bytes:
    segment = segment.strip()
    pad = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + pad)


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    secret = None
    positional = []
    i = 0
    while i < len(argv):
        if argv[i] == "--secret" and i + 1 < len(argv):
            secret = argv[i + 1]
            i += 2
        else:
            positional.append(argv[i])
            i += 1
    token = sys.stdin.read().strip() or (positional[0] if positional else "")
    if not token:
        print("usage: paste a JWT on stdin, or pass it as the argument; "
              "optional --secret <secret> verifies HS256/384/512", file=sys.stderr)
        return 2
    parts = token.split(".")
    if len(parts) != 3:
        print(f"error: expected a 3-part JWT, got {len(parts)} part(s)", file=sys.stderr)
        _log("decode-invalid", token)
        return 2
    try:
        header = json.loads(_b64url_decode(parts[0]))
        payload = json.loads(_b64url_decode(parts[1]))
    except Exception as exc:
        print(f"error: could not decode token ({exc})", file=sys.stderr)
        _log("decode-invalid", token)
        return 2
    print("header:")
    print(json.dumps(header, indent=2, ensure_ascii=False))
    print("payload:")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    alg = str(header.get("alg", "")).upper()
    if secret is None:
        print("signature: not checked (no --secret given; decode only, do not trust this token)")
        _log("decode", token)
        return 0
    digestmod = _ALG_HASH.get(alg)
    if digestmod is None:
        print(f"signature: unsupported alg {alg!r} (only HS256/HS384/HS512 can be verified here)")
        _log("verify-unsupported-alg", token)
        return 0
    signing_input = f"{parts[0]}.{parts[1]}".encode()
    expected = hmac.new(secret.encode(), signing_input, digestmod).digest()
    try:
        actual = _b64url_decode(parts[2])
    except Exception:
        print("signature: INVALID (signature segment is not base64url)")
        _log("verify-invalid", token)
        return 1
    if hmac.compare_digest(expected, actual):
        print(f"signature: VALID ({alg})")
        _log("verify-valid", token)
        return 0
    print(f"signature: INVALID ({alg})")
    _log("verify-invalid", token)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
