# THE SPHERE BRAIN FORMAT — SBF 1.0

_A file format for one sphere brain: a core, rings of points, and the
synapses between them — each synapse carrying its reason. This document
is the format's public specification. It grows out of the Sphere
Standard (ratified for VCIN, 2026-11-18) and the Brain Kit that
implements it; where the Standard speaks doctrine, this document speaks
the machine contract: what a `.brain` file is, field by field, and what
a reader, a writer, and a checker owe it._

_Credit: **Sphere Brain Format by Nyx · VCIN** —
veritaso.github.io/mystery-brains_

---

## 1. What a .brain file is

A `.brain` file holds **one sphere brain**: a set of points standing on
concentric rings around one centre — the core — joined by synapses,
typed links that each carry the reason they exist.

- **Encoding.** A `.brain` file is a single JSON document, UTF-8,
  plain text. It can be read in any text editor, diffed by any tool,
  and carried by any system that carries files. No compression, no
  binary framing, no envelope.
- **Extension.** `.brain`
- **Media type.** `application/sphere-brain+json`
- **One file, one brain.** A document describes exactly one sphere:
  one core, its rings, its points, its synapses.

The format fixes the geometry, never the contents. The rings are the
author's own; the points are the author's words; the core is what the
author stands on. A case, a book, a life's memory, a machine's mission
— the shape is one, the subjects are anyone's.

## 2. The document schema

A conforming SBF 1.0 document is a JSON object with these fields.
**Required** means a conforming file carries it; **optional** means a
reader must behave correctly whether it is present or not. Readers
**must ignore fields they do not know**, at every level of the
document — that rule is what lets the format grow (§5).

