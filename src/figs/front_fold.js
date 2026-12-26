// The front-page animations (drafts for the author's review), in the look of tools/relay/explain.html.
// Two views of one tree, side by side and the same size: the linear diagram on the left and "Standard graph form" on
// the right. Four separate loops whose lengths are multiples of six seconds, so that they stay in step on one page
// (the author, 23 Dec 2026):
//   figures/front_1_linear.gif   30 s  a gracefully labelled tree becomes two copies; on the right the edges are pushed
//                                      out to scale, the tree comes down onto a line (d3-force), and nodes are folded
//                                      over, above the line only, until they stand in order with 0 at the left
//   figures/front_2_slide.gif    12 s  the slide rule (README Lemma 1): one arc slides as a solid thing, the nodes stay
//                                      put. One slide closes a loop (red in both views) and is taken back; one gives
//                                      another tree and is taken back
//   figures/front_3_right.gif    18 s  right slides (README Theorem 3): from the star, single steps to the right reach
//                                      a path, a tree at every step; then the same steps are taken back, one at a time
//   figures/front_4_leaf.gif     12 s  adding a leaf (README Lemma 6): one new longest arc and one new node, at the
//                                      right end and then at the left; then both are taken away
// Loops 2 to 4 end exactly where they begin. The left graph in them is a d3-force graph: an edge lets go, travels to
// its new pair of nodes, and the graph rearranges itself and comes to rest. Frames that repeat are stored once with a
// long delay, so the holds cost nothing in the file.
// Tree and labelling: the six-node example of the explainer.
// Needs playwright with chromium, ffmpeg, and d3-force (v3), which is not in the repo:
//   npm install --prefix /tmp/d3 d3-force@3
// Run: NODE_PATH=/tmp/d3/node_modules node src/figs/front_fold.js          (and again with VARIANT=five in front)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");
const d3 = require("d3-force");

// Two trees. The default is the six-node example of the explainer, numbered from 0 (figures/front_*.gif).
// VARIANT=five draws a five-node tree numbered from 1, two leaves above a stem of three (figures/five_*.gif).
// VARIANT=alpha draws one more loop, figures/slide_alpha.gif (18 s): what a slide does to an alpha-labelling. Its tree
// is found by search (alphaCase below): seven nodes, an alpha-labelling, one one-step slide that keeps every arc above
// the gap, and one that gives a tree but leaves an arc not above the gap (and no other gap works either).
function alphaCase(n) {
  const edges = P => P.map((a, i) => [a, a + i + 1]);                  // P[i] = left end of the arc of length i + 1
  const isTree = P => { const par = [...Array(n).keys()], f = x => { while (par[x] !== x) x = par[x] = par[par[x]]; return x; };
    for (const [a, b] of edges(P)) { const ra = f(a), rb = f(b); if (ra === rb) return false; par[ra] = rb; } return true; };
  const gaps = P => [...Array(n - 1).keys()].filter(g => edges(P).every(([a, b]) => a <= g && g < b));   // g = the gap between nodes g and g + 1
  const deg = P => { const d = Array(n).fill(0); for (const [a, b] of edges(P)) { d[a]++; d[b]++; } return d; };
  const steps = P => { const out = []; P.forEach((a, i) => { for (const b of [a - 1, a + 1]) if (b >= 0 && b + i + 1 < n) { const Q = P.slice(); Q[i] = b; if (isTree(Q)) out.push([i, Q]); } }); return out; };
  let best = null; const P = [];
  (function rec(i) { if (i === n - 1) { if (!isTree(P)) return; const d = deg(P), md = Math.max(...d); if (md !== 3) return;
      for (const g of gaps(P)) { const keep = steps(P).filter(x => gaps(x[1]).includes(g)), lose = steps(P).filter(x => gaps(x[1]).length === 0);
        for (const A of keep) for (const B of lose) { if (A[0] === B[0]) continue;
          const score = d.filter(x => x === 3).length * 10 + Math.abs(g - (n - 2) / 2) + (A[0] + B[0]) * 0.01;      // one branch node, a gap near the middle
          if (!best || score < best.score) best = { score, P: P.slice(), g, A, B }; } } return; }
    for (let a = 0; a + i + 1 < n; a++) { P[i] = a; rec(i + 1); } P.length = i; })(0);
  // as a rooted tree for the drawing code: breadth first from node 0
  const E = edges(best.P), TREE = [], seen = new Set([0]), queue = [0], idx = [];
  while (queue.length) { const p = queue.shift(); E.forEach(([a, b], i) => { const c = a === p ? b : b === p ? a : -1; if (c >= 0 && !seen.has(c)) { seen.add(c); queue.push(c); idx.push(i); TREE.push({ c, p, deg: 40 * TREE.length }); } }); }
  return { ...best, TREE, idx, lostArc: Q => edges(Q).map(([a, b]) => !(a <= best.g && best.g < b)) };
}
const ALPHA = process.env.VARIANT === "alpha" ? alphaCase(7) : null;
const V = ALPHA ? { pre: "alpha", off: 0, U: 60, cy: 230, LAB: [0, 1, 2, 3, 4, 5, 6], TREE: ALPHA.TREE, GROUND: [0, 1, 2, 3, 4, 5, 6], FOLDS: [], steps: [], stepT: [], stepHold: [] }
  : process.env.VARIANT === "five"
  ? { pre: "five", off: 1, U: 58, cy: 205, LAB: [0, 4, 3, 2, 1],
      TREE: [{ c: 1, p: 0, deg: -135 }, { c: 2, p: 0, deg: -45 }, { c: 3, p: 0, deg: 90 }, { c: 4, p: 3, deg: 90 }],
      GROUND: [0, -4, 3, -2, -1], FOLDS: [{ set: [3, 4], piv: 0 }, { set: [1], piv: 0 }],
      steps: [1, 2, 3, 1], stepT: [0.2, 1.1, 0.4], stepHold: [1.0, 1.5, 1.9] }
  : { pre: "front", off: 0, U: 60, cy: 230, LAB: [0, 5, 1, 4, 2, 3],
      TREE: [{ c: 1, p: 0, deg: 0 }, { c: 2, p: 0, deg: -135 }, { c: 3, p: 0, deg: -50 }, { c: 4, p: 1, deg: -50 }, { c: 5, p: 1, deg: 40 }],
      GROUND: [0, 5, -1, 4, 8, 7], FOLDS: [{ set: [2], piv: 0 }, { set: [4], piv: 1 }, { set: [5], piv: 1 }],
      steps: [1, 2, 3, 4, 1, 2], stepT: [0.1, 0.8, 0.25], stepHold: [1.0, 1.4, 1.8] };
