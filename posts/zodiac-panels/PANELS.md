# THE ZODIAC BRAIN — 20-panel carousel: panel map (REDO set, 2026-11-28)

Standard (80, 2026-11-28): a full 20-panel carousel per brain, built from REAL
screenshots of the actual brain app running — not data re-renders.

This set was re-captured in full from the REDONE brain (76 memories,
120 connections, 77 points incl. Core — replacing the launch set's 122
connections at the same 76 memories).

Source app: `/home/hatch/workspace/battle-training/study/case-brain-zodiac-20261128/zodiac-brain.html` (the canonical brain file; the published web edition at
veritaso.github.io/mystery-brains adds only a fixed footer nav strip).
Capture: Playwright + Chromium headless, viewport 1080×1350 (4:5), driving the
app's own controls — its filter chips, selectPoint(), and its rotation/zoom
parameters (the drag/pinch parameters). The app's idle auto-rotation was frozen
(SG.drag set; rotY sampled twice, unchanged) so each view is the exact state
described. No app content, text, or styling was altered. Panels 01 and 20 are
the designed cover/QR cards. Panels 02–19 are unedited screenshots of the
running app.

**01.png** — Cover card (designed)
  - designed card in the launch design on (16, 20, 24); case name, years 1968–69, the counts (76 memories · 120 connections · 7 rings) and the "brain of the public record" framing, ring motif in the brain's own ring colours
**02.png** — The whole sphere — full brain view, every point lit
  - App state: Reset (all rings, no selection, preamble below); view zoomed with the app's own distance control (SG.dist reset fit→660, the pinch-zoom parameter); framing: filter bar at top
  - Audit: count chip reads '77 of 77 points'; legend reads '77 points that matter — the Core and 76 memories' — TRUE counts for the redone brain (77 points incl. Core)
**03.png** — The preamble — the brain's own READ ME FIRST framing card under the sphere
  - App state: initial load state — showPreamble() in the detail pane, no selection, default view; framing: filter bar at top; count chip '77 of 77 points'
**04.png** — The centre point open — THE CASE, one breath
  - App state: selectPoint('core') → showCore(); detail framing (card top at 400px)
**05.png** — Ring view — THE ATTACKS (filter chip active, 12 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'THE ATTACKS' clicked (FILT.ring='attacks'); sphere shows that ring lit, count chip reads '12 of 77 points' (11 ring memories + the Core)
**06.png** — Ring view — THE LETTERS & CIPHERS (filter chip active, 20 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'THE LETTERS & CIPHERS' clicked (FILT.ring='letters'); sphere shows that ring lit, count chip reads '20 of 77 points' (19 ring memories + the Core)
**07.png** — Ring view — THE MAN (filter chip active, 9 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'THE MAN' clicked (FILT.ring='the-man'); sphere shows that ring lit, count chip reads '9 of 77 points' (8 ring memories + the Core)
**08.png** — Ring view — EVIDENCE (filter chip active, 11 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'EVIDENCE' clicked (FILT.ring='evidence'); sphere shows that ring lit, count chip reads '11 of 77 points' (10 ring memories + the Core)
**09.png** — Ring view — SUSPECTS (filter chip active, 12 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'SUSPECTS' clicked (FILT.ring='suspects'); sphere shows that ring lit, count chip reads '12 of 77 points' (11 ring memories + the Core)
**10.png** — Ring view — THE INVESTIGATION (filter chip active, 10 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'THE INVESTIGATION' clicked (FILT.ring='investigation'); sphere shows that ring lit, count chip reads '10 of 77 points' (9 ring memories + the Core)
**11.png** — Ring view — THEORIES (filter chip active, 9 of 77 points)
  - App state: Reset, then the app's own ring filter chip 'THEORIES' clicked (FILT.ring='theories'); sphere shows that ring lit, count chip reads '9 of 77 points' (8 ring memories + the Core)
**12.png** — Featured point — Lake Berryessa — the costume (Berryessa)
  - App state: selectPoint('a-berryessa') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-0.6, 83.7, -7.3]); detail framing
**13.png** — Featured point — The car door — his signature at the scene (the car door)
  - App state: selectPoint('a-car-door') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [27.6, -68.8, -39.5]); detail framing
**14.png** — Featured point — December 2020 — the Z340 falls (the Z340 solved)
  - App state: selectPoint('l-z340-solved') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [48, 103.3, 4.2]); detail framing
**15.png** — Featured point — The composite sketch — the case's most famous face (the sketch)
  - App state: selectPoint('m-sketch') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [120.5, 72, -32.3]); detail framing
**16.png** — Featured point — The 2002 partial DNA profile — a machine for saying no (the DNA profile)
  - App state: selectPoint('e-dna-2002') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-7.6, 150.7, -86.7]); detail framing
**17.png** — Featured point — CANDIDACY — Arthur Leigh Allen, the only man police ever named (the Allen candidacy)
  - App state: selectPoint('s-allen') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-51, -52.8, 190.3]); detail framing
**18.png** — Connections view — The Stine letter — 2 connections: the point's synapses lit in the sphere, its card below
  - App state: selectPoint('l-stine-letter') with the point faced front and view zoomed (SG.dist=700); the app draws the selected point's edges bright; sphere framing
**19.png** — Still open — the brain's own 'What remains unknown — plainly' point, card open
  - App state: selectPoint('t-unknown') → showMemory() detail card; detail framing. (Actual screenshot used instead of a designed card, per the standard.)
**20.png** — QR download card (designed)
  - the case QR-art (posts/zodiac-qr-art.png, regenerated from the redone brain) padded 1080x1080 -> 1080x1350 on (16, 20, 24); decode-verified in this final padded form (OpenCV + zxing) to https://veritaso.github.io/mystery-brains/zodiac-brain.html

## Audit

- 20 files, all 1080×1350, all SHA-256 distinct — no duplicates.
- Panel 02 chips read the TRUE counts of the redone brain: '77 of 77 points' + '77 points that matter — the Core and 76 memories'. PASS.
- Ring chips (05–11) match the authored ring sizes + Core, in ring order. PASS.
- Perceptual check: closest pair 05/06 (average-hash distance 7/256) — adjacent ring views of the same sphere, different ring lit and different count chip, as designed. No near-duplicates beyond the expected ring-view family resemblance.
- Panel 20 QR decodes in final padded form on both engines. PASS.
