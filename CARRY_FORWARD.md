# Carry forward

Read this before starting any chapter. The lessons from Chapter 10 (2026-12-06) come first; the rest was written 2026-11-08, after Chapter 6 was taught and published.

## Lessons from Chapter 10 (Micah, 2026-12-06): read before building any chapter

Chapter 10, "A Church Called Liberty", was rebuilt many times before it was taught. These are the lessons. Micah: "The visual conventions are a good standard, and the story shape is absolutely central."

### Story shape (central)
- **Story first, meaning after.** Tell the stories in their own part, with no idea to prove. Then state the ideas as reflection: a part title, the ideas previewed in one list, then one sub-section each, each ending in its "Idea k of 3".
  - Chapter 10's arc: tension → "This cannot be" → discovery → relief (Liberty) → a first ending (the fence summation) → What It Meant → Today's ideas.
- **Keep sections thematically whole.** No back-and-forth between threads, even when chronology would allow it; in the room it reads as confusing. Each section clear, succinct, powerful.
  - Anecdote-less extras (a doctrine explained, a second witness, an argument) go on side paths.
- **Every story needs a lead-in that sets the stakes.** Before a deck is shown, check that each anecdote answers who, where, why here, and what's at stake. Micah's most frequent note was some form of "who is this?" or "why?":
  - James Mason's brother
  - William Amend
  - why Scott was in New Lisbon, Warren and Austintown
  - why Smith had to start new churches
  - Usually one plain story card, or a short exchange (Amend and his wife), does it.
- **Set up, then pay off.** A waiting story planted early should get its release later, in the same person's words:
  - the brother kept out twenty-six years → "as happy a man as can be found"
  - Coleman at the bench → "From that moment his former anxieties and fears for ever disappeared"
  - Bentley's children, Part I → "Now I can have hope of every one," Part V
- **Story cards, not just quotes.** Plain-language cards carry the narrative between quotations ("Many people wanted to come, but the church would not accept them.").
- **Shorter is stronger.**
  - Cut quotations to their emotional core ("the torches and lanterns of the multitudes flared on the ghostly sycamores…").
  - Put the turning phrase in gold ("and now, Lord, why don't you do it?").
  - Make text as large as the slide allows.
  - Write list slides as one short line each.
- **Check provenance before grouping.** Putting a story inside another person's run implies a connection. Coleman sat in Smith's Kentucky run, but he was a Virginian who knew nothing of Smith or Campbell.

### Accuracy
- **Every cut inside a quotation is marked with an ellipsis**, including a narrator's "said he" between two pieces of speech. The omitted words go in the slide's notes.
  - Spacing-only modernizations ("do n't" → "don't") are fine, noted.
- **Check the reading, not only the words.** Amend's "God has accepted my condition" means the condition he himself had set, not God accepting him. The notes must say so.
- **Who is speaking:** Richardson of Coleman is Richardson; Baxter's rendering of Bentley is "as Baxter gives it". Name the voice in the citation.

### Visual conventions (the standard)
- **Portrait at the side (`SIDEBG` in `decks/src/week10/slides.py`).**
  - The person's portrait fades in from the left edge, the printed caption cropped off.
  - The text moves right, over the dark.
  - Use it on every slide of a person's own words, and on the story cards in their run.
  - A small or low-resolution image goes shorter than full height (`h=74`), with top and bottom faded too.
  - Keep "p. 59" and hyphenated words ("non-elect") from breaking across lines.
- **Name slide in the same layout** (Bentley at Warren): the portrait at the side, name large, one gold line, instead of a framed picture.
- **Backgrounds tied to the place or the text:** Howe's New Lisbon square behind the Amend scenes; the Creed's own scroll behind "one Baptism".
  - Soften (blur, lower contrast) and dim until the citation reads cleanly.
- **Labels:** "This cannot be" in gold italic wherever it appears.
- **Record every image** in `decks/src/week9/images/SOURCES.md` (source, crop, where used). Use the research database's Image Catalogue for anything reusable.

