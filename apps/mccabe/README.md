# Mccabe Complexity Checker — Monofile edition

Upstream: https://github.com/PyCQA/mccabe (Expat License — the MIT
license under its Expat name; see `LICENSE` in this folder)

McCabe cyclomatic-complexity checker: prints `name complexity` per
function/class, optionally a Graphviz dot graph (`-d`), threshold via
`-m/--min`.

Conversion changes:

- Added the Monofile header block and manifest (no permissions, no
  network, no schema).
- **Stdin mode added:** with no argument (or `-`), source is read from
  stdin and reported as `<stdin>` — the natural input path in
  Monofile's run-options sheet. File arguments still work for files
  in the per-run scratch workspace.

## Run in Monofile

Open `app.py`, paste Python source into Input text, optionally set
Arguments (`-m 10` or `-d`), press Run.

Host check: `python3 app.py -m 1 < somefile.py`.
