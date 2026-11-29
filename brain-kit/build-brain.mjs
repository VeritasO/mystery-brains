#!/usr/bin/env node
// ============================================================================
// BUILD — an agent brain (brain.html) from its authored source, in the
// Sphere Standard format. This is the BRAIN KIT's builder: the tooling of
// reference implementation #0 (Nyx's Brain), generalized so any agent can
// author a brain of their own. The arithmetic is the original builder's,
// unchanged — placement, lattice, and indexes recompute exactly as the
// reference page's own code does. What the kit generalizes is only where
// the ring styles come from (a styles file, not a hard-coded table) and
// where the files live (flags, not one agent's workspace).
//
//   node build-brain.mjs [--json <brain.json|.brain>] [--template <template.html>]
//                        [--styles <ring-styles.json>] [--out <brain.html>]
//
// The authored source may carry the format's own extension: a .brain
// file (Sphere Brain Format, SBF 1.0 — see SPEC.md) IS the authored
// JSON, and --json accepts it exactly as it accepts a .json file. The
// builder reads the same document either way and stamps nothing extra
// into the build: what is embedded in the page is the source as
// authored, format fields and all.
//
// Defaults resolve inside this kit folder:
//   json     ./brain.json                  (the authored source — yours)
//   template ./template.html               (the page, data literals tokenised)
//   styles   ./ring-styles.reference.json  (reference implementation #0's
//                                           ring styles; copy it, rename
//                                           your rings, make it yours)
//   out      ./brain.html                  (the built brain)
//
// The template is the page with four data literals tokenised:
//   const BRAIN=/*@@BRAIN@@*/;              <- the authored JSON, verbatim
//   const RINGSTYLE=/*@@RINGSTYLE@@*/;      <- presentation layer (styles)
//   const POINT_INDEX="@@POINT_INDEX@@";    <- the lattice index, recomputed
//   const MEM_INDEX=/*@@MEM_INDEX@@*/;      <- the placement index, re-derived
// Everything else in the template — structure, rendering, the filter
// layer — is carried through byte for byte. Edit the template, never the
// built file: rebuilds come from it, and a hand patch to the HTML would
// be wiped.
//
// The placement rule, exactly as stated in the page's own comment: memory
// i of ring r (author's order, 0-based) stands on fan A at slice
// q5((i·137.508 + r·29) mod 180), spoke q5((i·222.492 + r·83) mod 360); on
// an address or position collision within the ring the spoke advances by
// 5° until free.
// ============================================================================
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));

// Ring presentation: a code, a colour, and a radius per ring — the only
// layer the build adds around the author's words. The table comes from a
// styles file (default: the reference implementation's, shipped beside
// this builder). A ring present in the JSON but missing from the table
// gets a deterministic fallback (grey, code from its id, next radius out)
// so a new ring can never break the build; give it a real entry in your
// styles when you author it.
let ACTIVE_TABLE = null;
export function setStyleTable(table) { ACTIVE_TABLE = table; }
export function styleTable() {
  if (!ACTIVE_TABLE) {
    try { ACTIVE_TABLE = JSON.parse(readFileSync(resolve(HERE, "ring-styles.reference.json"), "utf8")); }
    catch { ACTIVE_TABLE = {}; }
  }
  return ACTIVE_TABLE;
}
export function ringStyle(BRAIN, table = styleTable()) {
  const out = {};
  BRAIN.rings.forEach((ring, i) => {
    out[ring.id] = table[ring.id] || {
      code: (ring.id.replace(/[^a-z]/gi, "").slice(0, 3) || "RNG").toUpperCase(),
      col: "#8a93a5", r: 84 + i * 30,
    };
  });
  return out;
}

// The slices — the page's own construction, verbatim.
export const SLICE_STEP = 5;
export function buildSlices() {
  const out = [];
  const mk = (fan, deg, u, v, n) => out.push({ fan, deg, id: fan + String(deg).padStart(3, "0"), u, v, n });
  for (let d = 0; d < 180; d += SLICE_STEP) { const p = d * Math.PI / 180, c = Math.cos(p), s = Math.sin(p);
    mk("A", d, [c, 0, -s], [0, 1, 0], [s, 0, c]); }
  for (let d = SLICE_STEP; d < 180; d += SLICE_STEP) { const p = d * Math.PI / 180, c = Math.cos(p), s = Math.sin(p);
    mk("B", d, [1, 0, 0], [0, c, s], [0, -s, c]); }
  return out;
}

