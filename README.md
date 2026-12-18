# CubbiFile Apps

A curated depository of single-file apps for
[CubbiFile](https://github.com/jjjardev/CubbiFile) (successor to the archived
Monofile): real, useful tools — converted upstream MIT/Expat-licensed
single-file apps plus original tools — each in its own folder with
provenance, license, and conversion notes. The app files keep the earlier
Monofile markers and bridge namespace; CubbiFile converts them on import
(manifest, schema, hosts, embedded data and bridge calls), so they install
and run in CubbiFile as-is.

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT (originals)"></a>
  <img src="https://img.shields.io/badge/Format-CubbiFile_single_file-informational" alt="CubbiFile single-file format">
  <img src="https://img.shields.io/badge/Build-None-important" alt="No build step">
</p>

## Catalogue

| App | Format | What it does | Upstream | License |
|---|---|---|---|---|
| [Isekai Indexer](apps/isekai-indexer/) | Hybrid + Python CLI | Offline isekai anime catalogue synced from AniList (1,018 worlds, bookmarks, themes) | — (native, formerly Monofile's bundled sample) | MIT (this repo) |
| [ASCII Art Paint](apps/ascii-art-paint/) | HTML | ASCII-graphics editor + image-to-text converter | [Kirilllive/ASCII_Art_Paint](https://github.com/Kirilllive/ASCII_Art_Paint) | MIT |
| [mypass Password Generator](apps/password-generator/) | HTML | Strong password generator (`crypto.getRandomValues`) | [ramazancetinkaya/password-generator](https://github.com/ramazancetinkaya/password-generator) | MIT |
| [Mccabe Complexity Checker](apps/mccabe/) | Python CLI | McCabe cyclomatic complexity per function | [PyCQA/mccabe](https://github.com/PyCQA/mccabe) | Expat (MIT) |
| [Pycodestyle](apps/pycodestyle/) | Python CLI | PEP 8 style checker (stdin via `-`) | [PyCQA/pycodestyle](https://github.com/PyCQA/pycodestyle) | Expat (MIT) |
| [JWT Tool](apps/jwt-tool/) | Python CLI | JWT decode + HS\* verification (original) | — (native) | MIT (this repo) |
| [Hash Tool](apps/hash-tool/) | Python CLI | md5/sha1/sha256/sha512, base64, hex (original) | — (native) | MIT (this repo) |

## How to use an app

1. Install [CubbiFile](https://github.com/jjjardev/CubbiFile) on Android.
2. Open the app's file from its folder — `app.html` (HTML) or `app.py`
   (Python) — via share, file picker, or paste. It is a complete
   single-file app (header + manifest included; legacy Monofile markers
   convert automatically on import).
3. Read the confirm sheet: it shows exactly what the app asks for
   (permissions and network hosts, usually none). Approve and run.
4. Python tools take arguments and stdin from CubbiFile's run-options
   sheet; see each folder's README for exact invocation.

Everything here runs offline. Converted apps keep their upstream
license in their folder (`LICENSE`); original tools in this repo are
MIT under the root `LICENSE`.

## Adding a converted app

A candidate belongs here when **all** of these hold:

- One file total (one `.html` or one `.py`), no build step. Exception:
  a paired hybrid UI + CLI edition sharing one app id and schema
  (see [Isekai Indexer](apps/isekai-indexer/)) — installing either
  file upgrades the other in place.
- License permits redistribution and is recorded per folder (MIT or
  MIT-equivalent such as Expat; keep the upstream `LICENSE`).
- Runtime dependencies: HTML = inline CSS/JS only (no CDN scripts,
  fonts, or trackers — inline small libraries or replace them);
  Python = standard library only (no pip, sockets, servers, threads,
  or subprocess).
- Persistence, if any, uses the bridge database and/or kv storage from the
  start: SQLite bridge tables and/or `cubbifile.kv` (legacy `monofile.kv`
  files convert on import) — a straight localStorage→kv or JSON-blob→table
  mapping is the usual conversion.
- Network, if any, is the minimum host set, declared in the manifest
  `allowlist` (users approve hosts on the confirm sheet).

Folder format (kept uniform so the catalogue stays browsable):

```text
apps/<slug>/
  app.html | app.py     the installable single-file app (header + manifest)
  README.md             upstream link, license, what the conversion changed, how to run
  LICENSE               upstream license text (converted apps only)
```

For the conversion itself, CubbiFile's Builder has a dedicated
**Convert a file to CubbiFile** prompt that rewrites an existing
HTML/Python/hybrid file into this format — header and manifest, storage
translation, host declaration, remote assets inlined — ending with your
conversion notes. Use it, then verify the result on a device before adding
it here.

## Layout

```text
apps/<slug>/     one converted app per folder (see format above)
README.md        this catalogue
LICENSE          MIT for original contributions in this repo
                 (converted apps carry their own LICENSE per folder)
```

## License

Original contributions: MIT (see [`LICENSE`](LICENSE)).
Converted apps retain their upstream licenses, preserved per folder.
