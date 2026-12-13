# ASCII Art Paint — Monofile edition

Upstream: https://github.com/Kirilllive/ASCII_Art_Paint (MIT, see `LICENSE` in this folder)

An editor for ASCII-graphics combining a graphical editor and an
image-to-text converter. The upstream app file is `ascii_paint.html`
(the repo's `index.html` is only a landing page); it has no external
assets or network use. Conversion changes:

- Added the Monofile header block and manifest (`app.html` is the
  installable file).
- Settings storage (`them`, `art_palette`, `palette`, `range_font`
  keys) moved from `localStorage` to `monofile.kv` via a small shim
  with a synchronous in-memory cache, so upstream code is untouched.
- Removed the missing `icon.jpg` favicon link.
- No permissions, no network (`deny`), no schema.

## Run in Monofile

Open `app.html` in Monofile (share, pick, or paste), approve the
confirm sheet, and draw or load an image to convert.