const W = 1200, H = 485, FPS = 20, U = V.U, EQ = 115, LY = 380;
const LAB = V.LAB, TREE = V.TREE, GROUND = V.GROUND, N = LAB.length;   // LAB: node -> label (0-based; shown with V.off added); TREE: child, parent, direction (degrees); GROUND: where each node lands, in units from the root
const A = { cx: 900, cy: V.cy }, B = { cx: 300, cy: V.cy - 3 };   // B: the linear diagram, on the left (where the viewer acts); A: the standard graph, on the right (where the effect shows)
const MID = { cx: 600, cy: V.cy }, X0 = B.cx - (Math.min(...GROUND) + Math.max(...GROUND)) / 2 * U, XC = B.cx - (N - 1) / 2 * U;
TREE.forEach(e => { e.k = Math.abs(LAB[e.c] - LAB[e.p]); });
const KS = TREE.map(e => e.k).concat([N, N + 1]);             // the length of every arc, the two added leaves included
const cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };
const T = {                                                   // captions (in loops 2 to 4 the rule's name is the title at the top, and the two drawings keep their names underneath); "scale" is the author's wording, the rest are drafts
  start: "A gracefully labelled tree", scale: "Draw edge labels as lengths, to scale", land: "Lay the nodes on a line",
  fold: "Fold each node over until the nodes are in order", linear: "Linear diagram form", slide: "The slide rule",
  slideSub: "An edge can \u201cslide\u201d to any position,|as long as it keeps every node connected.",   // the author's wording
    right: "Right slides", rightSub: "As long as the edges don\u2019t cross, the labelling remains graceful"   /* the author's wording */,
  leaf: "Adding a leaf", leafSub: "The largest (or smallest) node can always accept a new leaf"   /* the author's wording */ };

function plane(s, c) {                                        // s[i] = how far edge i has been pushed out; c = centre
  const pos = [[0, 0]];
  TREE.forEach((e, i) => { const L = EQ + (e.k * U - EQ) * s[i], a = e.deg * Math.PI / 180;
    pos[e.c] = [pos[e.p][0] + L * Math.cos(a), pos[e.p][1] + L * Math.sin(a)]; });
  const xs = pos.map(q => q[0]), ys = pos.map(q => q[1]);
  const dx = c.cx - (Math.min(...xs) + Math.max(...xs)) / 2, dy = c.cy - (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] + dx, q[1] + dy]);
}
const run = (sec, fn) => { const n = Math.round(sec * FPS); for (let f = 0; f < n; f++) fn(ez((f + 1) / n), (f + 1) / n); };
const loopEdges = Q => { const E = Q.map((a, i) => [a, a + KS[i]]), keep = E.map(() => true);     // the edges left after stripping leaves
  for (let again = true; again;) { again = false; const deg = {};
    E.forEach((e, i) => { if (keep[i]) { deg[e[0]] = (deg[e[0]] || 0) + 1; deg[e[1]] = (deg[e[1]] || 0) + 1; } });
    E.forEach((e, i) => { if (keep[i] && (deg[e[0]] === 1 || deg[e[1]] === 1)) { keep[i] = false; again = true; } }); }
  return keep; };