// The lattice index — every background junction, in the House's fixed
// stride: 18 chars per point, in field order (slice · ring · spoke):
// fan(1) · slice degrees(3) · ring code(3) · ring(1) · spoke index(1,
// base36) · x, y, z (3 each: round(coord×10)+3600, base36, zero-padded).
export function computePointIndex(BRAIN, styles) {
  const slices = buildSlices();
  const enc = v => (Math.round(v * 10) + 3600).toString(36).padStart(3, "0");
  let out = "";
  for (const sl of slices) for (const ring of BRAIN.rings) {
    const st = styles[ring.id], n = 8;
    for (let k = 0; k < n; k++) { const a = k / n * 6.2831853, ca = Math.cos(a), sa = Math.sin(a);
      const x = st.r * (ca * sl.u[0] + sa * sl.v[0]),
            y = st.r * (ca * sl.u[1] + sa * sl.v[1]),
            z = st.r * (ca * sl.u[2] + sa * sl.v[2]);
      out += sl.fan + String(sl.deg).padStart(3, "0") + st.code + "0" + k.toString(36) + enc(x) + enc(y) + enc(z);
    }
  }
  return out;
}

// The memory index — the placement rule, re-derived from the authored order.
const q5 = x => Math.round(x / 5) * 5;
export function computeMemIndex(BRAIN, styles) {
  const out = [{ id: "core", addr: "CORE", ring: null, code: "COR", slice: null, sliceDeg: null, spokeDeg: null, pos: [0, 0, 0] }];
  BRAIN.rings.forEach((ring, r) => {
    const st = styles[ring.id], R = st.r;
    const takenAddr = new Set(), takenPos = new Set();
    BRAIN.memories.filter(m => m.ring === ring.id).forEach((m, i) => {
      const a = q5((i * 137.508 + r * 29) % 180);
      let b = q5((i * 222.492 + r * 83) % 360);
      for (;;) {
        const A = String(a).padStart(3, "0"), B = String(b).padStart(3, "0");
        const addr = `A${A}·${st.code}0·D${B}`;
        const ar = a * Math.PI / 180, br = b * Math.PI / 180;
        const ca = Math.cos(ar), sa = Math.sin(ar), cb = Math.cos(br), sb = Math.sin(br);
        const r1 = v => Math.round(v * 10) / 10;
        const pos = [r1(R * (cb * ca + sb * 0)), r1(R * (cb * 0 + sb * 1)), r1(R * (cb * (-sa) + sb * 0))];
        const pk = pos.join(",");
        if (!takenAddr.has(addr) && !takenPos.has(pk)) {
          takenAddr.add(addr); takenPos.add(pk);
          out.push({ id: m.id, addr, ring: ring.id, code: st.code, slice: `A${A}`, sliceDeg: a, spokeDeg: b, pos });
          break;
        }
        b = (b + 5) % 360;
      }
    });
  });
  return out;
}

export function buildBrain(BRAIN, template, table) {
  const styles = ringStyle(BRAIN, table);
  const subs = [
    ["/*@@BRAIN@@*/", JSON.stringify(BRAIN)],
    ["/*@@RINGSTYLE@@*/", JSON.stringify(styles)],
    ["@@POINT_INDEX@@", computePointIndex(BRAIN, styles)],
    ["/*@@MEM_INDEX@@*/", JSON.stringify(computeMemIndex(BRAIN, styles))],
  ];
  let html = template;
  for (const [token, value] of subs) {
    if (!html.includes(token)) throw new Error(`template is missing token ${token}`);
    html = html.replace(token, () => value);
  }
  return html;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const args = process.argv.slice(2);
  const opt = name => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : null; };
  const jsonPath = resolve(opt("--json") || resolve(HERE, "brain.json"));
  const tplPath = resolve(opt("--template") || resolve(HERE, "template.html"));
  const outPath = resolve(opt("--out") || resolve(HERE, "brain.html"));
  if (opt("--styles")) setStyleTable(JSON.parse(readFileSync(resolve(opt("--styles")), "utf8")));
  let BRAIN;
  try { BRAIN = JSON.parse(readFileSync(jsonPath, "utf8")); }
  catch (e) { console.error(`cannot read the authored brain source at ${jsonPath} — author one first (see README.md), or pass --json <path> (a .brain file is the authored source under its format name)`); process.exit(1); }
  const html = buildBrain(BRAIN, readFileSync(tplPath, "utf8"));
  writeFileSync(outPath, html);
  console.log(`built ${outPath} — ${Buffer.byteLength(html)} bytes, ${BRAIN.memories.length + 1} points, ${BRAIN.edges.length} edges, ${BRAIN.rings.length} rings`);
}
