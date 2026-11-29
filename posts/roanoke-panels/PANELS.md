# THE ROANOKE BRAIN — 20-panel carousel: panel map

Standard (80, 2026-11-28): a full 20-panel carousel per brain, built from REAL
screenshots of the actual brain app running — not data re-renders.

Source app: `/home/hatch/workspace/battle-training/study/case-brain-roanoke-20261128/roanoke-brain.html` (the canonical brain file; the published web edition at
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
  - designed card in the launch design on (16, 20, 24); case name, year 1587, the counts (72 memories · 118 connections · 7 rings) and the "brain of the public record" framing, ring motif in the brain's own ring colours
**02.png** — The whole sphere — full brain view, every point lit
  - App state: Reset (all rings, no selection, preamble below); view zoomed with the app's own distance control (SG.dist reset fit→660, the pinch-zoom parameter); framing: filter bar at top
**03.png** — The preamble — the brain's own READ ME FIRST framing card under the sphere
  - App state: initial load state — showPreamble() in the detail pane, no selection, default view; framing: filter bar at top
**04.png** — The centre point open — THE CASE, one breath
  - App state: selectPoint('core') → showCore(); detail framing (card top at 400px)
**05.png** — Ring view — THE PEOPLE (filter chip active, 13 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THE PEOPLE' clicked (FILT.ring='the-people'); sphere shows that ring lit, count chip reads '13 of 73 points'
**06.png** — Ring view — THE VOYAGES (filter chip active, 11 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THE VOYAGES' clicked (FILT.ring='the-voyages'); sphere shows that ring lit, count chip reads '11 of 73 points'
**07.png** — Ring view — THE COLONY (filter chip active, 13 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THE COLONY' clicked (FILT.ring='the-colony'); sphere shows that ring lit, count chip reads '13 of 73 points'
**08.png** — Ring view — THE PARTING (filter chip active, 8 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THE PARTING' clicked (FILT.ring='the-parting'); sphere shows that ring lit, count chip reads '8 of 73 points'
**09.png** — Ring view — THE RETURN (filter chip active, 11 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THE RETURN' clicked (FILT.ring='the-return'); sphere shows that ring lit, count chip reads '11 of 73 points'
**10.png** — Ring view — THEORIES (filter chip active, 12 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THEORIES' clicked (FILT.ring='theories'); sphere shows that ring lit, count chip reads '12 of 73 points'
**11.png** — Ring view — THE OPEN QUESTIONS (filter chip active, 11 of 73 points)
  - App state: Reset, then the app's own ring filter chip 'THE OPEN QUESTIONS' clicked (FILT.ring='the-open-questions'); sphere shows that ring lit, count chip reads '11 of 73 points'
**12.png** — Featured point — CROATOAN — the carved post (the post)
  - App state: selectPoint('r-post') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-51, -52.8, 190.3]); detail framing
**13.png** — Featured point — The birth of Virginia Dare — 18 August 1587 (the birth)
  - App state: selectPoint('c-birth') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-20.5, 82.6, 116.2]); detail framing
**14.png** — Featured point — The agreement — the carved name and the cross (the agreement)
  - App state: selectPoint('p-agreement') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-5.2, -163.5, 59.3]); detail framing
**15.png** — Featured point — The dismantled town — houses taken down, nothing burned (the dismantled town)
  - App state: selectPoint('r-dismantled') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-34.9, -200.9, -6.2]); detail framing
**16.png** — Featured point — Assimilation with the Croatoan — the carving's own reading (the Croatoan theory, labeled a theory in the brain)
  - App state: selectPoint('th-croatoan') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-109.9, 191.7, -77]); detail framing
**17.png** — Featured point — The empty centre — what is not known (the unknown)
  - App state: selectPoint('q-unknown') → showMemory() detail card open; sphere rotated so the point faces front (rotY=atan2(−x, −z) of its stored position [-214.8, -90.3, -124]); detail framing
**18.png** — Connections view — CROATOAN — the carved post — 6 connections: the point's synapses lit in the sphere, its card below
  - App state: selectPoint('r-post') with the point faced front and view zoomed (SG.dist=700); the app draws the selected point's edges bright; sphere framing
**19.png** — Still open — the brain's own 'What any explanation must answer' point, card open
  - App state: selectPoint('th-questions') → showMemory() detail card; detail framing. (Actual screenshot used instead of a designed card, per the standard.)
**20.png** — QR download card (designed)
  - the case QR-art (posts/roanoke-qr-art.png) padded 1080x1080 -> 1080x1350 on (16, 20, 24); decode-verified in this final padded form to https://veritaso.github.io/mystery-brains/roanoke-brain.html

## Audit

- **Panel 02 counts, in frame:** the app's own count chip beside the search
  bar reads **"73 of 73 points"** (read from the live DOM at capture and
  visible in the frame), and the ring-legend line at the foot of the frame
  reads **"73 points that matter — the Core and 72 memories · 118
  connections"** under the heading "The Seven Rings". True counts: 73 points
  incl. Core, 7 rings. PASS.
- **Ring chips** read ring memories + Core over 73 (13/11/13/8/11/12/11) —
  the app's own arithmetic, matching the authored ring sizes
  (12/10/12/7/10/11/10 memories).
- **No duplicates:** all 20 files distinct SHA-256; a 16×16 perceptual
  thumbnail comparison finds no identical pair (closest pair 13/14 — two
  different featured-point cards — mean |Δ| 0.81 at thumbnail scale, but
  11.62 over the card-title strip and 15.75 over the sphere area at full
  resolution: different points, different rotations).
- **Dimensions:** every panel 1080×1350. **Order:** 01 cover → 02 sphere →
  03 preamble → 04 core → 05–11 rings in the brain's own ring order →
  12–17 featured points → 18 connections → 19 still-open → 20 QR card.
