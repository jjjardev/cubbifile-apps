#!/usr/bin/env python3
# Monofile-Builder: 1
# Intent: Hash and encode text from stdin (md5/sha1/sha256/sha512, base64, hex). Input itself is never logged.
# App-Id: com.jjjardev.hashtool
# App-Version: 1.0
# Schema-Version: 1
# MinHost: 1.0
# Permissions: none
# Network: deny
# Changelog: 1.0 original Monofile-native tool (stdlib only)
# monofile-manifest: {"id":"com.jjjardev.hashtool","name":"Hash Tool","version":"1.0","minHost":"1.0","runtime":["python"],"permissions":[],"network":{"mode":"deny","allowlist":[]},"schema":{"version":1,"migrations":[{"to":1,"sql":"CREATE TABLE audit_log (id INTEGER PRIMARY KEY, action TEXT NOT NULL, fingerprint TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT (datetime('now')));"}]}}
import base64
import hashlib
import sys

try:
    import monofile
except Exception:  # host-side testing without the Monofile runtime
    monofile = None

MODES = ("hash", "b64", "b64d", "hex")


def _log(mode: str, data: bytes) -> None:
    if monofile is None:
        return
    try:
        monofile.db.query(
            "INSERT INTO audit_log(action, fingerprint) VALUES(?, ?)",
            [mode, hashlib.sha256(data).hexdigest()[:12]],
        )
    except Exception:
        pass


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    mode = argv[0] if argv else "hash"
    if mode not in MODES:
        print(f"usage: hash-tool [{'|'.join(MODES)}]  (input on stdin)", file=sys.stderr)
        return 2
    data = sys.stdin.buffer.read()
    if mode == "b64d":
        try:
            decoded = base64.b64decode(data.strip(), validate=True)
        except Exception as exc:
            print(f"error: input is not valid base64 ({exc})", file=sys.stderr)
            _log("b64d-invalid", data)
            return 2
        sys.stdout.buffer.write(decoded)
        _log(mode, data)
        return 0
    if mode == "b64":
        print(base64.b64encode(data).decode())
    elif mode == "hex":
        print(data.hex())
    else:  # hash: print the common digests, like sha256sum-style tools
        print(f"bytes:  {len(data)}")
        print(f"md5:    {hashlib.md5(data).hexdigest()}")
        print(f"sha1:   {hashlib.sha1(data).hexdigest()}")
        print(f"sha256: {hashlib.sha256(data).hexdigest()}")
        print(f"sha512: {hashlib.sha512(data).hexdigest()}")
    _log(mode, data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
