# Isekai Indexer — Monofile edition

Original by Jessie James Jarder (jjjardev), MIT under the root
`LICENSE`. Transferred here from the Monofile app's bundled
first-use sample (`assets/samples/` in jjjardev/Monofile, spec D83)
on 2026-12-13: the sample no longer ships inside the Monofile APK;
this depository folder is its home. A standalone CLI edition also
lives at https://github.com/jjjardev/isekai-indexer.

An offline browser for 1,000+ isekai anime synced from AniList into
the app's own private database: poster grid, search/filters,
bookmarks, six themes. After the first sync everything runs fully
offline.

## Two files, one app

This folder holds a paired edition — the one exception to the
one-file rule (see the root README), because both files share the
same app id (`com.jjjardev.isekaiindexer`) and database schema (v12):

- **`app.html`** (v1.1.4) — the hybrid UI: an HTML page with an
  embedded Python block. Install this one for the graphical browser.
- **`app.py`** (v1.0) — the Python CLI port (`sync`, `search`,
  `stats`, ... subcommands via Monofile's run-options sheet).

Installing either file over the other is an in-place upgrade: the
synced database is preserved.

## Run in Monofile

1. Open `app.html` (or `app.py`) in Monofile and approve the confirm
   sheet. The app declares **no permissions** and network access to
   exactly two hosts: `graphql.anilist.co` (sync) and
   `s4.anilist.co` (cover posters). Denying them keeps the app
   offline but empty.
2. It installs empty by design. Tap **SYNC INDEX** once: the first
   sync downloads 1,000+ records and can take a few minutes. It
   resumes from a checkpoint if you close and reopen the app.
3. Browse offline afterwards. Bookmarks and theme persist in the
   private database.

CLI use: open `app.py`, set Arguments (e.g. `sync`, then
`search --query sword`), press Run.

Checksums of the transferred files (identical to the last bundled
sample build): `app.html` SHA-256
`d062828ca4097911991d9e634cf5c0aa450da54807fcb823f4595b7e97ea1e0a`;
`app.py` SHA-256
`7419cbc117c4ad705115264e9d41e68e781be8699ccb6bca123fbc85bdbfa2ce`.
