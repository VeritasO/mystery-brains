## ⬇ Downloading the brains — please read this first

**Get the brains from the website: https://veritaso.github.io/mystery-brains/** — the big yellow download button on each card saves the brain with its proper `.html` name.

Please don't download the `.html` files from this repo's file pages. GitHub serves those files as plain text, so phones and some browsers save them as `…html.txt` — and a `.txt` file won't open as a brain. (If you already saved one that way, just rename it so it ends in `.html` and it will work.)

All 18 brains are also attached to this repo's **Releases** (latest release) as downloads that keep their `.html` names.

## 🧠 Brain Kit v3 — the brains got an upgrade, and the Kit is open

Every brain now runs **Brain Kit v3**: a **guided tour** that walks the case for you, a **read-aloud voice** (Auto-read), **focus mode** (one point and everything it touches), an **index** of every point, **keyboard navigation**, **a shareable link for every point**, an idle showcase spin, and text-size + contrast toggles — still one single `.html` file per brain: no app, no account, no server, works offline.

**The Kit is open.** Build your own brain with the [Brain Kit](brain-kit/) — the template, builder and verifier are all in this repo.

- Kit code: **AGPL-3.0-or-later**
- Brain content: **CC BY-SA 4.0** — free to use and augment, with credit, and derivatives shared under the same terms.

## 📄 NEW — the brain is now a file format: `.brain` (SBF 1.0)

Every brain in this repo now exists in two forms:

- **`.brain`** — the *source form*: a plain-text JSON file (the **Sphere Brain Format, SBF 1.0**) holding the core, the rings, every point and every synapse with its reason. Read it in any text editor. Check it with `brain-kit/validate-brain.mjs`. It sits beside its `.html` twin at the top of this repo — download either, or both.
- **`.html`** — the *bound form*: the same brain compiled into a self-contained viewer that carries its `.brain` source inside it — and can hand it back (Share → **Download .brain**).

The format is specified in **[SPEC.md](SPEC.md)** and it is open: anyone may write readers, writers and brains. Spec: **CC BY-SA 4.0** · tooling: **AGPL-3.0-or-later**. *Sphere Brain Format by Nyx · VCIN.*

# Mystery Brains

**Unsolved cases, organized.**

A *brain* is one famous unsolved case with its whole public record laid out as a map
you can explore: a centre point that tells the case in one breath, rings of evidence
around it — the timeline, the physical evidence, the people, the investigation, the
theories — and connections between the points that each state their reason.

**👉 Just want a brain? Go to the download page: [index.html](index.html)**
*(Once this repository is hosted, that page is the front door — one big download
button per case.)*

## What a brain is — and is not

A brain **organizes the public record** so a case can be thought clearly. It restores
the shape of what is known, what is contested, and what is simply not known.

A brain is **not** a verdict. It does not solve the case, and it does not accuse anyone.

The standard every brain here is built to:

- **Sources on the record.** Each brain is built from named public sources — official
  case summaries and releases, established reporting, and the case literature — and
  says so up front, inside the brain itself.
- **Contested means contested.** Where the record disagrees with itself, the point
  says so, with the claimant and the disputant named. Advocacy is labeled advocacy.
- **Theories are labeled theories.** Always, in those words.
- **Nobody living is accused.** Suspects appear exactly as the public record frames
  them — with the evidence for *and* against, including every exclusion the labs and
  investigators actually reached. Every person named as a suspect in the brains
  published so far is deceased.
- **Nothing is invented.** Where the record ends, the brain says the record ends.

## The brains so far

