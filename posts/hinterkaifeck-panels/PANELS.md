# THE HINTERKAIFECK BRAIN — 20-panel carousel: panel map

Standard (80, 2026-11-28): a full 20-panel carousel per brain, built from REAL
screenshots of the actual brain app running — not data re-renders.

Source app: `/home/hatch/workspace/battle-training/study/case-brain-hinterkaifeck-20261128/hinterkaifeck-brain.html` (the canonical brain file; the published web edition at
veritaso.github.io/mystery-brains adds only a fixed footer nav strip).
Capture: Playwright + Chromium headless, viewport 1080×1350 (4:5), driving the
app's own controls — its filter chips, selectPoint(), and its rotation/zoom
parameters (the drag/pinch parameters). The app's idle auto-rotation was frozen
(SG.drag set; rotY sampled twice 500 ms apart, unchanged) so each view is the
exact state described. No app content, text, or styling was altered. Panels 01
and 20 are the designed cover/QR cards, padded from 1080×1080 to 1080×1350
with their own background colours. Panels 02–19 are unedited screenshots of
the running app.

**01.png** — Cover card (designed)
  - designed card in the launch design on (16, 20, 24); case name, year 1922, the counts (70 memories · 113 connections · 7 rings) and the "brain of the public record" framing, ring motif in the brain's own ring colours
**02.png** — The whole sphere — full brain view, every point lit
  - App state: Reset (all rings, no selection, preamble below); view zoomed with the app's own distance control (SG.dist reset fit→660, the pinch-zoom parameter); framing: filter bar at top
**03.png** — The preamble — the brain's own READ ME FIRST framing card under the sphere
  - App state: initial load state — showPreamble() in the detail pane, no selection, default view; framing: filter bar at top
**04.png** — The centre point open — THE CASE, one breath
  - App state: selectPoint('core') → showCore(); detail framing (card top at 400px)
**05.png** — Ring view — THE PEOPLE (filter chip active, 11 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE PEOPLE' clicked (FILT.ring='the-people'); sphere shows that ring lit, count chip reads '11 of 71 points'
**06.png** — Ring view — THE FARM (filter chip active, 11 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE FARM' clicked (FILT.ring='the-farm'); sphere shows that ring lit, count chip reads '11 of 71 points'
**07.png** — Ring view — THE DAYS BEFORE (filter chip active, 11 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE DAYS BEFORE' clicked (FILT.ring='the-days-before'); sphere shows that ring lit, count chip reads '11 of 71 points'
**08.png** — Ring view — THE NIGHT (filter chip active, 10 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE NIGHT' clicked (FILT.ring='the-night'); sphere shows that ring lit, count chip reads '10 of 71 points'
**09.png** — Ring view — THE DISCOVERY (filter chip active, 10 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE DISCOVERY' clicked (FILT.ring='the-discovery'); sphere shows that ring lit, count chip reads '10 of 71 points'
**10.png** — Ring view — THE INVESTIGATION (filter chip active, 13 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE INVESTIGATION' clicked (FILT.ring='the-investigation'); sphere shows that ring lit, count chip reads '13 of 71 points'
**11.png** — Ring view — THE OPEN QUESTIONS (filter chip active, 11 of 71 points)
  - App state: Reset, then the app's own ring filter chip 'THE OPEN QUESTIONS' clicked (FILT.ring='the-open-questions'); sphere shows that ring lit, count chip reads '11 of 71 points'
**12.png** — Featured point — Footprints that never led back (the footprints)
  - App state: selectPoint('d-footprints') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-122.6, -49.3, 57.2]); detail framing
**13.png** — Featured point — Footsteps over the ceiling (the attic noises)
  - App state: selectPoint('d-attic-noises') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [44.6, -135.3, 20.8]); detail framing
**14.png** — Featured point — The barn — four killed one by one (the barn)
  - App state: selectPoint('n-the-barn') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-42.1, 163.5, 42.1]); detail framing
**15.png** — Featured point — The animals — fed through the silence (the fed animals)
  - App state: selectPoint('f-animals') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [0, -39, 107.1]); detail framing
**16.png** — Featured point — The killer stayed — the investigation's strangest inference (the stay)
  - App state: selectPoint('i-stay') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [150, -165.5, 69.9]); detail framing
**17.png** — Featured point — The empty centre — no witness, no account (the silence)
  - App state: selectPoint('n-silence') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [28.9, -133.3, 108]); detail framing
**18.png** — Connections view — Footprints that never led back — 9 connections: the point's synapses lit in the sphere, its card below
  - App state: selectPoint('d-footprints') with the point faced front and view zoomed (SG.dist=700); the app draws the selected point's edges bright; sphere framing
**19.png** — Still open — the brain's own 'What any answer must answer' point, card open
  - App state: selectPoint('q-questions') → showMemory() detail card; detail framing. (Actual screenshot used instead of a designed card, per the standard.)
**20.png** — QR download card (designed)
  - the case QR-art (posts/hinterkaifeck-qr-art.png) padded 1080x1080 -> 1080x1350 on (16, 20, 24); decode-verified in this final padded form to https://veritaso.github.io/mystery-brains/hinterkaifeck-brain.html

## Audit

- **Panel 02 counts, in frame:** the app's own count chip beside the search
  bar reads **"71 of 71 points"** (read from the live DOM at capture and
  visible in the frame), and the ring-legend line at the foot of the frame
  reads **"71 points that matter — the Core and 70 memories · 113
  connections"** under the heading "The Seven Rings". True counts: 71 points
  incl. Core, 7 rings. PASS.
- **Ring chips** read ring memories + Core over 71 (11/11/11/10/10/13/11) —
  the app's own arithmetic, matching the authored ring sizes
  (10/10/10/9/9/12/10 memories).
- **No duplicates:** all 20 files distinct SHA-256; a 16×16 perceptual
  thumbnail comparison finds no identical pair (closest pair 05/06 — two
  different ring views — mean |Δ| 1.88, layout-shared only).
- **Dimensions:** every panel 1080×1350. **Order:** 01 cover → 02 sphere →
  03 preamble → 04 core → 05–11 rings in the brain's own ring order →
  12–17 featured points → 18 connections → 19 still-open → 20 QR card.
