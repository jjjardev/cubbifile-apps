# Pycodestyle — Monofile edition

Upstream: https://github.com/PyCQA/pycodestyle (Expat License — the MIT
license under its Expat name; see `LICENSE` in this folder)

PEP 8 style checker for Python source, in one stdlib-only file.
Conversion is additive only: Monofile header block + manifest added
(no permissions, no network, no schema); upstream code untouched,
including its built-in stdin mode.

## Run in Monofile

Open `app.py`, paste Python source into Input text, set Arguments to
`-` (stdin), optionally add flags such as `--max-line-length=100`,
press Run. Exit codes follow upstream (0 = clean, 1 = violations).

Upstream config discovery (setup.cfg/tox.ini in the working directory)
naturally finds nothing in Monofile's empty per-run scratch workspace,
so results use upstream defaults unless you pass flags.

Host check: `python3 app.py - < somefile.py`.