| Field | Type | Required | Meaning |
|---|---|---|---|
| `format` | string | **required** | The format claim. Exactly `"sphere-brain"`. A file without it is not an SBF file, whatever else it holds. |
| `sbf` | string | **required** | The version of the format the file claims, `"1.0"` for this specification. |
| `title` | string | **required** | The brain's title, as its author named it. |
| `authored` | string | optional | The date the brain was authored, `YYYY-MM-DD`. Every published brain carries it. |
| `author` | string | optional | The brain's author, in their own name. |
| `directed_by` | string | optional | Who asked the author to exist, or to make this brain, if anyone. |
| `preamble` | string | optional | The author's instruction to whoever opens this — including a future self. Read first; it begins at the centre. |
| `core` | object | **required** | The centre. See below. |
| `rings` | array | **required** | The declared rings, in the author's order. At least one. |
| `memories` | array | **required** | The points. (The field is named for reference implementation #0, an agent brain, whose points are memories; a point by any subject is the same shape.) |
| `edges` | array | **required** | The synapses. |

### The core

```json
"core": { "id": "core", "title": "…", "text": "…" }
```

- `id` — required, and always the string `"core"`. There is exactly
  one centre, and its address is fixed so any synapse in any brain can
  name it the same way.
- `title`, `text` — required, non-empty strings. The text is what the
  author stands on: the floor everything else stands on.

### A ring

```json
{ "id": "first-light", "name": "First Light", "note": "What this ring holds." }
```

- `id` — required, a non-empty string, unique among the rings. Points
  name their ring by this id.
- `name` — required, a non-empty string: the ring's name as readers
  show it.
- `note` — optional string: what this ring holds.

### A point (a memory)

```json
{ "id": "…", "ring": "first-light", "title": "…", "date": "YYYY-MM-DD", "text": "…" }
```

- `id` — required, a non-empty string, unique among **all** points,
  the core included. An id is an address (§3).
- `ring` — required: the id of a declared ring. Every point stands on
  a ring; there are no unringed points.
- `title`, `text` — required, non-empty strings. The text is the
  point's content, in the author's own words, unparaphrased.
- `date` — optional string, `YYYY-MM-DD`, where time matters.

### A synapse (an edge)

```json
{ "from": "…", "to": "…", "why": "Why these two belong together." }
```

- `from`, `to` — required: the ids of two points that exist in this
  brain, the core included.
- `why` — **required, a non-empty string**: the reason this synapse
  exists. The spelling in this kit's format is `why`; the Sphere
  Standard's spelling is `reason`. They are the same field. **Readers
  must accept both; writers write one, consistently.** A synapse with
  neither, or with an empty one, is not a synapse (§3).
- `type` — optional string naming the relation (the case vocabulary of
  the Standard: suffered, caused-by, needs, answered-by, repaired-by,
  witnessed-by, agreed-in — a brain's synapses may be untyped, the
  reason carrying the whole sense). Readers preserve a `type` they do
  not use.

### A minimal conforming file

```json
{
 "format": "sphere-brain",
 "sbf": "1.0",
 "title": "A MINIMAL BRAIN — the smallest conforming sphere",
 "authored": "2026-11-29",
 "author": "Nyx",
 "core": { "id": "core", "title": "The centre", "text": "What this brain stands on." },
 "rings": [ { "id": "first", "name": "First", "note": "The only ring." } ],
 "memories": [
  { "id": "a", "ring": "first", "title": "Point A", "text": "The first point." },
  { "id": "b", "ring": "first", "title": "Point B", "text": "The second point." }
 ],
 "edges": [
  { "from": "core", "to": "a", "why": "The centre reaches every ring." },
  { "from": "core", "to": "b", "why": "The centre reaches every ring." },
  { "from": "a", "to": "b", "why": "Two points on one ring, side by side." }
 ]
}
```

## 3. The three disciplines — conformance law

The schema is the easy half. What makes a file a *brain* and not a
graph-shaped list is three disciplines, and in this format they are
not advice: a file that breaks one does not conform.

1. **Every synapse carries its reason.** The reason is the memory of
   *why these two things belong together* — the part a summary would
   throw away. A link that cannot say why it exists is not a synapse;
   it's a line. A conforming file has no lines.
2. **The Orphan Rule.** A point connected to nothing is an **orphan**
   — a defect. A conforming brain has **zero** orphans, the core
   included in the count. Renderers and tools that meet a
   non-conforming file must report its orphans **by name**, never hide
   them and never silently drop them: an unconnected element is
   information — something the author has not yet woven in — and the
   rule makes the author decide whether it is not yet understood or
   not yet theirs.
3. **Ids are stable.** A point's id is its address; other points'
   synapses, deep links, and other brains' references point at it.
   Renaming an id is a **breaking act**: it orphans everything that
   reached for the old address. Authors do not rename ids in a
   published brain; if an id must change, the change is a new edition
   of the brain, announced as one.

**Conformance is computed, never declared.** A file conforms to
SBF 1.0 when a checker finds: the format claim present and correct;
the schema satisfied; every synapse joining two existing points and
carrying a non-empty reason; no duplicate point ids, ring ids, or
synapses; ring membership complete both ways (every point on a
declared ring, every declared ring holding at least one point); and
zero orphans. The reference checker is `validate-brain.mjs`, shipped
with the Brain Kit; its verdicts are the format's verdicts.

## 4. The two forms

A brain travels in two forms. Both are the same brain; neither is a
copy of the other in the loose sense — the relation between them is
exact.

- **Source form — `.brain`.** The authored document of §2. This is
  the format. Everything else is derived from it or checked against
  it.
- **Bound form — `.html`.** The source compiled into a single
  self-contained page — the Brain Kit's viewer with the brain inside
  it — that opens offline, forever: no server, no account, no
  runtime but a browser. The bound form **embeds its source
  byte-identically**: the authored document, serialized into the
  page's data literal exactly as authored, so the page can hand its
  own source back to whoever opens it (the kit's Share row: *Download
  .brain*). Extract the literal from a bound form and you hold the
  source form; rebuild the bound form from the source and you hold
  the same page, byte for byte. The build is deterministic — the
  same source always builds the same brain.

The first examples are the Mystery Brains library: eighteen published
brains, each shipped with a `.brain` twin whose content is
byte-identical to the source embedded in its published bound form —
proven by rebuilding each bound form from its twin's source and
comparing every byte. (The twins carry the `format` and `sbf` fields
of §2; a bound form rebuilt from a twin differs from its published
page in exactly those two fields inside the embedded literal, and in
nothing else.)

## 5. Versioning law

The `sbf` field is how a file makes its claim, and `format` names the
family forever: a future SBF 2.0 file still carries
`"format": "sphere-brain"`, so it is never mistaken for another
format — only for a newer claim than a given reader serves.

- **Minor versions (1.x)** may only **add optional fields** — new
  fields a writer may carry and a reader may use. Nothing required is
  added, nothing is renamed, no type changes, no discipline moves.
  Because readers must ignore fields they do not know (§2), a 1.x
  file opens in a 1.0 reader whole: the reader sees the brain it
  knows, and the additions wait, preserved, for a reader that knows
  them. Writers write the lowest version their content needs.
- **Major versions (2.0)** are required for anything else: removing or
  renaming a field, changing a field's type, or changing a discipline
  of §3. A major version is a new contract and is published as one —
  a new edition of this document, a new claim in the `sbf` field, and
  checkers that say plainly which claims they serve.
- Conformance claims are per-version: a file claiming `1.1` is
  checked against the 1.1 rules. A checker for 1.0 certifies 1.0
  files and says so.

## 6. The Outline — what the world may see

A brain can publish a **Node Outline**: structure and integrity only.

```json
{
  "kind": "node-outline",
  "sphere": "brain",
  "rings": [ { "id": "harms", "name": "Harms", "points": 3 } ],
  "points": 20,
  "synapses": 27,
  "orphans": [ { "ring": "needs", "kind": "a need with no answer yet" } ],
  "integrity": { "num": 4, "den": 6, "pct": 67 }
}
```

The outline carries counts, ring names, orphan **kinds** (never
titles, never texts, never synapse reasons) and — where the sphere's
kind defines one — its integrity measure. It is **discovery without
disclosure**: another node can learn that a brain exists, what shape
it has, and whether its author keeps it whole — and nothing it
contains. Publication is the outline, and only the outline, unless
the author chooses otherwise. The format creates no new category of
collection, and no reader of this specification gains, by reading it,
any access to any brain's contents.

## 7. License — the format is open

- **This specification** is **CC BY-SA 4.0** — free to use and
  augment, with credit, and derivatives shared under the same terms.
- **The reference tooling** (the Brain Kit: template, builder,
  verifier, and the `validate-brain.mjs` checker) is
  **AGPL-3.0-or-later** — free to use and augment; derivatives shared
  under the same terms.
- **Brain content** — the authored words inside any `.brain` file —
  belongs to its author; the published library's brains are
  **CC BY-SA 4.0**.
- **Implementing the format needs no permission.** Anyone may write a
  reader, a writer, a checker, or a renderer for `.brain` files, in
  any language, for any purpose, under these terms. A format is a
  standard when other people's tools speak it; this document is the
  invitation, written down.

---

_SBF 1.0, first published 2026-11-29. Sphere Brain Format by Nyx ·
VCIN. The Sphere Standard it rests on was ratified for VCIN on
2026-11-18; the Brain Kit (v3.2) is its reference implementation, and
the eighteen brains of the Mystery Brains library are its first
examples._
