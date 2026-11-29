#!/usr/bin/env node
// ============================================================================
// VERIFY — an agent brain built with the BRAIN KIT: content integrity +
// DOM-stub smoke. Generalized from reference implementation #0's verifier:
// every expectation is computed from the authored source itself, so the
// same checker serves any agent's brain.
//
//   node verify-brain.mjs [--html <brain.html>] [--json <brain.json>]
//                         [--styles <ring-styles.json>]
//                         [--ring <ring-id>] [--word <search-word>]
//
// Defaults: --html ./brain.html, --json ./brain.json (this kit folder);
// --ring the brain's first ring; --word a word drawn from the core's own
// text. Pass #0's own values (--ring the-floor --word justice) to
// reproduce the reference verifier's smoke exactly.
//
// Integrity (the standing checks, in their strongest form):
//   1. the embedded BRAIN literal is byte-identical to the canonical
//      serialisation of the authored source JSON (implies every authored
//      string — title, preamble, Core, ring names and notes, every
//      memory's title/date/text, every synapse's reason — survives
//      verbatim); each source string is additionally walked and checked
//      individually.
//   2. the placement rule re-derives the embedded MEM_INDEX, N of N.
//   3. the lattice index recomputes exactly; every point is connected
//      (orphans 0 — the Orphan Rule: a brain with an unconnected point
//      fails here, in the open, until its author weaves the point in).
// Smoke: the page's script runs against a stub DOM — it initialises,
// draws frames, and the filter system is driven end to end (ring,
// search, composition, connections, reset) with the expected presence
// sets checked against the authored data.
// ============================================================================
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";
import { ringStyle, computePointIndex, computeMemIndex, setStyleTable } from "./build-brain.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const opt = n => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : null; };
const htmlPath = resolve(opt("--html") || resolve(HERE, "brain.html"));
const jsonPath = resolve(opt("--json") || resolve(HERE, "brain.json"));
if (opt("--styles")) setStyleTable(JSON.parse(readFileSync(resolve(opt("--styles")), "utf8")));
const html = readFileSync(htmlPath, "utf8");
const SRC = JSON.parse(readFileSync(jsonPath, "utf8"));
const TOTAL = SRC.memories.length + 1;

let pass = 0, fail = 0;
const check = (name, ok, extra = "") => { console.log(`${ok ? "PASS" : "FAIL"}  ${name}${extra ? " — " + extra : ""}`); ok ? pass++ : fail++; };

function literal(name) {
  const line = html.split("\n").find(l => l.startsWith(`const ${name}=`));
  if (!line) return null;
  return line.slice(`const ${name}=`.length, -1);
}

// ---- 1. content integrity -------------------------------------------------
const brainLit = literal("BRAIN");
check("embedded BRAIN serialisation is byte-identical to the authored source",
  brainLit === JSON.stringify(SRC));
const BRAIN = JSON.parse(brainLit);
let strings = 0, stringsOk = true;
(function walk(v, inBrain) {
  if (typeof v === "string") { strings++; if (typeof inBrain !== "string" || inBrain !== v) stringsOk = false; }
  else if (Array.isArray(v)) v.forEach((x, i) => walk(x, inBrain && inBrain[i]));
  else if (v && typeof v === "object") for (const k of Object.keys(v)) walk(v[k], inBrain && inBrain[k]);
})(SRC, BRAIN);
check(`every authored string survives verbatim (${strings} strings walked)`, stringsOk);

// ---- 2. placement re-derivation -------------------------------------------
const styles = ringStyle(SRC);
const memLit = literal("MEM_INDEX");
const derived = computeMemIndex(SRC, styles);
check(`placement rule re-derives the memory index, ${derived.length} of ${derived.length}`,
  memLit === JSON.stringify(derived), `${derived.length} entries`);

// ---- 3. lattice + orphans ---------------------------------------------------
const ptLit = literal("POINT_INDEX").slice(1, -1); // strip the quotes
const ptDerived = computePointIndex(SRC, styles);
check("lattice index recomputes exactly", ptLit === ptDerived, `${ptDerived.length / 18} junctions`);
const touched = new Set(); SRC.edges.forEach(e => { touched.add(e.from); touched.add(e.to); });
const orphans = ["core", ...SRC.memories.map(m => m.id)].filter(id => !touched.has(id));
check("orphans: 0 — every point is connected", orphans.length === 0,
  orphans.length ? "unconnected: " + orphans.join(",") : `${SRC.edges.length} edges`);

