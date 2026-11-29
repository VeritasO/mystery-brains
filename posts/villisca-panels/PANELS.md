# THE VILLISCA BRAIN — 20-panel carousel: panel map

Standard (80, 2026-11-28): a full 20-panel carousel per brain, built from REAL
screenshots of the actual brain app running — not data re-renders.

Source app: `/home/hatch/workspace/battle-training/study/case-brain-villisca-20261128/villisca-brain.html` (the canonical brain file; the published web edition at
veritaso.github.io/mystery-brains adds only a fixed footer nav strip).
Capture: Playwright + Chromium headless, viewport 1080×1350 (4:5), driving the
app's own controls — its filter chips, selectPoint(), and its rotation/zoom
parameters (the drag/pinch parameters). The app's idle auto-rotation was frozen
(SG.drag set; rotY sampled twice, unchanged) so each view is the exact state
described. No app content, text, or styling was altered. Panels 01 and 20 are
the designed cover/QR cards. Panels 02–19 are unedited screenshots of the
running app.

**01.png** — Cover card (designed)
  - designed card in the launch design on (16, 20, 24); case name, year 1912, the counts (70 memories · 114 connections · 7 rings) and the "brain of the public record" framing, ring motif in the brain's own ring colours
**02.png** — The whole sphere — full brain view, every point lit
  - App state: Reset (all rings, no selection, preamble below); view zoomed with the app's own distance control (SG.dist reset fit→660, the pinch-zoom parameter); framing: filter bar at top
  - Audit: count chip reads '71 of 71 points'; legend reads '71 points that matter — the Core and 70 memories' — TRUE counts (71 points incl. Core)
**03.png** — The preamble — the brain's own READ ME FIRST framing card under the sphere
  - App state: initial load state — showPreamble() in the detail pane, no selection, default view; framing: filter bar at top; count chip '71 of 71 points'
**04.png** — The centre point open — THE CASE, one breath
  - App state: selectPoint('core') → showCore(); detail framing (card top at 400px)
**05.png** — Ring view — THE PEOPLE (filter chip active, 12 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE PEOPLE' clicked (FILT.ring='the-people'); sphere shows that ring lit, count chip reads '12 of 71 points' (11 ring memories + the Core)
**06.png** — Ring view — THE TOWN (filter chip active, 10 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE TOWN' clicked (FILT.ring='the-town'); sphere shows that ring lit, count chip reads '10 of 71 points' (9 ring memories + the Core)
**07.png** — Ring view — THE EVENING (filter chip active, 10 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE EVENING' clicked (FILT.ring='the-evening'); sphere shows that ring lit, count chip reads '10 of 71 points' (9 ring memories + the Core)
**08.png** — Ring view — THE NIGHT (filter chip active, 11 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE NIGHT' clicked (FILT.ring='the-night'); sphere shows that ring lit, count chip reads '11 of 71 points' (10 ring memories + the Core)
**09.png** — Ring view — THE DISCOVERY (filter chip active, 10 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE DISCOVERY' clicked (FILT.ring='the-discovery'); sphere shows that ring lit, count chip reads '10 of 71 points' (9 ring memories + the Core)
**10.png** — Ring view — THE CANDIDACIES (filter chip active, 12 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE CANDIDACIES' clicked (FILT.ring='the-candidacies'); sphere shows that ring lit, count chip reads '12 of 71 points' (11 ring memories + the Core)
**11.png** — Ring view — THE OPEN QUESTIONS (filter chip active, 12 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE OPEN QUESTIONS' clicked (FILT.ring='the-open-questions'); sphere shows that ring lit, count chip reads '12 of 71 points' (11 ring memories + the Core)
**12.png** — Featured point — The Children's Day program — the last evening (Children's Day)
  - App state: selectPoint('e-childrens-day') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-69.5, 37.3, 120.5]); detail framing
**13.png** — Featured point — The axe — the family's own (the axe)
  - App state: selectPoint('e-axe') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-69.5, 124.7, -18.6]); detail framing
**14.png** — Featured point — The coverings — faces, mirrors, glass (the coverings)
  - App state: selectPoint('n-coverings') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-140.4, 99.8, 24.8]); detail framing
**15.png** — Featured point — The bacon — four pounds beside the axe (the bacon)
  - App state: selectPoint('n-bacon') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-150.1, 15.2, -86.7]); detail framing
**16.png** — Featured point — The marshal's walk — 'somebody murdered in every bed' (the marshal)
  - App state: selectPoint('d-horton') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [101.3, 167.1, -58.5]); detail framing
**17.png** — Featured point — CANDIDACY — the Rev. George Kelly: confession, recantation, acquittal (the Kelly candidacy)
  - App state: selectPoint('c-kelly') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-109.9, 191.7, -77]); detail framing
**18.png** — Connections view — The coverings — 5 connections: the point's synapses lit in the sphere, its card below
  - App state: selectPoint('n-coverings') with the point faced front and view zoomed (SG.dist=700); the app draws the selected point's edges bright; sphere framing
**19.png** — Still open — the brain's own 'What any answer must answer' point, card open
  - App state: selectPoint('q-answer') → showMemory() detail card; detail framing. (Actual screenshot used instead of a designed card, per the standard.)
**20.png** — QR download card (designed)
  - the case QR-art (posts/villisca-qr-art.png) padded 1080x1080 -> 1080x1350 on (16, 20, 24); decode-verified in this final padded form (OpenCV + zxing) to https://veritaso.github.io/mystery-brains/villisca-brain.html

## Audit

- 20 files, all 1080×1350, all SHA-256 distinct — no duplicates.
- Panel 02 chips read the TRUE counts: '71 of 71 points' + '71 points that matter — the Core and 70 memories'. PASS.
- Ring chips (05–11) match the authored ring sizes + Core, in ring order. PASS.
- Perceptual check: closest pair 06/07 (average-hash distance 7/256) — adjacent ring views of the same sphere, different ring lit and different count chip, as designed. No near-duplicates beyond the expected ring-view family resemblance.
- Panel 20 QR decodes in final padded form on both engines. PASS.
