# Edit mode: change slide text in the page

```bash
python3 decks/edit.py 11
```

This builds Chapter 11, starts a small server on this Mac only, and opens the deck at `http://localhost:8011/decks/chapter11.html`. Leave the terminal running; Ctrl-C stops it.

**Chapter 11's research copy** (local only, with Benedict's full Subiaco text in the document view) is editable the same way:

```bash
python3 decks/edit.py 11 --research
```

It opens `http://localhost:8011/decks/chapter11-research.html`. That address also works while the ordinary edit server is running. Edits save into the same slide file, and the rebuild remakes both the deck and the research copy. The research copy is gitignored, so it is never committed or pushed.

## In the page

- **Esc** (or **e**) edits the slide on screen. A gold bar appears, every reveal is shown, and the slide's notes open in a panel at the bottom.
- Click any text, on the slide or in the notes, and type. **⌘Z** undoes. Enter does nothing, so one line stays one line.
- **Esc** again (or **⌘S**, or Save) saves. The server writes the change into the chapter's slide file, rebuilds the deck (about 6 seconds) and commits it. The page then reloads on the same slide.
- **Discard** reloads without saving.
- In fullscreen, the first Esc only leaves fullscreen. Use **e**, or press Esc twice.

Text only: pictures, figures and charts can't be edited. Edit mode exists only when the deck is opened through `decks/edit.py`. The built deck, GitHub Pages and the class site never contain it.

## Notes to Claude

For anything that isn't a simple text change ("make this text larger", "put Campbell's portrait at the side", "split this into two slides"), click **Note to Claude** in the gold bar. If you select words on the slide first, the note says which words it's about. ⌘Enter sends.

Notes go to the chapter's `NOTES_FOR_CLAUDE.md` (for example `decks/src/week11/NOTES_FOR_CLAUDE.md`), one line each, with the slide number, title and time, and are committed. The bar shows how many notes on this slide are still waiting. To have them carried out, tell any Claude session working in this repo to "do the deck notes". CLAUDE.md tells it to read the file, make each change, rebuild, and mark each note done in place (never deleted).

## What it will not change (the review list)

Some edits are not applied. They go to the chapter's `EDITS_PENDING.md` (for example `decks/src/week11/EDITS_PENDING.md`), and the page says why:

- **Quotations.** This covers text in a quote, a citation, or inside “…”, on the slide or in the notes. The quote standard says a quotation must be checked against its source before it changes.
- **Borrowed slides.** Some slides come from another chapter's file, such as the class title from `week2/slides.py`. The other file is never changed. To change the slide here, copy it into this chapter's file first.
- **Text the server can't place with certainty**, such as text a helper builds ("Idea 2 of 3").

Apply these by hand, or ask Claude to, then delete the entry.

Only text inside the slide file's strings counts, never its comments. When the same words appear in more than one slide, the server picks the one nearest the slide's other words. If that doesn't settle it, the page asks which one, listing each with its line in the file; click the right one.

## Anchors

A chapter's map build finds slides by anchors (`SECTIONS`, `SIDE` in `weekNmap/build.py`). An anchor that quotes a slide's words breaks when those words are edited: the build fails and the edit is undone. Give the slide a marker instead, `<section class="slide" data-a=title>`, and anchor on `data-a=title`, as Chapter 11's title slide does.

## The two locks

1. **One file.** The server writes only the chapter's own `slides.py`, listed in `CHAPTERS` in `decks/edit.py`. Only chapters not yet taught are listed (11 and 12 now). Add a chapter when its deck starts, and remove it once it is taught.
2. **Git check.** After every rebuild the server asks git what changed. If anything changed outside the chapter's own files (its `slides.py`, its built deck and `.json`, and its review list), the edit is undone and nothing is committed.

There is also a third check. After the rebuild, the new words must appear on the slide being edited. If they don't, the edit landed somewhere else; it is undone and goes to the review list.

## Commits

Each save is one commit, "Chapter 11: text edited in the page, slide N (…)", containing only the chapter's files. It is not pushed. If the slide file already had uncommitted changes (another session at work), the edit is saved and rebuilt but not committed.

Options: `--no-commit` (save and rebuild only), `--no-build` (skip the build at start), `--no-open`, `--port`.

## Setup

The Chapter 8–12 builds need Pillow and numpy:

```bash
python3 -m pip install --user --break-system-packages Pillow numpy
```

The page script is `decks/src/edit/edit.js`.