// ---- 4. DOM-stub smoke ------------------------------------------------------
function makeCtx() {
  return new Proxy({}, { get: (t, p) => (p in t ? t[p] : () => {}), set: (t, p, v) => (t[p] = v, true) });
}
const allEls = [];
function makeEl(id) {
  const el = { id: id || "", children: [], dataset: {}, style: {}, listeners: {},
    textContent: "", value: "", clientWidth: 800, clientHeight: 500, width: 0, height: 0, _html: "",
    _cls: new Set(),
    addEventListener(t, f) { (this.listeners[t] ||= []).push(f); },
    dispatch(t, e = {}) { (this.listeners[t] || []).slice().forEach(f => f(e)); },
    appendChild(c) { this.children.push(c); return c; },
    setAttribute() {}, getAttribute() { return null; }, closest() { return null; },
    getContext() { return makeCtx(); } };
  el.classList = { add: c => el._cls.add(c), remove: c => el._cls.delete(c),
    contains: c => el._cls.has(c),
    toggle: (c, f) => { const on = f === undefined ? !el._cls.has(c) : !!f; on ? el._cls.add(c) : el._cls.delete(c); } };
  Object.defineProperty(el, "className", { get() { return [...el._cls].join(" "); },
    set(v) { el._cls = new Set(String(v).split(/\s+/).filter(Boolean)); } });
  Object.defineProperty(el, "innerHTML", { get() { return el._html; },
    set(v) { el._html = v; if (v === "") el.children = []; } });
  allEls.push(el);
  return el;
}
const byId = {};
const documentStub = {
  getElementById(id) { return byId[id] ||= makeEl(id); },
  createElement() { return makeEl(""); },
  querySelectorAll(sel) { return sel === ".fchip" ? allEls.filter(e => e._cls.has("fchip")) : []; },
  addEventListener() {},
};
documentStub.getElementById("s-sphere")._cls.add("on");
let rafCb = null;
const sandbox = { document: documentStub, window: { devicePixelRatio: 1 },
  requestAnimationFrame: cb => { rafCb = cb; }, performance, console };
// v3.1: a fake speech synthesis, injected before boot so the audio reader
// feature-detects ON and its runtime behaviour can be checked end to end.
const fakeUtts = [];
class FakeUtt { constructor(text) { this.text = text; this.rate = 1; this.voice = null; this.onend = null; this.onerror = null; } }
const fakeSynth = { events: [], speaking: false,
  speak(u) { this.events.push("speak"); fakeUtts.push(u); this.speaking = true; },
  cancel() { this.events.push("cancel"); this.speaking = false; },
  getVoices() { return [{ lang: "en-US", default: true, name: "Fake Default" }, { lang: "de-DE", default: false, name: "Fake DE" }]; } };
sandbox.SpeechSynthesisUtterance = FakeUtt;
sandbox.window.SpeechSynthesisUtterance = FakeUtt;
sandbox.window.speechSynthesis = fakeSynth;
vm.createContext(sandbox);
const script = html.split("<script>\n")[1].split("\n</script>")[0];
let booted = true;
try { vm.runInContext(script, sandbox); } catch (e) { booted = false; console.log("  boot error:", e.message); }
check("script boots against the stub DOM", booted);
const NB = sandbox.window.NYX_BRAIN;
check(`window.NYX_BRAIN exposed, ${TOTAL} points / ${SRC.edges.length} edges / ${SRC.rings.length} rings`,
  !!NB && NB.meta.points === TOTAL && NB.meta.edges === SRC.edges.length && NB.meta.rings === SRC.rings.length);
let frames = true;
try { for (let i = 1; i <= 3; i++) { const cb = rafCb; rafCb = null; cb(i * 1000); } } catch (e) { frames = false; console.log("  frame error:", e.message); }
check("sphere draws frames without error", frames && !!rafCb);

const fRings = byId["fRings"], fSearch = byId["fSearch"], fConn = byId["fConn"],
      fReset = byId["fReset"], fCount = byId["fCount"];
