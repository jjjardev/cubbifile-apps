# Hash Tool — Monofile original

An original Monofile-native tool (no upstream code): hash and encode
text from stdin using only the Python standard library.

Modes (first argument, default `hash`):

- `hash` — byte length + md5/sha1/sha256/sha512 hex digests
- `b64` — base64 encode
- `b64d` — base64 decode (strict; errors exit 2)
- `hex` — lowercase hex encode

## Run in Monofile

Open `app.py`, paste text into Input text, optionally set Arguments to
the mode, press Run.

Privacy by design: the input itself is never stored. The audit log
(schema v1) records only the mode and a 12-char SHA-256 fingerprint
of the input bytes.

Host check: `printf 'hello' | python3 app.py`.