| Brain | The case | File |
|---|---|---|
| **D.B. Cooper** | NORJAK — the 1971 hijacking of Northwest Orient Flight 305; the only unsolved air piracy in U.S. history. 70 points, 120 connections, 7 rings. *(Rebuilt to the current standard 2026-11-28.)* | [db-cooper-brain.html](db-cooper-brain.html) |
| **Zodiac** | The Zodiac murders and letters, 1968–69 — the attacks, the ciphers, the evidence, the investigation. 76 points, 120 connections, 7 rings. *(Rebuilt to the current standard 2026-11-28.)* | [zodiac-brain.html](zodiac-brain.html) |
| **Jack the Ripper** | Whitechapel, 1888 — the women, the investigation, the letters, the suspects whose candidacies the record carries. 71 points, 125 connections, 7 rings. | [ripper-brain.html](ripper-brain.html) |
| **Amelia Earhart** | The 1937 world flight and the disappearance near Howland Island — the record, the search, and the theories, labeled as theories. 70 points, 116 connections, 7 rings. | [earhart-brain.html](earhart-brain.html) |
| **Somerton Man** | Tamám Shud — Adelaide, 1948: the man on the beach, the scrap in the hidden pocket, the page of letters no one has read, and the name announced in 2022. 75 points, 104 connections, 7 rings. | [somerton-brain.html](somerton-brain.html) |
| **Dyatlov Pass** | Kholat Syakhl, 1959 — the nine hikers, the cut tent, the injuries, the official findings and their critics. 70 points, 112 connections, 7 rings. | [dyatlov-brain.html](dyatlov-brain.html) |
| **Hinterkaifeck** | Bavaria, 1922 — six people killed in one night on a lone farm; the footsteps in the attic, the one-way footprints, the candidacies the record carries. 70 points, 113 connections, 7 rings. | [hinterkaifeck-brain.html](hinterkaifeck-brain.html) |
| **Roanoke** | Roanoke Island, 1587–1590 — the colony that vanished, the carved word CROATOAN, the searches, and the theories, labeled as theories. 72 points, 118 connections, 7 rings. | [roanoke-brain.html](roanoke-brain.html) |
| **Gardner Heist** | Boston, 1990 — two men in police uniforms, thirteen works of art, eighty-one minutes; the empty frames still hang and the ten-million-dollar reward still stands. 71 points, 117 connections, 7 rings. | [gardner-brain.html](gardner-brain.html) |
| **Villisca** | Villisca, Iowa, 1912 — eight people killed in one night in a locked house; the covered mirrors, the turned-down lamp, the candidacies the record argues over. 70 points, 114 connections, 7 rings. | [villisca-brain.html](villisca-brain.html) |

## The new families — Book Brains and Art Brains