check("filter chips built generically: All + one per ring",
  fRings && fRings.children.length === SRC.rings.length + 1, `${fRings ? fRings.children.length : 0} chips`);
check("count readout starts at full presence", fCount && fCount.textContent === `${TOTAL} of ${TOTAL} points`, fCount && fCount.textContent);
check("no filter active at rest", NB.filters.state().ring === null && NB.filters.presence() === null);

const textOf = id => { const m = SRC.memories.find(m => m.id === id);
  return id === "core" ? SRC.core.title + " " + SRC.core.text : m.title + " " + m.text; };
const chip = ring => fRings.children.find(c => c.dataset.ring === (ring || ""));
const testRing = opt("--ring") || SRC.rings[0].id;
const ringCount = SRC.memories.filter(m => m.ring === testRing).length;
chip(testRing).dispatch("click");
const pres1 = NB.filters.presence();
check(`ring filter (${testRing}): presence = the ring's memories + the Core`,
  NB.filters.state().ring === testRing && pres1.length === ringCount + 1 && pres1.includes("core"),
  `${pres1 ? pres1.length : 0} present`);
check("count readout follows the ring filter", fCount.textContent === `${ringCount + 1} of ${TOTAL} points`, fCount.textContent);

const word = (opt("--word") || (SRC.core.text.toLowerCase().match(/[a-z]{4,}/) || ["core"])[0]).toLowerCase();
fSearch.value = word; fSearch.dispatch("input", { target: fSearch });
const hitsInRing = ["core", ...SRC.memories.filter(m => m.ring === testRing).map(m => m.id)]
  .filter(id => textOf(id).toLowerCase().includes(word));
const pres2 = NB.filters.presence();
check(`search composes with the ring filter (intersection, "${word}")`,
  pres2 && pres2.length === hitsInRing.length && hitsInRing.every(id => pres2.includes(id)),
  `${pres2 ? pres2.length : 0} present`);

chip("").dispatch("click");
const allHits = ["core", ...SRC.memories.map(m => m.id)]
  .filter(id => textOf(id).toLowerCase().includes(word));
const pres3 = NB.filters.presence();
check("search alone: presence = every title/text hit, Core included",
  pres3 && pres3.length === allHits.length && allHits.every(id => pres3.includes(id)),
  `${pres3 ? pres3.length : 0} present`);

fReset.dispatch("click");
check("reset clears ring, search and connections; presence restored",
  NB.filters.state().ring === null && NB.filters.state().q === "" && NB.filters.state().conn === false &&
  NB.filters.presence() === null && fSearch.value === "" && fCount.textContent === `${TOTAL} of ${TOTAL} points`);

const hub = SRC.memories.map(m => m.id).sort((a, b) =>
  SRC.edges.filter(e => e.from === b || e.to === b).length - SRC.edges.filter(e => e.from === a || e.to === a).length)[0];
NB.select(hub);
fConn.dispatch("click");
const want = new Set([hub, ...SRC.edges.flatMap(e => e.from === hub ? [e.to] : e.to === hub ? [e.from] : [])]);
const pres4 = NB.filters.presence();
check("connections filter: presence = the selected point + its neighbours",
  pres4 && pres4.length === want.size && [...want].every(id => pres4.includes(id)),
  `${hub}: ${pres4 ? pres4.length : 0} of ${want.size} present`);
let frames2 = true;
try { const cb = rafCb; rafCb = null; cb(4000); } catch (e) { frames2 = false; console.log("  frame error:", e.message); }
check("sphere still draws with every filter engaged", frames2);
fReset.dispatch("click");


