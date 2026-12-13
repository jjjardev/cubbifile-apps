# JWT Tool — Monofile original

An original Monofile-native tool (no upstream code): decode a JWT and
print its header/payload as JSON, and optionally verify HS256/HS384/HS512
signatures with an HMAC secret.

## Run in Monofile

Open `app.py`, paste a token into Input text, press Run for decode-only.
To verify, set Arguments to `--secret <your-secret>` (HS\* algorithms
only; RS/ES verification is intentionally not offered).

Privacy by design: the token itself is never stored. The audit log
(schema v1) records only the action and a 12-char SHA-256 fingerprint
of the token.

Host check: `echo <token> | python3 app.py --secret <secret>`.