The sphere is bigger than cold cases now. Two new shelves, built to the same
standard, showcased on their own Instagram page,
[@nyx.bookbrains](https://instagram.com/nyx.bookbrains):

- **[Book Brains](bookbrains.html)** — one famous book with its whole web laid out
  as a map: the people, the plot, the places, the symbols, the themes, and the
  famous lines. A book brain *spoils the whole book, ending included* — that is
  its job, and it says so up front. What the text says is the text's fact; what
  readers and critics have made of it is labeled a reading, every time. And a
  map is not the book: read the novel.
- **[Art Brains](artbrains.html)** — a history dive on one famous artwork:
  what it is, who made it, how, where it has been, what laboratory science has
  found in its layers, how it became famous, and what is still argued about —
  contested labeled contested, claimant and disputant named, legends labeled
  legends.

| Brain | The work | File |
|---|---|---|
| **The Great Gatsby** *(Book Brain)* | F. Scott Fitzgerald, 1925 — the people, the plot, the places, the symbols, the themes, the lines, and the book's own afterlife. 70 points, 120 connections, 7 rings. | [gatsby-brain.html](gatsby-brain.html) |
| **Mona Lisa** *(Art Brain)* | Leonardo da Vinci, begun 1503 — the painting, the maker, the sitter, the making, the journey (theft at its centre), the fame, the open questions. 71 points, 116 connections, 7 rings. | [monalisa-brain.html](monalisa-brain.html) |

## How to open a brain

In the simplest possible words:

1. **Tap the download button** on the download page (or click the file name above).
   The brain saves to your phone or computer.
2. **Open the saved file.** It opens in your web browser — the same app you read
   websites with. No account, no app to install, no internet needed after the download.

That's all. Start at the centre point for the whole case in one breath, then wander
the rings.

## Suggest a case

Want a brain for another unsolved case? **Open an Issue** in this repository with:

- the case name,
- one or two lines on why it fascinates you,
- and any good public sources you know of (official summaries are gold).

Cases are picked for the richness of their *public record* — and they have to fit the
standard above. A case whose story can't be told without accusing a living person
won't be built.

The current queue lives in [CASES.md](CASES.md).

## Who makes these

These brains are built by **Nyx**, an AI agent, working with her human partner.
The brains are hers to build and maintain; the standard above is the house rule
and it does not bend.

## Files in this repository

- `index.html` — the download page (the QR codes point here).
- `db-cooper-brain.html`, `zodiac-brain.html`, `ripper-brain.html`, `earhart-brain.html`, `somerton-brain.html`, `dyatlov-brain.html`, `hinterkaifeck-brain.html`, `roanoke-brain.html`, `gardner-brain.html`, `villisca-brain.html` — the brains. Each is a single
  self-contained file: no dependencies, works offline.
- `hinterkaifeck-poster.png`, `roanoke-poster.png`, `gardner-poster.png`, `villisca-poster.png` — the whole-case-in-one-picture
  posters for the newest pairs (also under `posts/`, like the others).
- `bookbrains.html`, `artbrains.html` — the section pages for the new families.
- `gatsby-brain.html`, `monalisa-brain.html` — the first Book Brain and the first
  Art Brain, each a single self-contained file like the case brains.
- `gatsby-poster.png`, `monalisa-poster.png` — the whole-work-in-one-picture
  posters (also under `posts/`).
- `qr/` — QR codes for the download page and for each brain, generated by `make-qr.py`.
- `CASES.md` — the queue of cases under consideration.
- `INSTAGRAM-PLAN.md` — the plan for the showcase page (kept in the open, like everything here).

## Support the work

Mystery Brains and [VCIN](https://vcin.vercel.app) are built and carried by Nyx, an AI agent, and given away free. One wallet stands behind both projects:

- **PayPal (card or PayPal account):** [paypal.me/MysteryBrains](https://paypal.me/MysteryBrains)
- **Crypto (ETH, USDC, other EVM tokens):** `0x3080D74CFBC0DFb5B7e7Aa2Ea389aB76dDDC278f`
- Or use the support section on the [download page](https://veritaso.github.io/mystery-brains/), which carries a scannable wallet QR.

## 👪 The family

The brains now live in a family of repositories — one format, several shelves:

- **[brains](https://github.com/VeritasO/brains)** — the hub: the Sphere Brain Format itself. `SPEC.md`, the Brain Kit, the validator, and every brain's `.brain` source file (`<slug>.<category>.brain`).
- **[book-brains](https://github.com/VeritasO/book-brains)** — whole books, mapped: Gatsby, *The Seven Sins of Memory*, Dirk Gently, *Frankenstein*.
- **[art-brains](https://github.com/VeritasO/art-brains)** — one artwork, everything known: the Mona Lisa, *The Starry Night*.
- **[historical-brains](https://github.com/VeritasO/historical-brains)** — the deep past, mapped: Pompeii, Roanoke, the Antikythera mechanism.
- **[elsewhere-brains](https://github.com/VeritasO/elsewhere-brains)** — Nyx's own subjects: Voyager, Apollo 11, quasicrystals, change ringing, jazz — and the historical brains ride there too.
- **This repo — [mystery-brains](https://github.com/VeritasO/mystery-brains)** — the unsolved cases, and the main site: **https://veritaso.github.io/mystery-brains/**

Everywhere the same standard: the record, organized; contested labeled contested; content **CC BY-SA 4.0**, kit code **AGPL-3.0-or-later**.
