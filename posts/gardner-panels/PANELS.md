# THE GARDNER HEIST BRAIN — 20-panel carousel: panel map

Standard (80, 2026-11-28): a full 20-panel carousel per brain, built from REAL
screenshots of the actual brain app running — not data re-renders.

Source app: `/home/hatch/workspace/battle-training/study/case-brain-gardner-20261128/gardner-brain.html` (the canonical brain file; the published web edition at
veritaso.github.io/mystery-brains adds only a fixed footer nav strip).
Capture: Playwright + Chromium headless, viewport 1080×1350 (4:5), driving the
app's own controls — its filter chips, selectPoint(), and its rotation/zoom
parameters (the drag/pinch parameters). The app's idle auto-rotation was frozen
(SG.drag set; rotY sampled twice, unchanged) so each view is the exact state
described. No app content, text, or styling was altered. Panels 01 and 20 are
the designed cover/QR cards. Panels 02–19 are unedited screenshots of the
running app.

**01.png** — Cover card (designed)
  - designed card in the launch design on (16, 20, 24); case name, year 1990, the counts (71 memories · 117 connections · 7 rings) and the "brain of the public record" framing, ring motif in the brain's own ring colours
**02.png** — The whole sphere — full brain view, every point lit
  - App state: Reset (all rings, no selection, preamble below); view zoomed with the app's own distance control (SG.dist reset fit→660, the pinch-zoom parameter); framing: filter bar at top
  - Audit: count chip reads '72 of 72 points'; legend reads '72 points that matter — the Core and 71 memories' — TRUE counts (72 points incl. Core)
**03.png** — The preamble — the brain's own READ ME FIRST framing card under the sphere
  - App state: initial load state — showPreamble() in the detail pane, no selection, default view; framing: filter bar at top; count chip '72 of 72 points'
**04.png** — The centre point open — THE CASE, one breath
  - App state: selectPoint('core') → showCore(); detail framing (card top at 400px)
**05.png** — Ring view — THE MUSEUM (filter chip active, 10 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THE MUSEUM' clicked (FILT.ring='the-museum'); sphere shows that ring lit, count chip reads '10 of 72 points' (9 ring memories + the Core)
**06.png** — Ring view — THE NIGHT (filter chip active, 12 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THE NIGHT' clicked (FILT.ring='the-night'); sphere shows that ring lit, count chip reads '12 of 72 points' (11 ring memories + the Core)
**07.png** — Ring view — THE THIRTEEN (filter chip active, 12 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THE THIRTEEN' clicked (FILT.ring='the-thirteen'); sphere shows that ring lit, count chip reads '12 of 72 points' (11 ring memories + the Core)
**08.png** — Ring view — THE HUNT (filter chip active, 14 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THE HUNT' clicked (FILT.ring='the-hunt'); sphere shows that ring lit, count chip reads '14 of 72 points' (13 ring memories + the Core)
**09.png** — Ring view — THEORIES (filter chip active, 11 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THEORIES' clicked (FILT.ring='theories'); sphere shows that ring lit, count chip reads '11 of 72 points' (10 ring memories + the Core)
**10.png** — Ring view — THE EMPTY FRAMES (filter chip active, 9 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THE EMPTY FRAMES' clicked (FILT.ring='the-empty-frames'); sphere shows that ring lit, count chip reads '9 of 72 points' (8 ring memories + the Core)
**11.png** — Ring view — THE OPEN QUESTIONS (filter chip active, 10 of 72 points)
  - App state: Reset, then the app's own ring filter chip 'THE OPEN QUESTIONS' clicked (FILT.ring='the-open-questions'); sphere shows that ring lit, count chip reads '10 of 72 points' (9 ring memories + the Core)
**12.png** — Featured point — 1:24 a.m. — the buzzer and the disturbance (the buzzer)
  - App state: selectPoint('n-buzzer') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [64.4, 19.8, 92]); detail framing
**13.png** — Featured point — The Dutch Room — glass on marble (the cutting)
  - App state: selectPoint('n-cutting') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-75.7, -39, -75.7]); detail framing
**14.png** — Featured point — The Concert — Johannes Vermeer, c. 1664 (the Concert)
  - App state: selectPoint('t-concert') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-69.5, 37.3, 120.5]); detail framing
**15.png** — Featured point — The Storm on the Sea of Galilee — Rembrandt, 1633 (the Storm)
  - App state: selectPoint('t-storm') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [120.5, 72, -32.3]); detail framing
**16.png** — Featured point — 18 March 2013 — 'a high degree of confidence' (the announcement)
  - App state: selectPoint('h-announcement2013') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [28.9, -133.3, 108]); detail framing
**17.png** — Featured point — The frames hang — by the will's command (the frames)
  - App state: selectPoint('e-frames') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-109.9, 191.7, -77]); detail framing
**18.png** — Connections view — The Concert — 3 connections: the point's synapses lit in the sphere, its card below
  - App state: selectPoint('t-concert') with the point faced front and view zoomed (SG.dist=700); the app draws the selected point's edges bright; sphere framing
**19.png** — Still open — the brain's own 'The questions every account must answer' point, card open
  - App state: selectPoint('th-questions') → showMemory() detail card; detail framing. (Actual screenshot used instead of a designed card, per the standard.)
**20.png** — QR download card (designed)
  - the case QR-art (posts/gardner-qr-art.png) padded 1080x1080 -> 1080x1350 on (16, 20, 24); decode-verified in this final padded form (OpenCV + zxing) to https://veritaso.github.io/mystery-brains/gardner-brain.html

## Audit

- 20 files, all 1080×1350, all SHA-256 distinct — no duplicates.
- Panel 02 chips read the TRUE counts: '72 of 72 points' + '72 points that matter — the Core and 71 memories'. PASS.
- Ring chips (05–11) match the authored ring sizes + Core, in ring order. PASS.
- Perceptual check: closest pair 05/06 (average-hash distance 7/256) — adjacent ring views of the same sphere, different ring lit and different count chip, as designed. No near-duplicates beyond the expected ring-view family resemblance.
- Panel 20 QR decodes in final padded form on both engines. PASS.