### Process
- **Teacher page (`weekN.md`):** at most a summary paragraph (naming the relief, not only the problem), a real outline (headings and one-line bullets, no side paths), and a narrative. No build notes, file paths or dated process tags on the page. Earlier drafts move to `research/`.
- **Public copy:** a `CHn_PUBLIC` switch in the slides (as in Chapters 9 and 10) labels AI images and leaves out images whose rights aren't verified. The taught build (`drop_side`) goes to the class site per "Publishing a taught chapter" below.
- **Tooling:**
  - Changing a slide's visible text can break its `P('…')` anchor in the order list; update the anchor in the same edit.
  - Chain commit commands with `&&` so a failed edit can't be committed.
  - After slide edits, run `build_sources.py` before the map build, so the document view (z) finds every quote.

## From the Chapter 10–12 planning session (Nov. 30 – Dec. 1, 2026)

The three chapters were planned in one session, then split into their own deck sessions (Dec. 1). What that session did outside any one chapter:
- **Public site** (`micahredding/stone-campbell`): the exhibit "Restoration and Science" (`/exhibits/restoration-and-science/`), with Russell framed as the opinion rule applied consistently (Micah: "that's the whole thing") and Lipscomb's move from 1879 to 1899; people pages for James A. Garfield (Brady-Handy portrait, LOC, public domain) and Walter Scott Russell. Update them if Chapter 11 finds better material.
- **Sessions archived:** "sc deck" (its four reader artifacts are linked from the database's `Restoration and Science/README.md`) and "Restoration & Science (toward 728b)" (its ideas folded into the science teacher page).
- **Cross-chapter research in the database:** `The Great Tradition on Reason and the Assembly/` (Benedict, Schmemann, *Lumen Gentium*; more voices; Micah's roster of outside voices and the meta-point that reading them is our tradition); `Restoration and Science/08 Lipscomb the Radical.md`; `23 Richardson, Fanning and Locke.md`; *Gospel Advocate* volumes (1866–68, 1873–74, 1878–79, 1899, 1907–09) and Lamar's *Memoirs of Isaac Errett* in `91 Extracted Text/`.
- **Still open (Micah has not answered):** where Lipscomb goes; whether the Raines reconstruction and therestorationmovement.com images may stay public; the class audio link for Chapter 9; where John Behr fits Micah's second line. Unverified and paraphrase-only so far: Ratzinger's *Introduction to Christianity* and *Spirit of the Liturgy*, Afanasiev, Habermas, Charles Taylor, McKnight's *It Takes a Church to Baptize*, Bonhoeffer's *Life Together* on singing.

## Chapter 7: where it starts

- Teacher page: `week7.md` (Story, Idea, Connections and three draft Ideas; the Narrative is still empty).
- Class site entry: `micahredding/stone-campbell`, `src/_data/classWeeks.json`, number 7, "Living into God's Future: The Millennial Harbinger" (still `anticipated`).
- Primary theme: **the future (eschatology)** (CLAUDE.md, theme 4), with the priesthood of all believers and unity as its fruit.
- The class email (sent text, 2026-11-08) teased it: in 1830 Campbell starts the *Millennial Harbinger*; "what did he think was coming, and what did it mean to live as if it had already begun?"
- Threads already planted in Chapters 5–6 to pick up:
  - Brush Run's first Supper (May 5, 1811): "an emblem of the millennial state of the Church". These are **Richardson's** words summarizing the sermon (*Memoirs* 1:369), not Campbell's verbatim. Credit them that way.
  - The *Millennial Harbinger* began in January 1830. Its title refers to the millennium in general; don't claim it was named for the Brush Run sermon.
  - Chapter 6's notes: Campbell's "highest court of Christ on earth" (*Christian Baptist*, July 5, 1824) and the *Christian System* "fountain of official power". Source links for every Chapter 6 quotation are in `week6.md` under "Sources for the quotations".
- Make a new quiz from `quizzes.md`. Don't build it from the slide material.

## Chapter 6 items left open (all optional)

- The class audio link for 2026-11-08, once Otter Creek posts it. Add it to `classWeeks.json` week 6 (`audio`) on the class site.
- Charles Wesley irony (slide "Anglicans reject the Methodists"). Either retitle the card "Even a Wesley rejects the Methodists" or relabel the quotation "Charles Wesley, on his brother's ordinations".
- Cuts suggested and not taken:
  - Vatican II 1964 (keep 2007).
  - Luther 1520–23 (keep "priest, bishop and pope" and the congregation's call).
  - Afanasiev.
  - Campbell's "clergy/laity" and "the brethren". Campbell quotes: ask first.
- "[Protestants]" in *Unitatis Redintegratio* 22 could read "[the separated Western communities]".
- Hagia Sophia background is a 960px copy. Swap in the full-size file (Wikimedia rate-limited us).

## Edit mode and building (Dec. 10, 2026)

- **Edit mode:** run `python3 decks/edit.py 11`. In the page, Esc or e edits the slide's text and notes, and Esc saves. The server writes the chapter's own `slides.py`, rebuilds, reloads and commits. It does not push. Guide: `decks/EDIT_MODE.md`.
  - **Notes to Claude:** the "Note to Claude" button saves requests in words to `decks/src/weekN/NOTES_FOR_CLAUDE.md`. When Micah says "do the deck notes", carry out the open notes, then mark each one done in place.
  - **The review list:** quotations, borrowed slides and text the server can't place go to `EDITS_PENDING.md` instead of the slide file.
  - **Lists to keep current:** only chapters not yet taught are listed in `CHAPTERS` in `decks/edit.py`. Add a new chapter there, and take a chapter out once it is taught.
- **Anchor on markers, not words.** Map-build anchors that quote a slide's words break when Micah edits those words. Use a marker instead: `<section class="slide" data-a=title>`, anchored as `'data-a=title'` (Chapter 11 does this). Chapter 12's section anchors still quote words.
- **New chapter decks:** add the chapter's `PART` to the five tables in `decks/src/week3/build.py` (copy Chapter 11's entries), then a `weekNmap/build.py` modeled on `week11map`.
- **Build needs:** the Chapter 8–12 builds import Pillow and numpy. Install them with `python3 -m pip install --user --break-system-packages Pillow numpy`.

## From Chapter 11 (Dec. 12–14, 2026)

- **Helpers in `decks/src/week11/slides.py`, ready to copy:**
  - `BULLETS(eyebrow, items, note)`: a list with gold bullets and no title, one item per click, large. Used for the two summaries (49 "So far", 63 "Benedict").
  - `MIRROR(pairs, note)`: two columns, "We said" and "Benedict says", one row per click, each side with a small citation. It makes two arcs visibly answer each other. Word the summary slides that come before it exactly as its columns, with gold on the shared words, so the room recognizes its own words coming back.
  - `FADED(section)`: any slide's body as a faded backdrop behind a card (its notes, eyebrow and build-ins removed). The One Reform card sits on the whole mirror faded.
- **A quotation used twice breaks a side path's anchor.** `find()` returns the first slide containing the anchor text. When a slide is copied onto a second path, anchor both paths on markers (`data-a=deism`) or on an eyebrow, not on the quotation.
- **The public copy after class:** a `CHn_PUBLIC` switch in the slides, and a second `mapdeck.build` call in the chapter's `build.py` with `drop_side=True`, `doc_doors=[]` and its own `key` and `out`. Then `slim(..., max_side=960)`, and `node scripts/strip-deck-notes.mjs` in the site repo into `site/decks/week-N.html`. Under the switch, an image not cleared becomes a citation card (*Christianity Today*'s reactor image), and a CC BY-SA photo gets its credit on the slide itself. Add the site's `decks.json` entry and mark the week taught in `classWeeks.json`. Record the as-taught commit in `CLAUDE.md`: the proxy refuses tag pushes.
- **Screenshots of a map deck:** the URL hash `#N` counts every section, side paths included, so it matches the on-screen counter only on a deck without side paths. Step with the arrow keys until the counter matches, and wait about two seconds after each move, or the screenshot catches the crossfade.
- **After class:** move the planning page to `research/weekN-earlier-material.md` and rewrite `weekN.md` as the deck was taught (summary, outline, narrative). Bring the talk-through log in the database up to date with Micah's words verbatim, and give the site's week title the deck's title.

## How things work now (learned this round)

**Slide helpers** (`decks/src/week5/slides.py`):
- `BGC(card, img, pos, credit)` puts a title card over a photograph.
- `LIGHT(BGC(...), size)` is the lighter version: the picture is smaller, its sides fade, and the top is bright.
- `BGQS(quote, img, pos, credit)` puts a quotation over the same picture, darkened.
- `HIDE(...)` keeps a slide out of the deck. Log every cut in `decks/src/week5/WHERE_IT_WENT.md`.

**Images:**
- Chapter 6 images live in `decks/src/chapter6/images/`. Credits are in `credits_conflict.md` there.
- They are *linked*, not embedded: `IMG_O_*` keys in `decks/src/week3/build.py`. This keeps GitHub Pages deploys under the size that times out.
- Use the same pattern for Chapter 7 (e.g. `decks/src/chapter7/images/`).

**Publishing a taught chapter:**
- `mapdeck.build(..., drop_side=True)` builds the spine only.
- `build.py` embeds the images at ≤960px (see the Chapter 6 block in `decks/src/week5map/build.py`).
- Then run `node scripts/strip-deck-notes.mjs <deck> site/decks/week-N.html` in `micahredding/stone-campbell`.
- Add the deck to `src/_data/decks.json`. Mark the week `taught` with its `ideas` in `classWeeks.json`.
- Run `npm run build` to check, then push `main`.
- Don't commit the embedded copy here.

**Remote (Satechi):**
- It sends the arrow keys and Enter.
- The engine (`decks/src/week4map/engine-map.js`) maps:
  - Enter once: the document (or the map where there is none)
  - Enter twice: the map
  - ↑: back out
  - F5: fullscreen
  - `b` or `.`: black screen
- Test page: `decks/remote-test.html`.

**Deploys:**
- A failed GitHub Pages deploy ("updating pages" timeout) is fixed by a fresh commit to `main`, not a re-run.
- Browsers cache for about 10 minutes: Cmd-Shift-R.

**Class emails:**
- Give the text in chat for pasting. The Gmail connector rewrites links in drafts.
- Format: "Hey folks," then a recap, Slides / Class page / Class Audio links, "This Sunday:" teaser, then the sign-off (Micah, micahtredding@gmail.com).

**Wikimedia:**
- The API and upload servers rate-limit this environment.
- Find images through ordinary pages (WebSearch/WebFetch or a helper agent).
- Thumbnail widths must be 330/960/1280/1920/3840.

**Quotation checks:**
- Check every on-screen quotation for wording *and* context: label, date, who it was aimed at.
- In Chapter 6 the check caught misdated labels (e.g. "weeks before his ordination"), quotations shown as a person's own words that were really someone else's summary (Richardson's "emblem"), and an ellipsis that joined two separate documents (Brenz).
- Do the same for Chapter 7 before class.

## Repositories touched

- `micahredding/stone-campbell-deck`: this repo.
- `micahredding/stone-campbell`: the public class site.
- `micahredding/stone-campbell-database`: research notes. `Who May Ordain/` was updated this round.

## Research documented for later (2026-11-09)

- **Authority by consent** (`micahredding/stone-campbell-database`, `10 Research Projects/Arguments/Authority by Consent.md`): Campbell's 1840s case for organization by consent at every scale (the Guernsey "Project," 1843, Proposition 8: arrangements not enjoined are "conventional," "enacted by the authority of a whole community"), and Walter Scott's "Who made brother Campbell an organizer over us?" (1844). Also lists the critiques of pattern theology before 1870, including Richardson's "Faith versus Philosophy" (1857). Could serve Chapter 7 (forms judged by their purpose) or Chapter 13 (governance).
- Full texts, cleaned and summarized, in the database: `91 Extracted Text/Primary Periodicals/Millennial Harbinger/Church Organization and Expediency (1841-1849).md` (92 pieces) and `Faith versus Philosophy Exchange (1857-1858).md` (19 pieces). Readers: https://claude.ai/artifact/7y8xh7REirHJQqYU2YmLnP and https://claude.ai/artifact/GTwkh6JcrLbHHw1kE3GLGi (private).