// ---------- loop 1: the linear diagram is formed (four sections of six seconds) ----------
function formation() {
  const cur = { capA: 0, eq: 0, title: "", prev: "", tw: 1, tx: 600, px: 600, lab: LAB.slice(), nop: 1 }, centre = { ...MID }; let live = false, last = null;
  const title = (t, x = B.cx) => { cur.prev = cur.title; cur.px = cur.tx; cur.title = t; cur.tx = x; cur.tw = 0; };
  const still = () => { const P = plane(TREE.map(() => 0), centre); return { pos: P, ends: TREE.map(e => [...P[e.p], ...P[e.c]]) }; };
  const F = [], push = (pos, o = {}) => { last = [pos, o]; cur.tw = Math.min(1, cur.tw + 1 / (0.45 * FPS));
    F.push({ pos: pos.map(q => q.slice()), bend: 0, ring: -1, hl: -1, line: 0, ...cur, std: live ? still() : null, ...o }); };
  const hold = (sec, pos, o) => { for (let f = 0; f < Math.round(sec * FPS); f++) push(pos, o); };
  let mark = 0;
  const endSection = (name, secs = 6) => { const used = F.length - mark, want = secs * FPS; if (used > want) throw new Error(name + " runs " + used / FPS + " s");
    while (F.length - mark < want) push(last[0], { ...last[1], hl: -1, ring: -1 }); mark = F.length; };
  // the ordinary drawing, centred; it becomes two equal copies, which part
  const s = TREE.map(() => 0); title(T.start, 600); hold(2.4, plane(s, MID));
  live = true;
  run(1.5, (_, x) => { const w = x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;          // ease in and out
    cur.eq = w; cur.tx = MID.cx + (A.cx - MID.cx) * w; centre.cx = MID.cx + (A.cx - MID.cx) * w; centre.cy = MID.cy + (A.cy - MID.cy) * w;
    push(plane(s, { cx: MID.cx + (B.cx - MID.cx) * w, cy: MID.cy + (B.cy - MID.cy) * w })); });
  hold(0.9, plane(s, B)); title("", A.cx); hold(0.5, plane(s, B));   // the left copy goes unnamed until the right one has its name
  endSection("tree");
  // push the edges out, shortest first
  title(T.scale); hold(0.7, plane(s, B));
  const order = TREE.map((e, i) => i).sort((a, b) => TREE[a].k - TREE[b].k);
  for (const i of order) { run(TREE[i].k === 1 ? 0.7 : 0.9, w => { s[i] = w; push(plane(s, B), { hl: i }); }); hold(0.1, plane(s, B), { hl: i }); }
  endSection("to scale");
  // down onto the line: d3-force, played at two thirds of its speed
  title(T.land); hold(1.3, plane(s, B));
  const seat = i => X0 + GROUND[i] * U;
  const nodes = plane(s, B).map((q, i) => ({ index: i, x: q[0], y: q[1], vx: 0, vy: 0 }));
  const links = TREE.map(e => ({ source: e.c, target: e.p, len: e.k * U }));
  const fy = d3.forceY(LY), fx = d3.forceX(d => seat(d.index));
  const sim = d3.forceSimulation(nodes).stop().alphaDecay(0).alpha(1).velocityDecay(0.2)
    .force("thread", d3.forceLink(links).distance(l => l.len).strength(1).iterations(6)).force("row", fy).force("seat", fx);
  const rigid = () => { for (let it = 0; it < 30; it++) {      // threads exactly rigid, nothing below the line
    for (const l of links) { const a = l.source, b = l.target, dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy) || 1e-6, c = (d - l.len) / d / 2;
      a.x -= dx * c; a.y -= dy * c; b.x += dx * c; b.y += dy * c; }
    for (const n of nodes) if (n.y > LY) { n.y = LY; if (n.vy > 0) n.vy = 0; } } };
  const err = () => Math.max(...nodes.map(n => Math.hypot(n.x - seat(n.index), n.y - LY)));
  const land = [];
  for (let fr = 0, blend = -1; ;) {
    for (let k = 0; k < 2; k++) { const t = (fr + k / 2) / FPS; fy.strength(0.018 * ez(t / 0.5)); fx.strength(0.003 + 0.011 * ez(t / 1.0)); sim.tick(); rigid(); }
    fr++; if (blend < 0 && (err() < 3 || fr > 3.2 * FPS)) blend = 0;
    const u = blend < 0 ? 0 : ez(++blend / 5);
    land.push([nodes.map(n => [n.x + (seat(n.index) - n.x) * u, n.y + (LY - n.y) * u]), ez(fr / FPS / 0.45), ez(fr / FPS / 0.8)]);
    if (u >= 1) break;
  }
  for (let f = 0; f < Math.round(land.length * 1.5); f++) { const x = Math.min(land.length - 1, f / 1.5), a = Math.floor(x), b = Math.min(land.length - 1, a + 1), w = x - a;
    push(land[a][0].map((q, v) => [q[0] + (land[b][0][v][0] - q[0]) * w, q[1] + (land[b][0][v][1] - q[1]) * w]),
      { bend: land[a][1] + (land[b][1] - land[a][1]) * w, slope: 1, line: land[a][2] + (land[b][2] - land[a][2]) * w }); }
  const g = GROUND.slice(), at = () => g.map(k => [X0 + k * U, LY]), on = { bend: 1, line: 1 };
  hold(0.1, at(), on); endSection("landing");
  // fold one node at a time over its neighbour, above the line, length kept; then centre the row
  title(T.fold); hold(0.4, at(), on);
  for (const { set, piv } of V.FOLDS) { const from = g[set[0]] > g[piv] ? 0 : Math.PI, px0 = X0 + g[piv] * U;
    hold(0.2, at(), { ...on, ring: set[0] });
    run(0.85, w => { const th = from + (Math.PI - 2 * from) * w, p = at();
      for (const v of set) { const r = Math.abs(g[v] - g[piv]) * U; p[v] = [px0 + r * Math.cos(th), LY - r * Math.sin(th)]; } push(p, { ...on, ring: set[0] }); });
    for (const v of set) g[v] = 2 * g[piv] - g[v]; hold(0.25, at(), on); }
  run(0.6, w => push(at().map(q => [q[0] + (XC - X0) * w, q[1]]), on));
  const end = LAB.map(k => [XC + k * U, LY]); title(T.linear); run(0.5, (_, x) => { cur.capA = Math.max(0, 2 * x - 1); push(end, on); }); hold(3.0, end, on); endSection("folds", 12);
  return F;
}

