# THE D.B. COOPER BRAIN — 20-panel carousel: panel map (REDO set, 2026-11-28)

Standard (80, 2026-11-28): a full 20-panel carousel per brain, built from REAL
screenshots of the actual brain app running — not data re-renders.

This set was re-captured in full from the REDONE brain (70 memories,
120 connections, 71 points incl. Core — replacing the launch set's 65/99/66).

Source app: `/home/hatch/workspace/battle-training/study/case-brain-cooper-20261128/db-cooper-brain.html` (the canonical brain file; the published web edition at
veritaso.github.io/mystery-brains adds only a fixed footer nav strip).
Capture: Playwright + Chromium headless, viewport 1080×1350 (4:5), driving the
app's own controls — its filter chips, selectPoint(), and its rotation/zoom
parameters (the drag/pinch parameters). The app's idle auto-rotation was frozen
(SG.drag set; rotY sampled twice, unchanged) so each view is the exact state
described. No app content, text, or styling was altered. Panels 01 and 20 are
the designed cover/QR cards. Panels 02–19 are unedited screenshots of the
running app.

**01.png** — Cover card (designed)
  - designed card in the launch design on (16, 20, 24); case name, year 1971, the counts (70 memories · 120 connections · 7 rings) and the "brain of the public record" framing, ring motif in the brain's own ring colours
**02.png** — The whole sphere — full brain view, every point lit
  - App state: Reset (all rings, no selection, preamble below); view zoomed with the app's own distance control (SG.dist reset fit→660, the pinch-zoom parameter); framing: filter bar at top
  - Audit: count chip reads '71 of 71 points'; legend reads '71 points that matter — the Core and 70 memories' — TRUE counts for the redone brain (71 points incl. Core)
**03.png** — The preamble — the brain's own READ ME FIRST framing card under the sphere
  - App state: initial load state — showPreamble() in the detail pane, no selection, default view; framing: filter bar at top; count chip '71 of 71 points'
**04.png** — The centre point open — THE CASE, one breath
  - App state: selectPoint('core') → showCore(); detail framing (card top at 400px)
**05.png** — Ring view — TIMELINE (filter chip active, 12 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'TIMELINE' clicked (FILT.ring='timeline'); sphere shows that ring lit, count chip reads '12 of 71 points' (11 ring memories + the Core)
**06.png** — Ring view — THE MAN (filter chip active, 11 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE MAN' clicked (FILT.ring='the-man'); sphere shows that ring lit, count chip reads '11 of 71 points' (10 ring memories + the Core)
**07.png** — Ring view — EVIDENCE (filter chip active, 12 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'EVIDENCE' clicked (FILT.ring='evidence'); sphere shows that ring lit, count chip reads '12 of 71 points' (11 ring memories + the Core)
**08.png** — Ring view — THE MONEY (filter chip active, 8 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE MONEY' clicked (FILT.ring='the-money'); sphere shows that ring lit, count chip reads '8 of 71 points' (7 ring memories + the Core)
**09.png** — Ring view — SUSPECTS (filter chip active, 13 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'SUSPECTS' clicked (FILT.ring='suspects'); sphere shows that ring lit, count chip reads '13 of 71 points' (12 ring memories + the Core)
**10.png** — Ring view — THEORIES (filter chip active, 9 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THEORIES' clicked (FILT.ring='theories'); sphere shows that ring lit, count chip reads '9 of 71 points' (8 ring memories + the Core)
**11.png** — Ring view — THE SEARCH (filter chip active, 12 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE SEARCH' clicked (FILT.ring='the-search'); sphere shows that ring lit, count chip reads '12 of 71 points' (11 ring memories + the Core)
**12.png** — Featured point — 8:13 p.m. — the jump (the jump)
  - App state: selectPoint('t-jump') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [74.2, -28.7, -27]); detail framing
**13.png** — Featured point — Dan Cooper — and the D.B. error (the name)
  - App state: selectPoint('m-name') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-22.6, -110.1, 19]); detail framing
**14.png** — Featured point — The forgotten tie (the tie)
  - App state: selectPoint('e-tie') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-69.5, 37.3, 120.5]); detail framing
**15.png** — Featured point — Tena Bar, February 10, 1980 (the money found)
  - App state: selectPoint('mo-tena') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [157.7, -73.5, 0]); detail framing
**16.png** — Featured point — Duane Weber — the deathbed confession (the Weber candidacy)
  - App state: selectPoint('s-weber') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [101.3, 167.1, -58.5]); detail framing
**17.png** — Featured point — Died in the jump (the died theory)
  - App state: selectPoint('th-died') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-109.9, 191.7, -77]); detail framing
**18.png** — Connections view — Tena Bar — 10 connections: the point's synapses lit in the sphere, its card below
  - App state: selectPoint('mo-tena') with the point faced front and view zoomed (SG.dist=700); the app draws the selected point's edges bright; sphere framing
**19.png** — Still open — the brain's own 'What remains unknown' point, card open
  - App state: selectPoint('th-unknowns') → showMemory() detail card; detail framing. (Actual screenshot used instead of a designed card, per the standard.)
**20.png** — QR download card (designed)
  - the case QR-art (posts/cooper-qr-art.png, regenerated from the redone brain) padded 1080x1080 -> 1080x1350 on (16, 20, 24); decode-verified in this final padded form (OpenCV + zxing) to https://veritaso.github.io/mystery-brains/db-cooper-brain.html

## Audit

- 20 files, all 1080×1350, all SHA-256 distinct — no duplicates.
- Panel 02 chips read the TRUE counts of the redone brain: '71 of 71 points' + '71 points that matter — the Core and 70 memories'. PASS.
- Ring chips (05–11) match the authored ring sizes + Core, in ring order. PASS.
- Perceptual check: closest pair 05/06 (average-hash distance 2/256) — adjacent ring views of the same sphere; the live count chips read at capture time differ ('12 of 71' vs '11 of 71') and a different ring is lit, so the states are genuinely different, but the two frames are near-identical at thumbnail scale — the expected ring-view family resemblance, closer here than in any other set. Not a duplicate: different filter state, different chip, different lit ring.
- Panel 20 QR decodes in final padded form on both engines. PASS.