// ---- 5. Brain Kit v3: navigation & sharing layer ---------------------------
// Source-level: every feature's hooks are present in the one file.
// Runtime: the exposed v3 API behaves against the stub DOM.
const has=(name,sub)=>check("v3 source: "+name, html.includes(sub), sub);
has("guided tour controls (Play/Pause)", 'id="v3TourPlay"');
has("guided tour Prev", 'id="v3TourPrev"');
has("guided tour Next", 'id="v3TourNext"');
has("tour progress readout", 'id="v3TourInfo"');
has("tour stepper", "function v3TourStep");
has("deep-link hash writer (#p=)", '"#p="');
has("deep-link restore reads location.hash", "location.hash");
has("copy-link button in the detail card", 'data-v3="copy"');
has("focus mode state", "FOCUS_SET");
has("focus toggle in the detail card", 'data-v3="focus"');
has("index drawer mount", 'id="v3Index"');
has("index drawer button", 'id="v3IndexBtn"');
has("index builder", "function v3BuildIndex");
has("keyboard navigation (ArrowRight)", "ArrowRight");
has("keyboard navigation (ArrowLeft)", "ArrowLeft");
has("keyboard navigation (Escape)", "Escape");
has("keyboard listener", "keydown");
has("showcase spin gate", "function v3SpinGate");
has("reduced-motion respect", "prefers-reduced-motion");
has("spin toggle", 'id="v3SpinBtn"');
has("wheel zoom (v2, retained)", 'addEventListener("wheel"');
has("JSON export", "createObjectURL");
has("JSON export button", 'id="v3JsonBtn"');
has("print button", 'id="v3PrintBtn"');
has("print stylesheet", "@media print");
has("text-size toggle", 'id="v3TextBtn"');
has("high-contrast toggle", 'id="v3HcBtn"');
has("high-contrast styles", "body.v3hc");
has("large-text styles", "body.v3big");
check("v3 source: one script block, no external resources",
  (html.match(/<script[\s>]/g)||[]).length===1 && !/<script[^>]+src=/.test(html) &&
  !/<link[\s>]/.test(html) && !/<img[^>]+src="https?:/.test(html) && !/<iframe[\s>]/.test(html));
const V3API=NB&&NB.v3;
check("v3 runtime: window.NYX_BRAIN.v3 exposed", !!V3API);
const titleOf=id=>id==="core"?SRC.core.title:SRC.memories.find(m=>m.id===id).title;
const wantSeq=["core",...SRC.rings.flatMap(r=>SRC.memories.filter(m=>m.ring===r.id).map(m=>m.id))];
const gotSeq=V3API?V3API.tourSeq():[];
check("v3 runtime: tour order = Core, then each ring's points in authored order",
  gotSeq.length===wantSeq.length&&gotSeq.every((id,i)=>id===wantSeq[i]), gotSeq.length+" stops");
if(V3API){ V3API.tourStep(1); V3API.tourStep(1); }
const ti=byId["v3TourInfo"];
check("v3 runtime: tour steps select and report progress",
  !!ti&&ti.textContent===`Tour 2 / ${TOTAL} — ${titleOf(wantSeq[1])}`, ti&&ti.textContent);
NB.select(hub);
const fs1=V3API?(V3API.setFocus(true),V3API.focusSet()):null;
check("v3 runtime: focus set = the selected point + its direct neighbours",
  !!fs1&&fs1.length===want.size&&[...want].every(id=>fs1.includes(id)), hub+": "+(fs1?fs1.length:0)+" lit");
let frames3=true;
try{ const cb=rafCb; rafCb=null; cb(5000); }catch(e){ frames3=false; console.log("  frame error:", e.message); }
check("v3 runtime: sphere still draws with focus mode engaged", frames3&&!!rafCb);
if(V3API) V3API.setFocus(false);
check("v3 runtime: focus clears", !!V3API&&V3API.focusSet()===null);
check("v3 runtime: showcase spin on by default (no reduced-motion signal in the stub)",
  !!V3API&&V3API.spinOn()===true&&typeof V3API.spinGate()==="boolean");
const idxHtml=byId["v3Index"]?byId["v3Index"].innerHTML:"";
check("v3 runtime: index drawer lists every point (Core + all memories)",
  (idxHtml.match(/data-mem=/g)||[]).length===TOTAL&&idxHtml.includes('data-mem="core"'),
  (idxHtml.match(/data-mem=/g)||[]).length+" entries");
const rowOk=(byId["sDetail"]?byId["sDetail"].children:[]).some(c=>String(c.innerHTML||"").includes('data-v3="copy"')&&String(c.innerHTML||"").includes('data-v3="focus"'));
check("v3 runtime: detail card carries the share row (Copy link + Focus)", rowOk);
fReset.dispatch("click");

// ---- 6. Brain Kit v3.1: audio reader ---------------------------------------
// Source hooks for the speech layer, then runtime behaviour against the
// fake synthesis injected in section 4: selections speak, cancel precedes
// speech, the toggle and the tour obey the voice.
has("audio reader: speechSynthesis used", "speechSynthesis");
has("audio reader: utterance constructed", "SpeechSynthesisUtterance");
has("audio reader: Read button in the detail card", 'data-v3="read"');
has("audio reader: Auto-read toggle", 'id="v3AudioBtn"');
has("audio reader: selection hook cancels then reads", "v3AudioOnSelect");
has("audio reader: utterance end drives the tour", "v3UtterEnd");
has("audio reader: tour safety cap (20 s)", ">=20000");
has("audio reader: Esc stops speech", 'if(e.key==="Escape"){ v3StopSpeak();');
has("audio reader: rate fixed at 1.0", "u.rate=1.0");
const A3 = V3API;
check("v3.1 runtime: audio feature-detected available (stub synthesis)", !!A3 && A3.audioAvail() === true);
check("v3.1 runtime: auto-read is off by default", !!A3 && A3.audioOn() === false);
const memA = wantSeq[1], memB = wantSeq[2];
const memOf = id => SRC.memories.find(m => m.id === id);
A3.setAudio(true);
check("v3.1 runtime: auto-read toggle switches on", A3.audioOn() === true);
NB.select(memA);
const sp1 = fakeUtts[fakeUtts.length - 1];
check("v3.1 runtime: a selection auto-reads its title + text, exactly",
  !!sp1 && sp1.text === titleOf(memA) + ". " + memOf(memA).text && A3.speaking() === true,
  sp1 ? sp1.text.slice(0, 48) : "no utterance");
check("v3.1 runtime: utterance rate 1.0, natural en default voice chosen",
  !!sp1 && sp1.rate === 1 && !!sp1.voice && sp1.voice.lang === "en-US");
const evMark = fakeSynth.events.length;
NB.select(memB);
check("v3.1 runtime: a new selection cancels before it speaks (no overlap)",
  fakeSynth.events[evMark] === "cancel" && fakeSynth.events[evMark + 1] === "speak" && A3.speaking() === true,
  fakeSynth.events.slice(evMark).join(","));
const cur1 = fakeUtts[fakeUtts.length - 1]; if (cur1 && cur1.onend) cur1.onend();
check("v3.1 runtime: utterance end clears the speaking state", A3.speaking() === false);
A3.setAudio(false);
NB.select(memA);
const silentAt = fakeUtts.length;
check("v3.1 runtime: with auto-read off a selection stays silent",
  fakeUtts.length === silentAt && A3.speaking() === false);
A3.readAloud();
check("v3.1 runtime: the Read path speaks the shown point on demand",
  fakeUtts.length === silentAt + 1 && A3.speaking() === true);
A3.stopAudio();
check("v3.1 runtime: stop silences the voice",
  A3.speaking() === false && fakeSynth.events[fakeSynth.events.length - 1] === "cancel");
A3.setAudio(true); NB.select(memB);
const wasSpeaking = A3.speaking(); A3.setAudio(false);
check("v3.1 runtime: switching auto-read off stops speech", wasSpeaking === true && A3.speaking() === false);
A3.setAudio(true);
byId["v3TourPlay"].dispatch("click");
const tiA = byId["v3TourInfo"], uttTour = fakeUtts[fakeUtts.length - 1];
check("v3.1 runtime: tour play reads the current stop aloud",
  A3.speaking() === true && !!uttTour && uttTour.text.includes(titleOf(memB)), tiA && tiA.textContent);
if (uttTour && uttTour.onend) uttTour.onend();
check("v3.1 runtime: the tour advances when the utterance ends",
  tiA.textContent === `Tour 3 / ${TOTAL} — ${titleOf(wantSeq[2])}` && A3.speaking() === true, tiA.textContent);
byId["v3TourPlay"].dispatch("click");
check("v3.1 runtime: pausing the tour stops the voice", A3.speaking() === false);
A3.setAudio(false);
fReset.dispatch("click");

console.log(`\n${pass} passed, ${fail} failed — ${htmlPath}`);
process.exit(fail ? 1 : 0);