// ---------- loops 2 to 4: the nodes stay on the line; arcs move ----------
// The left view as a d3-force graph. pairs[i] = the two nodes edge i joins.
function Graph(pairs, n) {
  const P = plane(TREE.map(() => 0), A), nodes = [...Array(n).keys()].map(i => ({ index: i, x: P[i][0], y: P[i][1] }));
  let links = pairs.map(([a, b], i) => ({ source: nodes[a], target: nodes[b], i })); const free = new Map();
  const fl = d3.forceLink(links).distance(84).strength(0.8);
  const sim = d3.forceSimulation(nodes).stop().alphaDecay(0.05).alphaTarget(0).velocityDecay(0.45)
    .force("link", fl).force("charge", d3.forceManyBody().strength(-520).distanceMax(300))
    .force("x", d3.forceX(A.cx).strength(0.05)).force("y", d3.forceY(LY - 85).strength(0.07)).force("collide", d3.forceCollide(24));
  const clamp = () => nodes.forEach(m => { m.x = Math.max(A.cx - 255, Math.min(A.cx + 255, m.x)); m.y = Math.max(LY - 185, Math.min(LY + 15, m.y)); });
  sim.alpha(1); for (let i = 0; i < 400; i++) { sim.tick(); clamp(); }
  return {
    cut(i, from, to) { free.set(i, { from, to, w: 0 });         // both pairs are given left end first, so the travelling edge never turns over
      links = links.filter(x => x.i !== i); fl.links(links); sim.alpha(Math.max(sim.alpha(), 0.2)); },
    setW(i, w) { free.get(i).w = w; },
    join(i, heat = 1) { const f = free.get(i); links.push({ source: nodes[f.to[0]], target: nodes[f.to[1]], i }); fl.links(links); free.delete(i); sim.alpha(heat); },
    addLeaf(at, i) { const p = nodes[at], m = { index: nodes.length, x: p.x + (p.x < A.cx ? -40 : 40), y: p.y - 40 };
      nodes.push(m); sim.nodes(nodes); links.push({ source: p, target: m, i }); fl.links(links); sim.alpha(0.9); },
    dropLeaf() { const m = nodes.pop(); links = links.filter(l => l.source !== m && l.target !== m); sim.nodes(nodes); fl.links(links); sim.alpha(0.8); },
    rest() { sim.alpha(Math.max(sim.alpha(), 0.3)); for (let i = 0; i < 400; i++) { sim.tick(); clamp(); } sim.alpha(0); },
    step() { if (sim.alpha() > 0.02) { sim.tick(3); clamp(); }
      const ends = [];
      for (let i = 0; i < links.length + free.size; i++) { const l = links.find(x => x.i === i);
        if (l) { ends.push([l.source.x, l.source.y, l.target.x, l.target.y]); continue; }
        // a travelling edge moves as a stick: its middle, its length and its angle change, turning the short way,
        // so it never shrinks to a point and never turns over
        const f = free.get(i), p = k => nodes[f.from[k]], q = k => nodes[f.to[k]], w = f.w;
        const a0 = Math.atan2(p(1).y - p(0).y, p(1).x - p(0).x); let a1 = Math.atan2(q(1).y - q(0).y, q(1).x - q(0).x), d = a1 - a0;
        while (d > Math.PI / 2) d -= Math.PI; while (d < -Math.PI / 2) d += Math.PI;
        const L0 = Math.hypot(p(1).x - p(0).x, p(1).y - p(0).y), L1 = Math.hypot(q(1).x - q(0).x, q(1).y - q(0).y), L = (L0 + (L1 - L0) * w) / 2, th = a0 + d * w;
        const mx = (p(0).x + p(1).x) / 2 * (1 - w) + (q(0).x + q(1).x) / 2 * w, my = (p(0).y + p(1).y) / 2 * (1 - w) + (q(0).y + q(1).y) / 2 * w;
        ends.push([mx - L * Math.cos(th), my - L * Math.sin(th), mx + L * Math.cos(th), my + L * Math.sin(th)]); }
      return { pos: nodes.map(m => [m.x, m.y]), ends }; },
  };
}
// One loop: `script` must leave everything as it found it. It is run once to warm the left graph up, then recorded.
function rule(caption, P0, seconds, script, opt = {}) {
  const P = P0.slice(), slot = LAB.slice(), lab = LAB.slice(), st = { nop: 1 }; let F = [];
  const nodeOf = k => slot.indexOf(k), graph = Graph(P.map((a, i) => [nodeOf(a), nodeOf(a + KS[i])]), N);
  const px = Q => Q.map((a, i) => [XC + a * U, XC + (a + KS[i]) * U]);
  const push = (o = {}) => F.push({ pos: slot.map(k => [XC + k * U, LY]), bend: 1, line: 1, ring: -1, hl: -1, arcs: px(P), lab: lab.slice(), nop: st.nop,
    capA: opt.sub ? 0 : 1, top: opt.noTop ? "" : caption, title: opt.sub || T.linear, prev: "", tw: 1, tx: B.cx, px: B.cx, topY: 134, std: graph.step(), ...o });
  const hold = (sec, o) => { for (let f = 0; f < Math.round(sec * FPS); f++) push(o); };
  // slide the arcs in `moves` ({edge: new left end}) together
  const slide = (moves, sec, o = {}, heat = 1) => { const from = P.slice();
    for (const i in moves) graph.cut(+i, [nodeOf(from[i]), nodeOf(from[i] + KS[i])], [nodeOf(moves[i]), nodeOf(moves[i] + KS[i])]);
    run(sec, w => { const Q = from.slice(); for (const i in moves) { Q[i] = from[i] + (moves[i] - from[i]) * w; graph.setW(+i, w); } push({ arcs: px(Q), ...o }); });
    for (const i in moves) { graph.join(+i, heat); P[i] = moves[i]; } };
  const ctx = { P, slot, lab, st, graph, push, hold, slide, px };
  script(ctx); graph.rest(); F = []; script(ctx);             // a warm-up pass; the left graph comes fully to rest; then the recorded pass
  if (F.length !== seconds * FPS) throw new Error(caption + " runs " + F.length / FPS + " s, wanted " + seconds);
  // After the last move the left graph eases back onto the exact pose it started in, and is still before the loop restarts.
  const bare = fr => JSON.stringify({ ...fr, std: 0 }); let lastMove = 0;
  for (let j = 1; j < F.length; j++) if (bare(F[j]) !== bare(F[j - 1])) lastMove = j;
  const first = F[0].std, span = (F.length - lastMove) * 0.75, mix = (a, b, w) => a.map((q, i) => q.map((x, c) => x + (b[i][c] - x) * w));
  for (let j = lastMove; j < F.length; j++) { const w = ez((j - lastMove) / span); F[j].std = { pos: mix(F[j].std.pos, first.pos, w), ends: mix(F[j].std.ends, first.ends, w) }; }
  return F;
}

