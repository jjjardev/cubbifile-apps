# mypass Password Generator — Monofile edition

Upstream: https://github.com/ramazancetinkaya/password-generator (MIT, see `LICENSE` in this folder)

A modern password generator with character-set/length options and a
strength meter. RNG audit before conversion: generation uses
`crypto.getRandomValues` only (no `Math.random` anywhere in the file),
so generated passwords remain cryptographically random offline.

Conversion changes (Monofile forbids remote assets):

- Removed the Font Awesome CDN stylesheet and Google Fonts links;
  type now uses system font stacks, and icon fonts were replaced with
  plain text glyphs (↻, Copy, ×, ★, i/✓/!) in buttons and toasts.
- Added the Monofile header block and manifest.
- No permissions, no network (`deny`), no schema. Passwords are
  generated locally and never stored or sent anywhere.

Note: generated passwords live only in the page (and your clipboard
if you copy them). Treat any screenshot of a generated password as a
real credential.