function slideRule() {
  const P0 = TREE.map(e => Math.min(LAB[e.c], LAB[e.p]));
  const options = Q => { const out = []; Q.forEach((a, i) => { for (const b of [a - 1, a + 1]) if (b >= 0 && b + KS[i] < N) { const R = Q.slice(); R[i] = b; out.push([i, R]); } }); return out; };
  const bad = options(P0).map(x => [...x, loopEdges(x[1]).filter(Boolean).length]).filter(x => x[2]).sort((a, b) => a[2] - b[2])[0];   // the smallest loop
  const good = options(P0).filter(x => !loopEdges(x[1]).some(Boolean) && x[0] !== bad[0])[0];
  console.log("slide rule: loop by arc", KS[bad[0]], "to", bad[1][bad[0]], "; tree by arc", KS[good[0]], "to", good[1][good[0]]);
  return rule(T.slide, P0, 12, ({ P, hold, slide }) => {
    hold(1.0);
    for (const [i, Q] of [bad, good]) { const home = P[i];
      hold(0.3, { hl: i }); slide({ [i]: Q[i] }, 1.2, { hl: i });
      const red = loopEdges(P); hold(0.3, { red, hl: i }); hold(1.1, { red });
      hold(0.2, { red, hl: i }); slide({ [i]: home }, 1.2, { hl: i, red: red.map((r, j) => r && j !== i) });
      hold(i === bad[0] ? 0.9 : 1.5); }
  }, { sub: T.slideSub, noTop: true });
}
function slideAlpha() {
  const P0 = TREE.map(e => Math.min(LAB[e.c], LAB[e.p])), g = ALPHA.g, at = k => KS.indexOf(k + 1);   // at(i): the drawing's index of the arc of length i + 1
  const where = "the gap between nodes " + g + " and " + (g + 1);
  const cap = { start: "An \u03b1-labelling: every arc is above|" + where, keep: "After this slide every arc is still above the gap:|still an \u03b1-labelling",
    lose: "After this slide one arc is not above the gap:|a graceful labelling, but no longer an \u03b1-labelling" };
  const lostNow = P => { const byLen = []; P.forEach((a, i) => { byLen[KS[i] - 1] = a; }); const lost = ALPHA.lostArc(byLen); return P.map((a, i) => lost[KS[i] - 1]); };
  console.log("alpha case: left ends by length", ALPHA.P.join(""), "gap", g, "| keeps: arc", ALPHA.A[0] + 1, "to", ALPHA.A[1][ALPHA.A[0]], "| loses: arc", ALPHA.B[0] + 1, "to", ALPHA.B[1][ALPHA.B[0]]);
  return rule("", P0, 18, ({ P, hold, slide }) => {
    const G = { gap: g, title: cap.start }; hold(2.3, G);
    let i = at(ALPHA.A[0]), home = P[i];
    hold(0.3, { ...G, hl: i }); slide({ [i]: ALPHA.A[1][ALPHA.A[0]] }, 1.2, { ...G, hl: i }); hold(3.2, { gap: g, title: cap.keep });
    hold(0.2, { gap: g, title: cap.keep, hl: i }); slide({ [i]: home }, 1.2, { ...G, hl: i }); hold(0.9, G);
    i = at(ALPHA.B[0]); home = P[i];
    hold(0.3, { ...G, hl: i }); slide({ [i]: ALPHA.B[1][ALPHA.B[0]] }, 1.2, { ...G, hl: i }); hold(4.0, { gap: g, title: cap.lose, red: lostNow(P) });
    hold(0.2, { gap: g, title: cap.lose, red: lostNow(P), hl: i }); slide({ [i]: home }, 1.2, { ...G, hl: i }); hold(1.8, G);
  }, { sub: " ", noTop: true });
}
function rightSlides() {
  const byLen = k => KS.indexOf(k), [tHl, tGo, tRest] = V.stepT, [h0, h1, h2] = V.stepHold;
  return rule(T.right, TREE.map(() => 0), 18, ({ P, hold, slide }) => {
    const go = (k, d) => { const i = byLen(k); hold(tHl, { hl: i }); slide({ [i]: P[i] + d }, tGo, { hl: i }, 0.7);
      if (loopEdges(P).some(Boolean)) throw new Error("a slide gave a loop"); hold(tRest, { hl: i }); };
    hold(h0); for (const k of V.steps) go(k, 1);
    hold(h1); for (const k of V.steps.slice().reverse()) go(k, -1);     // back the way it came, one step at a time
    hold(h2);
  }, { sub: T.rightSub, noTop: true });
}
function addLeaf() {
  const path0 = TREE.map(() => 0); V.steps.forEach(k => { path0[KS.indexOf(k)]++; });      // the path that the right slides end on
  return rule(T.leaf, path0, 12, ({ P, slot, lab, st, graph, push, hold, px }) => {
    hold(0.9);
    slot.push(N); lab.push(N); P.push(0); graph.addLeaf(slot.indexOf(0), N - 1);                       // a leaf at the smallest node
    run(1.4, w => { const arcs = px(P); arcs[N - 1] = [XC, XC + N * w * U]; push({ arcs, hl: N - 1, fresh: { [N]: cl(w * 3) } }); });
    hold(1.5);
    run(0.35, (_, x) => { st.nop = 1 - x; push(); });                                                  // every number goes up by one
    for (let v = 0; v < lab.length; v++) lab[v]++; slot.push(-1); lab.push(0); P.push(-1); graph.addLeaf(N, N);   // a leaf at the largest node
    run(1.4, (w, x) => { st.nop = cl(x * 3); const arcs = px(P); arcs[N] = [XC + (N - (N + 1) * w) * U, XC + N * U]; push({ arcs, hl: N, fresh: { [N + 1]: cl(w * 3) } }); });
    hold(2.4);
    // the leaves go one at a time, the newest first: each is lit, then it is gone
    hold(0.5, { hl: N, ring: N + 1 }); run(0.25, (_, x) => push({ hl: N, ring: N + 1, fresh: { [N + 1]: 1 - x }, gone: { [N]: 1 - x } }));
    graph.dropLeaf(); slot.pop(); lab.pop(); P.pop();
    run(0.15, (_, x) => { st.nop = 1 - x; push(); }); for (let v = 0; v < lab.length; v++) lab[v]--; run(0.2, (_, x) => { st.nop = x; push(); });
    hold(0.35);
    hold(0.5, { hl: N - 1, ring: N }); run(0.25, (_, x) => push({ hl: N - 1, ring: N, fresh: { [N]: 1 - x }, gone: { [N - 1]: 1 - x } }));
    graph.dropLeaf(); slot.pop(); lab.pop(); P.pop();
    hold(1.85);
  }, { sub: T.leafSub, noTop: true });
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"></svg><script>
const YEL="#ffe98a", RED="#d0021b";
function draw(c,fr){
 const n=fr.pos.length, m=fr.arcs?fr.arcs.length:c.E.length, R=15, FS=18, LY=c.LY, CY=450; let h="";
 const gop=i=>fr.gone&&i in fr.gone?fr.gone[i]:1, col=i=>fr.red&&fr.red[i]?RED:"#111", vop=v=>fr.fresh&&v in fr.fresh?fr.fresh[v]:1;
 const elab=(x,y,i)=>'<g opacity="'+gop(i)+'"><circle cx="'+x+'" cy="'+y+'" r="10.5" fill="'+(fr.hl===i?YEL:"#fff")+'"/><text x="'+x+'" y="'+(y+6)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic" style="fill:'+col(i)+'">'+c.ks[i]+'</text></g>';
 const node=(q,v)=>'<g opacity="'+vop(v)+'"><circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+6)+'" text-anchor="middle" font-size="'+FS+'" opacity="'+fr.nop+'">'+(fr.lab[v]+c.off)+'</text></g>';
 // right: the tree that becomes the linear diagram
 if(fr.line>0) h+='<line x1="'+(c.bx-275)+'" x2="'+(c.bx+275)+'" y1="'+LY+'" y2="'+LY+'" stroke="#ccc" stroke-width="1.5" opacity="'+fr.line+'"/>';
 if(fr.gap!=null){const x=c.xc+(fr.gap+0.5)*c.u; h+='<line x1="'+x+'" x2="'+x+'" y1="'+(LY+26)+'" y2="'+(LY-215)+'" stroke="#111" stroke-width="1.6" stroke-dasharray="6 6"/>';}
 if(fr.ring>=0){const q=fr.pos[fr.ring]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+7)+'" fill="'+YEL+'" opacity="'+vop(fr.ring)+'"/>';}
 const mid=[];
 for(let i=0;i<m;i++){const e=c.E[i],P=fr.arcs?[fr.arcs[i][0],LY]:fr.pos[e.p],Q=fr.arcs?[fr.arcs[i][1],LY]:fr.pos[e.c],dx=P[0]-Q[0],dy=P[1]-Q[1],hh=fr.bend*(fr.slope?dx*dx/(dx*dx+dy*dy||1):1)*4/3*Math.abs(dx)/2;
   const d='M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1];
   if(fr.arcs&&fr.hl===i) h+='<path d="'+d+'" fill="none" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round" opacity="'+gop(i)+'"/>';
   h+='<path d="'+d+'" fill="none" stroke="'+col(i)+'" stroke-width="2.5" opacity="'+gop(i)+'"/>';
   mid[i]=[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh];}
 for(let i=0;i<m;i++) h+=elab(mid[i][0],mid[i][1],i);
 for(let v=0;v<n;v++) h+=node(fr.pos[v],v);
 // left: the standard graph
 if(fr.std){const S=fr.std;
  S.ends.forEach((q,i)=>{ if(fr.arcs&&fr.hl===i) h+='<line x1="'+q[0]+'" y1="'+q[1]+'" x2="'+q[2]+'" y2="'+q[3]+'" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round" opacity="'+gop(i)+'"/>';
    h+='<line x1="'+q[0]+'" y1="'+q[1]+'" x2="'+q[2]+'" y2="'+q[3]+'" stroke="'+col(i)+'" stroke-width="2.5" opacity="'+gop(i)+'"/>';});
  S.ends.forEach((q,i)=>{h+=elab((q[0]+q[2])/2,(q[1]+q[3])/2,i);});
  for(let v=0;v<S.pos.length;v++) h+=node(S.pos[v],v);
 }
 if(fr.tw<1&&fr.prev) h+='<text x="'+fr.px+'" y="'+CY+'" text-anchor="middle" font-size="18" opacity="'+Math.max(0,1-2*fr.tw)+'">'+fr.prev+'</text>';
 if(fr.title) fr.title.split("|").forEach((ln,j,a)=>{h+='<text x="'+fr.tx+'" y="'+(CY+(j-(a.length-1)/2)*23)+'" text-anchor="middle" font-size="18" opacity="'+Math.max(0,2*fr.tw-1)+'">'+ln+'</text>';});
 if(fr.top) h+='<text x="600" y="'+(fr.topY||44)+'" text-anchor="middle" font-size="25">'+fr.top+'</text>';
 if(fr.eq>0) h+='<text x="600" y="'+(LY-135)+'" text-anchor="middle" font-size="46" opacity="'+fr.eq+'">=</text>';
 if(fr.capA>0) h+='<text x="'+c.ax+'" y="'+CY+'" text-anchor="middle" font-size="18" opacity="'+fr.capA+'">Standard graph form</text>';
 document.getElementById("s").innerHTML=h;
}
</script>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontfold-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(PAGE);
  await pg.evaluate(c => { window.C = c; }, { E: TREE, ks: KS, LY, ax: A.cx, bx: B.cx, off: V.off, xc: XC, u: U });
  const jobs = ALPHA ? { slide_alpha: slideAlpha } : { [V.pre + "_1_linear"]: formation, [V.pre + "_2_slide"]: slideRule, [V.pre + "_3_right"]: rightSlides, [V.pre + "_4_leaf"]: addLeaf };
  for (const [name, make] of Object.entries(jobs)) {
    const F = make(), dir = path.join(tmp, name); fs.mkdirSync(dir);
    let list = "", shots = 0, prev = null, count = 0, file = null;                 // frames that repeat are stored once
    const flush = () => { if (file) list += "file '" + file + "'\nduration " + (count / FPS).toFixed(2) + "\n"; };
    for (let i = 0; i < F.length; i++) { const key = JSON.stringify(F[i]);
      if (key === prev) { count++; continue; }
      flush(); file = path.join(dir, String(i).padStart(4, "0") + ".png"); count = 1; prev = key; shots++;
      await pg.evaluate(fr => draw(window.C, fr), F[i]); await pg.screenshot({ path: file }); }
    const lastDelay = Math.round(count / FPS * 100); flush();
    fs.writeFileSync(path.join(dir, "list.txt"), list);
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(dir, "list.txt"), "-fps_mode", "vfr",
      "-vf", (name.endsWith("_1_linear") ? "" : "crop=" + W + ":" + (H - 100) + ":0:100,") + "scale=1000:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=32[p];[b][p]paletteuse=dither=none",
      "-final_delay", String(lastDelay), "-loop", "0", "figures/" + name + ".gif"]);
    { const g = fs.readFileSync("figures/" + name + ".gif"), at = []; let sum = 0;      // make the delays add up to the exact length
      const skip = i => { while (g[i]) i += g[i] + 1; return i + 1; };              // over a chain of sub-blocks
      let i = 13 + (g[10] & 0x80 ? 3 << ((g[10] & 7) + 1) : 0);
      while (g[i] !== 0x3b) {
        if (g[i] === 0x21) { if (g[i + 1] === 0xf9) { at.push(i + 4); sum += g.readUInt16LE(i + 4); } i = skip(i + 2); }
        else { const f = g[i + 9]; i = skip(i + 10 + (f & 0x80 ? 3 << ((f & 7) + 1) : 0) + 1); } }
      const lastAt = at[at.length - 1]; g.writeUInt16LE(g.readUInt16LE(lastAt) + Math.round(F.length / FPS * 100) - sum, lastAt); fs.writeFileSync("figures/" + name + ".gif", g); }
    console.log(name, F.length / FPS + " s,", shots, "distinct frames,", Math.round(fs.statSync("figures/" + name + ".gif").size / 1024) + " KB");
  }
  await b.close(); console.log(tmp);
})();
