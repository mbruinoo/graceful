// The moving pictures of EXPLAINER.md. Brief: notes/briefs/2026-12-29_explainer_gifs.md. One function per picture.
// Every labelling shown is found here by search and checked here from the definition.
//   figures/explain/NN_name.gif   (1000 px wide, loops)   and   figures/explain/NN_name.png (a still: the last frame)
// Run: node src/figs/explainer.js [08_stack 10_newest ...]   (no name: all)   (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const W = 1000, FPS = 20, OUT = "figures/explain";
const INK = "#111", BLUE = "#2b6cb0", GREEN = "#2f855a", ORANGE = "#dd6b20", GREY = "#8a93a0", YEL = "#ffe98a", PALE = "#d5d9df";
const must = (c, m) => { if (!c) throw new Error("check failed: " + m); };

// ---------- drawing ----------
const clamp = x => Math.max(0, Math.min(1, x)), ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const mix = (a, b, u) => a + (b - a) * u, mixP = (p, q, u) => [mix(p[0], q[0], u), mix(p[1], q[1], u)];
const f1 = x => +x.toFixed(1);
const text = (x, y, s, size = 30, o = {}) => `<text x="${f1(x)}" y="${f1(y)}" text-anchor="${o.anchor || "middle"}" font-size="${size}"${o.fill ? ` style="fill:${o.fill}"` : ""}${o.op != null ? ` opacity="${f1(o.op)}"` : ""}>${s}</text>`;
const dot = (p, r, fill = "#fff", stroke = INK, sw = 2.6) => `<circle cx="${f1(p[0])}" cy="${f1(p[1])}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
const rect = (x, y, w, h, fill, o = {}) => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(h)}" rx="${o.rx || 0}" fill="${fill}"${o.stroke ? ` stroke="${o.stroke}"` : ""}${o.op != null ? ` opacity="${f1(o.op)}"` : ""}/>`;
const line = (a, b, col = INK, sw = 2.6, op = 1) => `<line x1="${f1(a[0])}" y1="${f1(a[1])}" x2="${f1(b[0])}" y2="${f1(b[1])}" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" opacity="${f1(op)}"/>`;
// an edge from a to b: straight at bend 0, an arc of height flat * (half the distance) at bend 1
function arc(a, b, bend, flat, col = INK, sw = 3, op = 1) {
  let [p, q] = a[0] <= b[0] ? [a, b] : [b, a];
  const half = (q[0] - p[0]) / 2;
  const hh = bend * Math.max(flat * half, 28 * Math.min(1, half / 20)) * 4 / 3;          // even an edge of length 1 shows above its nodes
  return `<path d="M${f1(p[0])} ${f1(p[1])}C${f1(p[0])} ${f1(p[1] - hh)} ${f1(q[0])} ${f1(q[1] - hh)} ${f1(q[0])} ${f1(q[1])}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" opacity="${f1(op)}"/>`;
}
// captions: [start time, text]; each fades in, and out just before the next. At most 12 words.
function caption(list, t, y = 52) {
  let i = 0; while (i + 1 < list.length && t >= list[i + 1][0]) i++;
  const [t0, s] = list[i], t1 = i + 1 < list.length ? list[i + 1][0] : Infinity;
  must(s.split(/\s+/).length <= 12, "caption of at most 12 words: " + s);
  return text(W / 2, y, s, 36, { op: Math.min(clamp((t - t0) / 0.3 + (i ? 0 : 1)), clamp((t1 - t) / 0.2)) });
}

// ---------- recording ----------
async function record(name, H, dur, draw, fps = FPS) {        // fps: lower it to keep a long picture small
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "explain-")), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(`<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:#fff}svg{display:block}text{font-family:"Liberation Serif","Times New Roman",serif;fill:${INK}}</style><svg id="s" width="${W}" height="${H}"></svg>`);
  const frames = [];                                          // [svg, seconds]; equal neighbours are merged
  for (let i = 0; i < Math.round(dur * fps); i++) { const h = draw(i / fps), last = frames[frames.length - 1];
    if (last && last[0] === h) last[1] += 1 / fps; else frames.push([h, 1 / fps]); }
  let list = "";
  for (let i = 0; i < frames.length; i++) { const f = path.join(tmp, String(i).padStart(4, "0") + ".png");
    await pg.evaluate(x => { document.getElementById("s").innerHTML = x; }, frames[i][0]); await pg.screenshot({ path: f });
    list += "file '" + f + "'\nduration " + frames[i][1].toFixed(2) + "\n"; }
  await b.close(); fs.writeFileSync(path.join(tmp, "list.txt"), list); fs.mkdirSync(OUT, { recursive: true });
  const out = path.join(OUT, name + ".gif");
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(tmp, "list.txt"), "-fps_mode", "vfr",
    "-vf", "split[a][b];[a]palettegen=max_colors=32:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle",
    "-final_delay", String(Math.round(frames[frames.length - 1][1] * 100)), "-loop", "0", out]);
  fs.copyFileSync(path.join(tmp, String(frames.length - 1).padStart(4, "0") + ".png"), path.join(OUT, name + ".png"));
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(out, dur.toFixed(1), "s", Math.round(fs.statSync(out).size / 1024), "KB");
}

// ================= 08: cut, label, stack =================
// The 20-node lobster of figures/lobster_middle_stack.png (src/figs/lobster_middle.py). Pieces from the outside in.
async function stack08() {
  // tree positions: column along the spine, depth below it; spine first in each piece
  const PIECE = {                       // nodes [column, depth], edges, the two ends of its stretch of the spine
    x: { col: BLUE, at: [[0, 0], [0, 1]], E: [[0, 1]], ends: [0, 0] },
    N: { col: ORANGE, at: [[1, 0], [1, 1], [2, 0], [3, 0], [3, 1], [3, 2]], E: [[0, 1], [0, 2], [2, 3], [3, 4], [4, 5]], ends: [0, 3] },
    M: { col: GREY, at: [[4, 0], [4, 1], [4, 2], [5, 0], [5, 1], [6, 0], [6, 1]], E: [[0, 1], [1, 2], [0, 3], [3, 4], [3, 5], [5, 6]], ends: [0, 5] },
    y: { col: GREEN, at: [[7, 0], [8, 0], [8, 1], [9, 0], [9, 1]], E: [[0, 1], [1, 2], [1, 3], [3, 4]], ends: [0, 3] } };
  const SPINE = ["x", "N", "M", "y"], IN = ["M", "x", "y", "N"];
  // every α-labelling of a piece: numbers 0..k-1, lengths 1..k-1, the nodes of one colour below those of the other
  for (const p of Object.values(PIECE)) {
    const k = p.at.length, side = Array(k).fill(-1); side[0] = 0;
    for (let r = 0; r < k; r++) p.E.forEach(([a, b]) => { if (side[a] >= 0 && side[b] < 0) side[b] = 1 - side[a]; if (side[b] >= 0 && side[a] < 0) side[a] = 1 - side[b]; });
    p.labs = [];
    const rec = f => { if (f.length === k) { const d = p.E.map(([a, b]) => Math.abs(f[a] - f[b]));
        if (new Set(d).size !== k - 1) return;
        for (const low of [0, 1]) { const n = side.filter(s => s === low).length; if (f.every((v, i) => (v < n) === (side[i] === low))) p.labs.push({ f: f.slice(), low: n }); }
        return; }
      for (let v = 0; v < k; v++) if (!f.includes(v)) { f.push(v); rec(f); f.pop(); } };
    rec([]);
  }
  const n = 20;
  // stack M, x, y, N from the outside in: each piece's lower numbers go to the bottom that is left, its upper ones to the top
  const place = pick => { let lo = 0, hi = n; const g = {};
    for (const q of IN) { const { f, low } = pick[q], k = f.length; g[q] = f.map(v => v < low ? lo + v : hi - k + v); lo += low; hi -= k - low; }
    return g; };
  const CUT = [["x", "N"], ["N", "M"], ["M", "y"]].map(([a, b]) => [a, PIECE[a].ends[1], b, PIECE[b].ends[0]]);
  let found = null;
  for (const x of PIECE.x.labs) for (const N of PIECE.N.labs) for (const M of PIECE.M.labs) for (const y of PIECE.y.labs) {
    if (found) continue;
    const pick = { x, N, M, y }, g = place(pick), d = [];
    for (const q of SPINE) PIECE[q].E.forEach(([a, b]) => d.push(Math.abs(g[q][a] - g[q][b])));
    CUT.forEach(([a, i, b, j]) => d.push(Math.abs(g[a][i] - g[b][j])));
    // as in the still: the spine's ends on 4 and 13
    if (new Set(d).size === n - 1 && g.x[0] === 4 && g.y[3] === 13) found = { pick, g };
  }
  must(found, "a stacking exists");
  const { pick, g } = found;
  const allN = SPINE.flatMap(q => g[q]).sort((a, b) => a - b);
  must(allN.every((v, i) => v === i), "numbers 0..19 once each");
  const cuts = CUT.map(([a, i, b, j]) => ({ a, i, b, j, len: Math.abs(g[a][i] - g[b][j]) })).sort((u, v) => u.len - v.len);
  const lens = SPINE.flatMap(q => PIECE[q].E.map(([a, b]) => Math.abs(g[q][a] - g[q][b]))).concat(cuts.map(c => c.len)).sort((a, b) => a - b);
  must(lens.length === n - 1 && lens.every((v, i) => v === i + 1), "lengths 1..19 once each");
  console.log("08: cut lengths", cuts.map(c => c.len).join(" "), "; numbers", SPINE.map(q => q + " " + g[q].join(",")).join("; "));

  // ---- places ----
  const H = 740, FLAT = 0.6;
  const treeAt = q => PIECE[q].at.map(([c, d]) => [66 + c * 96.5, 240 + d * 115]);
  const backAt = q => PIECE[q].at.map(([c, d]) => [66 + c * 96.5, 110 + d * 72]);       // the same tree again, at the end
  const smallAt = {}; { let x = 41; for (const q of SPINE) { const f = pick[q].f; smallAt[q] = f.map(v => [x + v * 45, 260]); x += f.length * 45 + 19; } }
  const BX = v => 35 + v * 49, BY = 590;
  const bigAt = q => g[q].map(v => [BX(v), BY]);

  // ---- times ----
  const tCut = 1.8, tMove = 3.6, tGap = 5.3, tFly = 7, dFly = 1.25, tEdges = tFly + 4 * dFly + 0.1, dEdge = 1.25, tDone = tEdges + 3 * dEdge, tBack = tDone + 1, dur = tBack + 1.4 + 2.6;
  const CAP = [[0, "A lobster of 20 nodes."], [tCut, "Cut three edges: four pieces."], [tMove, "Label each piece by itself."],
    [tGap, "In each piece, one gap has every arc above it."], [tFly, "Each piece slides into the gap of the one before."],
    [tEdges, "Each cut edge takes a length still free."], [tDone, "Every length from 1 to 19, exactly once."], [tBack, "The arcs are the tree we started with."]];

  const draw = t => {
    let h = caption(CAP, t), arcs = "", nodes = "";
    const move = ease((t - tMove) / 1.5);
    const landed = k => ease((t - (tFly + k * dFly)) / (dFly - 0.3));
    // the long line and the counter of lengths
    const aLine = ease((t - (tFly - 0.4)) / 0.4);
    if (aLine > 0) h += line([10, BY], [990, BY], PALE, 2, aLine);
    const filled = {};
    IN.forEach((q, k) => { if (landed(k) >= 1) PIECE[q].E.forEach(([a, b]) => filled[Math.abs(g[q][a] - g[q][b])] = PIECE[q].col); });
    cuts.forEach((c, j) => { if (t >= tEdges + j * dEdge + 1.2) filled[c.len] = INK; });
    if (aLine > 0) for (let d = 1; d < n; d++) {
      const x = BX(d - 1) + 4, c = filled[d];
      const free = cuts.findIndex(z => z.len === d), asking = free >= 0 && t >= tEdges + free * dEdge && !c;
      h += rect(x, 640, 45, 46, c ? (c === INK ? YEL : c) : asking ? YEL : "#fff", { rx: 6, stroke: c ? "none" : PALE, op: aLine });
      if (c || asking) h += text(x + 22.5, 673, d, 30, { fill: c && c !== INK ? "#fff" : INK });
    }
    if (aLine > 0) h += text(W / 2, 726, "lengths", 28, { op: aLine, fill: GREY });
    // cut edges in the tree: yellow as they are cut, then they go
    if (t < tMove) { const a = 1 - ease((t - tCut - 1.1) / 0.7), mark = ease((t - tCut - 0.2) / 0.4);
      for (const [p, i, q, j] of CUT) { const P = treeAt(p)[i], Q = treeAt(q)[j];
        h += line(P, Q, YEL, 18, mark * a) + line(P, Q, INK, 3, a); } }
    // the yellow gap of each small line
    if (t >= tGap) IN.forEach((q, k) => { const a = ease((t - tGap) / 0.4) * (1 - clamp(landed(k) * 4)); if (a <= 0) return;
      const x = (smallAt[q][0][0] - pick[q].f[0] * 45) + (pick[q].low - 0.5) * 45;
      h += rect(x - 10, 105, 20, 185, YEL, { op: a }); });
    // the four pieces
    const colour = ease((t - tCut - 0.9) / 0.7);
    IN.forEach((q, k) => {
      const p = PIECE[q], u = landed(k), tree = treeAt(q);
      const pos = tree.map((a, v) => mixP(mixP(a, smallAt[q][v], move), bigAt(q)[v], u));
      const under = a => colour >= 1 ? "" : a;
      p.E.forEach(([a, b]) => { arcs += arc(pos[a], pos[b], move, FLAT, p.col, 3.5, colour); if (colour < 1) arcs += arc(pos[a], pos[b], move, FLAT, INK, 3.5, 1 - colour); });
      pos.forEach((a, v) => {
        nodes += dot(a, 20, "#fff", colour > 0.5 ? p.col : INK, 3);
        const local = clamp((t - (tMove + 1.4)) / 0.4);
        if (local > 0) { const s = u > 0.5 ? g[q][v] : pick[q].f[v], a2 = u > 0 && u < 1 ? Math.abs(1 - 2 * u) : local;
          nodes += text(a[0], a[1] + 9, s + 1, 27, { op: a2 }); }
      });
    });
    // the three cut edges: a straight stick of the free length slides onto its two nodes, then rises into an arc
    cuts.forEach((c, j) => {
      const s = t - (tEdges + j * dEdge); if (s < 0.25) return;
      const P = [BX(g[c.a][c.i]), BY], Q = [BX(g[c.b][c.j]), BY];
      const [L, R] = P[0] < Q[0] ? [P, Q] : [Q, P];
      must(Math.abs((R[0] - L[0]) - c.len * 49) < 1e-6, "the stick has the length");
      const slide = ease((s - 0.25) / 0.55), rise = ease((s - 0.8) / 0.4);
      const x0 = mix(BX(0), L[0], slide), y0 = mix(626, BY, slide), A = [x0, y0], B = [x0 + c.len * 49, y0];
      const hot = 1 - ease((s - 1.2) / 0.4);
      arcs += arc(A, B, rise, FLAT, YEL, 16, hot) + arc(A, B, rise, FLAT, INK, 3.5);
    });
    // the tree comes back: a copy of the nodes rises from the line, and its arcs straighten into edges
    if (t > tBack) {
      const u = ease((t - tBack) / 1.4), pos = {};
      IN.forEach(q => pos[q] = bigAt(q).map((a, v) => mixP(a, backAt(q)[v], u)));
      for (const q of IN) PIECE[q].E.forEach(([a, b]) => arcs += arc(pos[q][a], pos[q][b], 1 - u, FLAT, PIECE[q].col, 4));
      CUT.forEach(([a, i, b, j]) => arcs += arc(pos[a][i], pos[b][j], 1 - u, FLAT, INK, 4));
      for (const q of IN) pos[q].forEach((a, v) => nodes += dot(a, 20, "#fff", PIECE[q].col, 3) + text(a[0], a[1] + 9, g[q][v] + 1, 27));
    }
    return h + arcs + nodes;
  };
  await record("08_stack", H, dur, draw, 14);
}

// ================= 10: the rule that repeats =================
// The rule of src/lobster/LONG_ARMS_6.md section 2 (the "F above" case), drawn in lengths only, as there.
// A branch is a stretch of the line [0, len]; its root is at the top of the block [0, t]; one cut edge has its
// midpoint on the gap at t. Joining: the fork node at t, the short stretch [t, t + w], the rest of P moved up by w,
// the other branch F above; the edge to F's root has its midpoint on the line between P and F.
async function newest10() {
  const SHRINK = 1.1, H = 880, X0 = 40, WIDE = 920, Y = 355, BAR = 30;
  // the three joins, in line units. A branch: len, t (its root), arc = half-width of the cut edge at its gap, inner arcs
  const w = L => 0.14 * L;                      // the short stretch (drawn longer than it may be, to be seen)
  const make = (len, t) => ({ len, t, arcs: [[t, 0.3 * Math.min(t, len - t) + 0.12 * len]], h: 0 });
  const join = (P, F) => {
    const r = w(Math.min(P.len, F.len)), t = P.t, edge = P.len + r, x = edge - t;     // F's root: the mirror image of the fork
    const above = edge + x;
    must(x > 0 && x < F.len, "the root of the other branch is inside it");
    const arcs = P.arcs.map(([m, hw]) => [m === t ? t + r : m < t ? m : m + r, hw]).concat(F.arcs.map(([m, hw]) => [edge + m, hw]), [[edge, x]]);
    for (const [m, hw] of arcs) must(m - hw >= -1e-9 && m + hw <= P.len + r + F.len + 1e-9, "every edge ends on the line");
    must(arcs.some(a => Math.abs(a[0] - (t + r)) < 1e-9), "an edge is halfway across the gap above the new root");
    return { len: P.len + r + F.len, t: t + r, arcs, h: P.h + 1, r, x };
  };
  const B0 = make(420, 200), F0 = make(380, 190);
  const B1 = join(B0, F0), F1 = join(make(400, 195), make(400, 200));
  const B2 = join(B1, F1), F2 = join(join(make(420, 200), make(380, 190)), join(make(400, 195), make(400, 200)));
  const B3 = join(B2, F2);
  const JOINS = [[B0, F0, B1], [B1, F1, B2], [B2, F2, B3]];

  // ---- the line ----
  const bar = (x, len, s, col, op = 1) => rect(x, Y, len * s, BAR, col, { op });
  const root = (x, op = 1) => dot([x, Y], 13, INK, INK) + (op > 0 ? text(x, Y + 72, "root", 30, { op }) + line([x, Y + 18], [x, Y + 44], INK, 2, op) : "");
  const sArc = (x, s, [m, hw], col, op = 1, sw = 4) => arc([x + (m - hw) * s, Y], [x + (m + hw) * s, Y], 1, 0.62, col, sw, op)
    + dot([x + (m - hw) * s, Y], 6, col, col, 1) .replace("/>", ` opacity="${f1(op)}"/>`) + dot([x + (m + hw) * s, Y], 6, col, col, 1).replace("/>", ` opacity="${f1(op)}"/>`);
  const fork = (x, y, op = 1) => `<path d="M${f1(x)} ${f1(y - 14)}l14 14l-14 14l-14 -14z" fill="${INK}" opacity="${f1(op)}"/>`;
  const thin = h => Math.max(1.8, 4 - h);

  // one join, at time u (seconds) within it; speed up later rounds by k
  const scene = (j, u) => {
    const [P, F, C] = JOINS[j], r = C.r, s = WIDE / C.len, x = C.x;
    const open = ease((u - 1.2) / 1.0), slide = ease((u - 2.7) / 1.0), over = ease((u - 4.2) / 1.0), join_ = ease((u - 5.3) / 0.7), top = ease((u - 6.4) / 0.5);
    const Fx = X0 + (P.len + r) * s;                                 // where F lands
    let h = "", a = "";
    // P: the block with the root, then the rest (which moves up by r)
    h += bar(X0, P.t, s, BLUE) + rect(X0 + (P.t + r * open) * s, Y, (P.len - P.t) * s, BAR, "#90b4de");
    // the gap above the root: yellow
    const gx = X0 + P.t * s;
    if (open > 0 && slide < 1) h += rect(gx, Y - 4, r * s * open, BAR + 8, YEL);
    // P's edges: those at or above the gap move with it, as solid sticks
    for (const [m, hw] of P.arcs) { const nm = m === P.t ? m + r * open : m < P.t ? m : m + r * open; a += sArc(X0, s, [nm, hw], BLUE, 1, thin(P.h)); }
    // the short stretch and the fork slide in from above
    const rise = 1 - slide, ry = -150 * rise, ap = ease((u - 2.5) / 0.3);
    if (ap > 0) h += rect(gx, Y + ry, r * s, BAR, ORANGE, { op: ap }) + fork(gx, Y + ry + BAR / 2, ap);
    // the other branch above
    const wx = mix(Math.min(Fx + 40, X0 + WIDE - F.len * s), Fx, over), wy = -170 * (1 - over), appear = ease((u - 0.1) / 0.4);
    h += `<g opacity="${f1(appear)}">${rect(wx, Y + wy, F.len * s, BAR, GREEN)}</g>`;
    a += `<g opacity="${f1(appear)}" transform="translate(0,${f1(wy)})">${F.arcs.map(z => sArc(wx, s, z, GREEN, 1, thin(F.h))).join("")}</g>`;
    // the new edge: from the fork to the other branch's root, halfway across the line between the two
    const edge = P.len + r;
    if (u >= 5.3) { a += line([X0 + edge * s, Y - 14], [X0 + edge * s, Y + BAR + 8], INK, 2, join_);
      a += `<g opacity="${f1(join_)}">${sArc(X0, s, [edge, x], INK, 1, thin(C.h))}</g>`; }
    // roots
    const rootX = X0 + mix(P.t, P.t + r, top) * s;
    if (top <= 0) a += root(X0 + P.t * s, 1 - ease((u - 2.4) / 0.3));
    else a += root(rootX, top);
    // F's own root: at the spot the new edge needs
    a += dot([wx + mix(F.t, x, over) * s, Y + wy], 9, "#fff", INK, 3).replace("/>", ` opacity="${f1(appear)}"/>`);
    if (u > 6.6) h += rect(X0 + (P.t + r) * s, Y - 4, 30, BAR + 8, YEL, { op: ease((u - 6.6) / 0.4) });      // room above the new root
    return h + a;
  };

  // the finished branch shrinks to the size it has as the first branch of the next join
  const shrink = (j, u) => {
    const C = JOINS[j][2], nextC = JOINS[j + 1][2];
    const s0 = WIDE / C.len, s1 = WIDE / nextC.len, k = ease(u / SHRINK), s = mix(s0, s1, k);
    const [P, F] = JOINS[j];
    let h = "", a = "";
    const turn = ease((u - 0.3) / 0.8);
    // fade the three colours into the two tones of a single branch
    h += bar(X0, P.t, s, BLUE) + rect(X0 + P.t * s, Y, C.r * s, BAR, ORANGE) + rect(X0 + C.t * s, Y, (P.len - P.t) * s, BAR, "#90b4de")
       + rect(X0 + (P.len + C.r) * s, Y, F.len * s, BAR, GREEN);
    if (turn > 0) h += `<g opacity="${f1(turn)}">${bar(X0, C.t, s, BLUE)}${rect(X0 + C.t * s, Y, (C.len - C.t) * s, BAR, "#90b4de")}</g>`;
    const t0 = P.arcs.map(([m, hw]) => [m === P.t ? m + C.r : m < P.t ? m : m + C.r, hw, BLUE]);
    const f0 = F.arcs.map(([m, hw]) => [P.len + C.r + m, hw, GREEN]);
    for (const [m, hw, col] of t0.concat(f0, [[P.len + C.r, C.x, INK]])) { a += sArc(X0, s, [m, hw], col, 1 - turn, thin(C.h)); a += sArc(X0, s, [m, hw], BLUE, turn, thin(C.h)); }
    a += root(X0 + C.t * s, 1);
    h += rect(X0 + C.t * s, Y - 4, 30, BAR + 8, YEL, { op: 1 - ease(u / 0.5) });
    return h + a;
  };

  // ---- the tree, small, under the line: the root on top ----
  const COL = { P: BLUE, F: GREEN, R: ORANGE };
  const treeOf = (h, cx, y, wid, col) => {          // a fork tree of height h hanging from (cx, y)
    const step = 60, sw = 11, down = 65, drop = 30;
    if (!h) return line([cx, y], [cx, y + step], col, sw);
    const fy = y + down;
    let s = line([cx, y], [cx, fy], col, sw);
    for (const d of [-1, 1]) { const x = cx + d * wid / 4; s += line([cx, fy], [x, fy + drop], col, sw) + treeOf(h - 1, x, fy + drop, wid / 2, col); }
    return s + dot([cx, fy], 11, INK, INK, 1);
  };
  const WID = [250, 500, 900], APART = [340, 480, 520], TOP = 500, DY = 65 + 30;
  const tree = (j, u) => {                          // join j: two trees of height j get a short stretch and a fork
    const wid = WID[j], gap = mix(APART[j], wid / 2, ease((u - 2.7) / 1.0)), fy = TOP + 65;
    const L = treeOf(j, W / 2 - gap / 2, TOP + DY, wid / 2, BLUE), R = treeOf(j, W / 2 + gap / 2, TOP + DY, wid / 2, GREEN);
    const a = ease((u - 2.7) / 1.0), b = ease((u - 5.3) / 0.7), in2 = ease((u - 0.1) / 0.4);
    let h = L + `<g opacity="${f1(in2)}">${R}</g>`;
    if (a > 0) h += line([W / 2, TOP], [W / 2, fy], ORANGE, 11, a) + line([W / 2, fy], [W / 2 - gap / 2, TOP + DY], INK, 7, a) + `<g opacity="${f1(a)}">${dot([W / 2, fy], 11, INK, INK, 1)}</g>`;
    if (b > 0) h += line([W / 2, fy], [W / 2 + gap / 2, TOP + DY], INK, 7, b);
    h += dot([W / 2 - gap / 2, TOP + DY], 15, INK, INK) + `<g opacity="${f1(in2)}">${dot([W / 2 + gap / 2, TOP + DY], 15, "#fff", INK, 5)}</g>`;
    if (a >= 1) h += dot([W / 2, TOP], 15, INK, INK);
    return h;
  };
  // while the line shrinks, the tree just built moves to the left, ready to be the first branch of the next join
  const treeShrink = (j, u) => {
    const k = ease(u / SHRINK), wid = WID[j], next = APART[j + 1];
    const x0 = mix(W / 2, W / 2 - next / 2, k), top = mix(TOP, TOP + DY, k), fy = top + 65, one = k >= 0.5;
    let h = line([x0, top], [x0, fy], one ? BLUE : ORANGE, 11);
    for (const [d, col] of [[-1, BLUE], [1, GREEN]]) { const x = x0 + d * wid / 4;
      h += line([x0, fy], [x, top + DY], one ? BLUE : INK, one ? 11 : 7) + treeOf(j, x, top + DY, wid / 2, one ? BLUE : col); }
    return h + dot([x0, fy], 11, INK, INK, 1) + dot([x0, top], 15, INK, INK);
  };

  // ---- the opening: a labelled piece (the orange piece of picture 8, on its own line) turns into a bar ----
  const PF = [3, 2, 1, 4, 0, 5], PE = [[0, 1], [0, 2], [2, 3], [3, 4], [4, 5]];
  must(PE.map(([a, b]) => Math.abs(PF[a] - PF[b])).sort().join() === "1,2,3,4,5" && [...PF].sort().join() === "0,1,2,3,4,5", "the piece is labelled");
  const INTRO = 4.6;
  const intro = t => {
    const s = WIDE / JOINS[0][2].len, len = B0.len * s, turn = ease((t - 1.6) / 0.9), r = ease((t - 2.6) / 0.4);
    const X = v => X0 + (v + 0.5) * len / 6;
    let h = "";
    if (turn > 0) h += `<g opacity="${f1(turn)}">${bar(X0, B0.t, s, BLUE)}${rect(X0 + B0.t * s, Y, (B0.len - B0.t) * s, BAR, "#90b4de")}${sArc(X0, s, B0.arcs[0], BLUE, 1, thin(0))}</g>`;
    if (turn < 1) { let g = PE.map(([a, b]) => arc([X(PF[a]), Y], [X(PF[b]), Y], 1, 0.9, BLUE, 4)).join("");
      for (let v = 0; v < 6; v++) g += dot([X(v), Y], 22, "#fff", BLUE, 3) + text(X(v), Y + 9, v + 1, 28);
      h += `<g opacity="${f1(1 - turn)}">${g}</g>`; }
    const at = W / 2 - APART[0] / 2;
    h += treeOf(0, at, TOP + DY, 0, BLUE);
    if (r > 0) h += `<g opacity="${f1(r)}">${root(X0 + B0.t * s, 1)}${dot([at, TOP + DY], 15, INK, INK)}</g>`;
    return h;
  };

  // ---- times: the first join slowly, the next two faster ----
  const K = [1, 1.65, 2.3], U = 7.4;                  // K: how much faster; U: the length of one join at speed 1
  const SH = SHRINK;
  const seg = [];
  let at = INTRO;
  for (let j = 0; j < 3; j++) { const len = U / K[j]; seg.push(["join", j, at, len, K[j]]); at += len; if (j < 2) { seg.push(["shrink", j, at, SH, 1]); at += SH; } }
  const dur = at + 2.6;
  const s2 = seg[4][2];
  const t0 = INTRO;                                       // the first join starts here
  const CAP = [[0, "A long branch, drawn as one bar."], [2.6, "Root: where the branch will be attached."],
    [t0, "The first branch has room beside its root."], [t0 + 1.2, "The gap opens."], [t0 + 2.5, "A short stretch and a fork slide in."],
    [t0 + 4.2, "The other branch goes on the end."], [t0 + 5.3, "One new edge joins it to the fork."], [t0 + 6.4, "The new root has room beside it too."],
    [seg[1][2], "So the bigger branch can do the same."], [s2, "And again."], [seg[4][2] + seg[4][3] - 0.3, "One rule, as many forks as you like."]];
  const draw = t => {
    let i = 0; while (i + 1 < seg.length && t >= seg[i + 1][2]) i++;
    const [kind, j, t0, len, k] = seg[i];
    let h = caption(CAP, t);
    if (t < INTRO) return h + intro(t);
    if (kind === "join") { const u = Math.min((t - t0) * k, U); h += scene(j, u) + tree(j, u); }
    else h += shrink(j, t - t0) + treeShrink(j, t - t0);
    return h;
  };
  await record("10_newest", H, dur, draw);
}

// ---------- small trees ----------
const RED = "#c53030", PURPLE = "#805ad5";
const nbrs = (n, E) => { const a = [...Array(n)].map(() => []); E.forEach(([u, v]) => { a[u].push(v); a[v].push(u); }); return a; };
function centres(n, E) { const a = nbrs(n, E), deg = a.map(x => x.length); let left = n, layer = [...Array(n).keys()].filter(v => deg[v] <= 1);
  while (left > 2) { left -= layer.length; const next = []; for (const v of layer) for (const u of a[v]) if (--deg[u] === 1) next.push(u); layer = next; } return layer; }
function code(a, v, p) { return "(" + a[v].filter(u => u !== p).map(u => code(a, u, v)).sort().join("") + ")"; }
const treeName = (n, E) => { const a = nbrs(n, E); return centres(n, E).map(c => code(a, c, -1)).sort()[0]; };
function allTrees(n) {                          // every tree on n nodes: hang one more leaf on every tree with n - 1, keep one of each
  let trees = [[]];
  for (let m = 2; m <= n; m++) { const seen = new Map();
    for (const E of trees) for (let v = 0; v < m - 1; v++) { const F = E.concat([[v, m - 1]]), key = treeName(m, F); if (!seen.has(key)) seen.set(key, F); }
    trees = [...seen.values()]; }
  return trees;
}
// drawing coordinates [x in leaf widths, depth], hung from a centre; returns also the width
function tidy(n, E, root = centres(n, E)[0]) {
  const a = nbrs(n, E), pos = []; let next = 0, depth = 0;
  const walk = (v, p, d) => { depth = Math.max(depth, d); const ch = a[v].filter(u => u !== p);
    if (!ch.length) { pos[v] = [next++, d]; return; }
    ch.forEach(u => walk(u, v, d + 1)); pos[v] = [(pos[ch[0]][0] + pos[ch[ch.length - 1]][0]) / 2, d]; };
  walk(root, -1, 0);
  return { pos, w: next - 1, h: depth };
}
function gracefuls(n, E) {                      // every graceful numbering of a small tree, numbers 1..n
  const a = nbrs(n, E), order = [0], par = [-1], out = [];
  for (let i = 0; i < order.length; i++) for (const v of a[order[i]]) if (v !== par[order[i]]) { par[v] = order[i]; order.push(v); }
  const f = Array(n).fill(0), used = [], diff = [];
  const rec = i => { if (i === n) { out.push(f.slice()); return; } const v = order[i];
    for (let x = 1; x <= n; x++) { if (used[x]) continue; const d = i ? Math.abs(x - f[par[v]]) : 0; if (i && diff[d]) continue;
      f[v] = x; used[x] = true; diff[d] = true; rec(i + 1); used[x] = false; diff[d] = false; } };
  rec(0); return out;
}
const isGraceful = (n, E, f) => new Set(f).size === n && f.every(x => x >= 1 && x <= n) && new Set(E.map(([u, v]) => Math.abs(f[u] - f[v]))).size === n - 1;
// a numbered node, and a number sitting on an edge
const node = (p, label, col = INK, r = 22, size = 28) => dot(p, r, "#fff", col, 3) + (label == null ? "" : text(p[0], p[1] + size * 0.34, label, size));
const tag = (x, y, s, fill = INK, size = 28, back = "#fff") => `<circle cx="${f1(x)}" cy="${f1(y)}" r="17" fill="${back}"/>` + text(x, y + size * 0.34, s, size, { fill });
const fadeIn = (t, t0, d = 0.4) => ease((t - t0) / d);
const group = (h, op) => op >= 1 ? h : op <= 0 ? "" : `<g opacity="${f1(op)}">${h}</g>`;

// ================= 03: why it gets hard =================
async function hard03() {
  const H = 700, counts = { 5: 3, 6: 6, 7: 11, 8: 23 }, forests = {};
  for (const n of [5, 6, 7, 8]) { forests[n] = allTrees(n); must(forests[n].length === counts[n], "number of trees on " + n); }
  const grid = (n, cols) => {
    const rows = Math.ceil(forests[n].length / cols), cw = 960 / cols, ch = Math.min(220, 540 / rows), y0 = 110 + (560 - rows * ch) / 2;
    return forests[n].map((E, i) => { const T = tidy(n, E), ux = Math.min(cw * 0.75 / Math.max(T.w, 1), 60), uy = Math.min(ch * 0.66 / Math.max(T.h, 1), 58);
      const inRow = Math.min(cols, forests[n].length - Math.floor(i / cols) * cols);
      const cx = 500 + (i % cols - (inRow - 1) / 2) * cw, cy = y0 + Math.floor(i / cols) * ch + ch / 2;
      const P = T.pos.map(([x, d]) => [cx + (x - T.w / 2) * ux, cy + (d - T.h / 2) * uy]);
      return E.map(([u, v]) => line(P[u], P[v], INK, 3)).join("") + P.map(p => dot(p, n > 6 ? 7 : 9, INK, INK, 1)).join(""); }).join("");
  };
  // the new leaf: over all numbered trees on 7 nodes and all places for one more leaf, the case where the most old numbers
  // MUST change: every graceful numbering of the bigger tree differs from the old one in at least that many nodes
  let pick = { forced: 0 };
  for (const E of allTrees(7)) {
    const old = gracefuls(7, E);
    for (let v = 0; v < 7; v++) {
      const E2 = E.concat([[v, 7]]), big = gracefuls(8, E2);
      if (!big.length) continue;
      for (const f of old) { let forced = 99, g;
        for (const x of big) { const c = f.filter((y, u) => x[u] !== y).length; if (c < forced) { forced = c; g = x; } }
        if (forced > pick.forced) pick = { E, E2, v, f, g, forced }; }
    }
  }
  const { E, E2, v, f, g, forced } = pick;
  must(isGraceful(7, E, f) && isGraceful(8, E2, g) && f.filter((x, u) => g[u] !== x).length === forced, "old and new numbering");
  const kept = f.concat([8]), newLen = Math.abs(8 - f[v]), twin = E.findIndex(([a, b]) => Math.abs(f[a] - f[b]) === newLen);
  must(new Set(f).size === 7 && twin >= 0, "with the old numbers kept the only number left, 8, repeats a difference");
  console.log("03: tree", JSON.stringify(E), "numbers", f.join(" "), "; leaf at node", v, "; new numbers", g.join(" "), "; at least", forced, "of 7 must change");
  const T = tidy(8, E2), ux = Math.min(640 / T.w, 190), uy = Math.min(360 / T.h, 130);
  const P = T.pos.map(([x, d]) => [500 + (x - T.w / 2) * ux, 390 + (d - T.h / 2) * uy]);

  const tSix = 2, tSeven = 3.6, tEight = 5.4, tCount = 8, tTree = 11.4, tLeaf = 13.4, tTry = 14.8, tNew = 17.4, tEnd = 19.4, dur = tEnd + 3;
  const CAP = [[0, "All the trees on 5 nodes: 3."], [tSix, "On 6 nodes: 6."], [tSeven, "On 7 nodes: 11."], [tEight, "On 8 nodes: 23."],
    [tCount, "Then the number of trees runs away."], [tTree, "A solved tree: every difference once."], [tLeaf, "Add one leaf. Keep the old numbers?"],
    [tTry, "Only 8 is left, and a difference repeats."], [tNew, "Change the numbers, and it works."], [tEnd, "At least " + forced + " of the 7 old numbers had to change."]];
  const draw = t => {
    let h = caption(CAP, t);
    if (t < tCount) { const [n, cols, t0] = t < tSix ? [5, 3, 0] : t < tSeven ? [6, 3, tSix] : t < tEight ? [7, 4, tSeven] : [8, 6, tEight];
      return h + group(grid(n, cols), Math.min(t0 ? fadeIn(t, t0, 0.3) : 1, 1 - fadeIn(t, tCount - 0.3, 0.3))); }
    if (t < tTree) { [["10 nodes", "106", 0], ["20 nodes", "823,065", 0.8], ["35 nodes", "2,262,366,343,746", 1.6]].forEach(([a, b, d], i) => {
        const y = 230 + i * 150; h += group(text(500, y, a, 34, { fill: GREY }) + text(500, y + 68, b, 70), Math.min(fadeIn(t, tCount + d), 1 - fadeIn(t, tTree - 0.3, 0.3))); });
      return h; }
    const show = fadeIn(t, tTree), leaf = fadeIn(t, tLeaf), tried = t >= tTry;
    const after = t >= tNew + 0.6;
    const label = u => u < 7 ? (after ? g[u] : f[u]) : (after ? g[7] : tried ? 8 : "?");
    let edges = "", tags = "", nodes = "";
    E2.forEach(([a, b], i) => {
      const isNew = i === 6, op = isNew ? leaf : 1;
      const bad = tried && !after && (i === twin || isNew), col = bad ? RED : INK;
      edges += line(P[a], P[b], col, bad ? 6 : 3, op);
      if (!isNew || tried) { const x = (P[a][0] + P[b][0]) / 2, y = (P[a][1] + P[b][1]) / 2, x2 = after ? g : kept;
        tags += tag(x, y, Math.abs(x2[a] - x2[b]), col); }
    });
    for (let u = 0; u < 8; u++) { const op = u < 7 ? 1 : leaf;
      if (op <= 0) continue;
      let mark = ""; if (u === 7 && !after) mark = `<circle cx="${f1(P[u][0])}" cy="${f1(P[u][1])}" r="36" fill="${YEL}"/>`;
      if (after && u < 7 && g[u] !== f[u]) mark = `<circle cx="${f1(P[u][0])}" cy="${f1(P[u][1])}" r="36" fill="${YEL}"/>`;          // yellow: changed
      nodes += group(mark + node(P[u], label(u), INK, 25, 32), op); }
    return h + group(edges + tags + nodes, show);
  };
  await record("03_hard", H, dur, draw, 14);
}

// ================= 04: the caterpillar rule =================
// spine node i carries leaves[i] leaves. The walk: each spine node's leaves first, then the next spine node; the two
// sides take numbers from the bottom (1, 2, ...) and from the top (n, n - 1, ...) in the order they are met.
function caterpillar(leaves) {
  const m = leaves.length, at = [], E = [], walk = [0]; let col = 0, n = m;
  for (let i = 0; i < m; i++) at[i] = [0, 0];
  const spineX = [];
  for (let i = 0; i < m; i++) { spineX[i] = col + Math.max(leaves[i] - 1, 0) / 2; at[i] = [spineX[i], 0]; col += Math.max(leaves[i], 1); }
  const side = [0];
  for (let i = 0; i < m; i++) {
    const kids = [];
    for (let k = 0; k < leaves[i]; k++) { const v = n++; at[v] = [spineX[i] + k - (leaves[i] - 1) / 2, 1]; kids.push(v); }
    if (i + 1 < m) kids.push(i + 1);
    for (const v of kids) { E.push([i, v]); walk.push(v); side[v] = 1 - side[i]; }
  }
  let lo = 1, hi = n; const f = [];
  for (const v of walk) f[v] = side[v] === 0 ? lo++ : hi--;
  // edges in the order their second node gets its number
  const rank = []; walk.forEach((v, k) => rank[v] = k);
  const order = E.map((e, i) => [Math.max(rank[e[0]], rank[e[1]]), i]).sort((a, b) => a[0] - b[0]).map(x => E[x[1]]);
  must(isGraceful(n, E, f), "the caterpillar rule gives a graceful numbering");
  order.forEach(([a, b], k) => must(Math.abs(f[a] - f[b]) === n - 1 - k, "each arc is one shorter than the last"));
  return { n, E, at, walk, order, f, w: col - 1 };
}
async function caterpillar04() {
  const H = 700, A = caterpillar([1, 2, 0, 2, 1]), B = caterpillar([2, 1, 3, 0, 2, 3, 1, 2]);
  console.log("04: caterpillars of", A.n, "and", B.n, "nodes");
  const one = (C, t, step, r, size) => {          // t: time since the first number; step: seconds per node
    const ux = Math.min(880 / C.w, 130), P = C.at.map(([x, d]) => [500 + (x - C.w / 2) * ux, 120 + d * 110]);
    const dx = 920 / (C.n - 1), Q = v => [40 + (C.f[v] - 1) * dx, 640], LY = 640, flat = Math.min(1, 640 / 920);
    let edges = "", arcs = "", nodes = "", low = "";
    const rank = []; C.walk.forEach((v, k) => rank[v] = k);
    C.E.forEach(([a, b]) => edges += line(P[a], P[b], INK, 3));
    low += line([15, LY], [985, LY], PALE, 2);
    C.order.forEach(([a, b], k) => { const u = fadeIn(t, (k + 1) * step, step * 0.8); if (u <= 0) return;
      const fresh = u < 1 || t < (k + 2) * step;
      arcs += group((fresh ? arc(Q(a), Q(b), 1, flat, YEL, 14) : "") + arc(Q(a), Q(b), 1, flat, INK, 3), u); });
    for (let v = 0; v < C.n; v++) { const k = rank[v], u = fadeIn(t, k * step, step * 0.5), now = t >= k * step && t < (k + 1) * step;
      nodes += (now ? `<circle cx="${f1(P[v][0])}" cy="${f1(P[v][1])}" r="${r + 12}" fill="${YEL}"/>` : "") + node(P[v], u > 0.5 ? C.f[v] : null, INK, r, size);
      if (u > 0) nodes += group(node(Q(v), C.f[v], INK, r, size), u); }
    return low + edges + arcs + nodes;
  };
  const s1 = 0.75, t1 = 1.6, end1 = t1 + A.n * s1, t2 = end1 + 2, s2 = 0.3, end2 = t2 + 1 + B.n * s2, dur = end2 + 2.8;
  const CAP = [[0, "A caterpillar: a path, with leaves on it."], [t1, "Walk along it: numbers from the bottom and top."], [t1 + 4 * s1, "Each new arc is one shorter than the last."],
    [t2, "The same rule, on a longer one."], [end2, "It works at every size."]];
  const draw = t => {
    let h = caption(CAP, t);
    if (t < t2) return h + group(one(A, t - t1, s1, 23, 28), 1 - fadeIn(t, t2 - 0.3, 0.3));
    return h + group(one(B, t - t2 - 1, s2, B.n > 18 ? 19 : 21, 26), fadeIn(t, t2, 0.4));
  };
  await record("04_caterpillar", H, dur, draw, 14);
}

// ================= 05: lobsters =================
async function lobster05() {
  const H = 700;
  // the path of 5, its two leaves and its two-step branches: what grows
  const spine = [...Array(7)].map((_, i) => [140 + i * 120, 260]);
  const LEAF = [[1, 0], [3, -30], [3, 30], [5, 0]].map(([i, dx]) => ({ i, p: [spine[i][0] + dx, 390] }));
  const TWO = [{ from: LEAF[0], dx: 0 }, { from: LEAF[1], dx: -25 }, { from: LEAF[3], dx: -30 }, { from: LEAF[3], dx: 30 }].map(x => ({ from: x.from.p, p: [x.from.p[0] + x.dx, 520] }));
  // the smallest tree that is not a caterpillar: three legs of 2 nodes. Spine: c0 c1 (middle) c3 c4; the third leg a, b
  const E = [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5], [5, 6]];
  const P = [[140, 180], [320, 180], [500, 180], [680, 180], [860, 180], [500, 290], [500, 400]];
  // the caterpillar rule: walk (branch first), the two sides from the bottom and from the top
  const walk = [0, 1, 2, 5, 6, 3, 4], f = []; { let lo = 1, hi = 7; const side = [0, 1, 0, 1, 0, 1, 0]; for (const v of walk) f[v] = side[v] ? hi-- : lo++; }
  const d = E.map(([a, b]) => Math.abs(f[a] - f[b])), rep = d.find((x, i) => d.indexOf(x) !== i);
  must(rep != null, "the rule repeats a difference here");
  must(allTrees(6).every(F => { const a = nbrs(6, F), inner = a.map((x, v) => v).filter(v => a[v].length > 1); return inner.every(v => a[v].filter(u => a[u].length > 1).length <= 2); }), "every tree on 6 nodes is a caterpillar");
  const g = gracefuls(7, E)[0]; must(isGraceful(7, E, g), "a graceful numbering of the three legs");
  console.log("05: rule gives", f.join(" "), "differences", d.join(" "), "; graceful", g.join(" "));
  const tLeaves = 2, tMore = 4.2, tSmall = 7.2, tRule = 8.8, step = 0.55, tBad = tRule + 7 * step + 0.3, tGood = tBad + 3, tLine = tGood + 2, dur = tLine + 1.4 + 3;
  const CAP = [[0, "Start with a path."], [tLeaves, "Add leaves: a caterpillar."], [tMore, "One step further: a lobster."], [tSmall, "Smallest lobster that is no caterpillar."],
    [tRule, "Try the caterpillar rule."], [tBad, "Two edges with difference " + rep + ". The rule fails."], [tGood, "Yet other numbers work."], [tLine, "Every difference from 1 to 6, once."]];
  const draw = t => {
    let h = caption(CAP, t);
    if (t < tSmall) {
      let e = "", n = "";
      spine.forEach((p, i) => { if (i) e += line(spine[i - 1], p, INK, 3); n += dot(p, 18, INK, INK); });
      const a = fadeIn(t, tLeaves), b = fadeIn(t, tMore);
      for (const l of LEAF) { e += line(spine[l.i], l.p, BLUE, 3, a); n += group(dot(l.p, 18, BLUE, BLUE), a); }
      for (const x of TWO) { e += line(x.from, x.p, GREEN, 3, b); n += group(dot(x.p, 18, GREEN, GREEN), b); }
      return h + group(e + n, 1 - fadeIn(t, tSmall - 0.3, 0.3));
    }
    const move = ease((t - tLine) / 1.4), num = t >= tGood ? g : f, on = fadeIn(t, tSmall);
    const lineAt = v => [110 + (g[v] - 1) * 130, 560];
    const Q = P.map((p, v) => mixP(p, lineAt(v), move));
    let e = "", tags = "", n = "";
    if (move > 0) e += line([60, 560], [940, 560], PALE, 2, move);
    E.forEach(([a, b], i) => {
      const shown = t >= tGood || (t >= tRule + Math.max(walk.indexOf(a), walk.indexOf(b)) * step);
      const bad = t >= tBad && t < tGood && d[i] === rep, col = bad ? RED : INK;
      e += arc(Q[a], Q[b], move, 0.8, col, bad ? 6 : 3);
      if (shown) { const [p, q] = [Q[a], Q[b]], x = (p[0] + q[0]) / 2, y = (p[1] + q[1]) / 2 - 0.8 * move * Math.abs(p[0] - q[0]) / 2;
        tags += tag(x, y, Math.abs(num[a] - num[b]), col); }
    });
    for (let v = 0; v < 7; v++) { const at = tRule + walk.indexOf(v) * step, now = t >= at && t < at + step;
      const flash = t >= tGood && t < tGood + 1 ? Math.sin(Math.PI * (t - tGood)) : 0;
      n += (now || flash > 0 ? `<circle cx="${f1(Q[v][0])}" cy="${f1(Q[v][1])}" r="38" fill="${YEL}" opacity="${f1(now ? 1 : flash)}"/>` : "")
        + node(Q[v], t >= at ? num[v] : null, INK, 26, 32); }
    return h + group(e + tags + n, on);
  };
  await record("05_lobster", H, dur, draw, 14);
}

// ================= 06: colouring maps =================
// a small map: the cells of the points nearest to each of some seeds, inside a box
function mapOf(seeds, x0, y0, x1, y1) {
  const cells = seeds.map((p, i) => { let poly = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
    seeds.forEach((q, j) => { if (i === j) return;
      const val = z => (z[0] - (p[0] + q[0]) / 2) * (q[0] - p[0]) + (z[1] - (p[1] + q[1]) / 2) * (q[1] - p[1]);
      const out = []; poly.forEach((a, k) => { const b = poly[(k + 1) % poly.length], va = val(a), vb = val(b);
        if (va <= 0) out.push(a); if (va * vb < 0) out.push(mixP(a, b, va / (va - vb))); }); poly = out; });
    return poly; });
  const adj = seeds.map(() => new Set());
  for (let i = 0; i < seeds.length; i++) for (let j = 0; j < seeds.length; j++) { if (i === j) continue;
    const p = seeds[i], q = seeds[j], on = cells[i].filter(z => Math.abs(Math.hypot(z[0] - p[0], z[1] - p[1]) - Math.hypot(z[0] - q[0], z[1] - q[1])) < 1e-6);
    if (on.length >= 2 && Math.hypot(on[0][0] - on[1][0], on[0][1] - on[1][1]) > 6) { adj[i].add(j); adj[j].add(i); } }
  return { cells, adj, seeds };
}
function fourColour(M, skip = -1) {
  const c = [];
  const rec = i => { if (i === M.seeds.length) return true; if (i === skip) return rec(i + 1);
    for (let k = 0; k < 4; k++) if (![...M.adj[i]].some(j => c[j] === k)) { c[i] = k; if (rec(i + 1)) return true; c[i] = undefined; } return false; };
  must(rec(0), "the map is coloured with four colours");
  M.adj.forEach((s, i) => s.forEach(j => must(i === skip || j === skip || c[i] !== c[j], "neighbours differ")));
  return c;
}
const HUES = ["#2b6cb0", "#2f855a", "#dd6b20", PURPLE];
const country = (poly, fill, op = 1, stroke = INK, sw = 3) => `<path d="M${poly.map(p => f1(p[0]) + " " + f1(p[1])).join("L")}Z" fill="${fill}" fill-opacity="${f1(op)}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"/>`;
const SEEDS = [[210, 170], [420, 140], [650, 190], [820, 150], [190, 380], [370, 300], [520, 370], [730, 340], [240, 560], [450, 520], [640, 540], [810, 500]];
async function maps06() {
  const H = 700, M = mapOf(SEEDS, 120, 100, 880, 610), C = fourColour(M);
  must(new Set(C).size === 4, "four colours are used");
  const centre = poly => [poly.reduce((a, p) => a + p[0], 0) / poly.length, poly.reduce((a, p) => a + p[1], 0) / poly.length];
  // the easy case: a country with exactly three neighbours; colour the rest without it
  const e = M.adj.findIndex(s => s.size === 3); must(e >= 0, "a country with three neighbours");
  const R = fourColour(M, e), used = new Set([...M.adj[e]].map(j => R[j])), free = [0, 1, 2, 3].find(k => !used.has(k));
  must(free != null, "a colour is left for it");
  console.log("06: country", e, "has neighbours", [...M.adj[e]].join(" "), "; left colour", free);
  // one true patch of the list, the Birkhoff diamond: four countries with five neighbours each, a middle pair (top and
  // bottom) sharing a border, the other two (left and right) each touching both of the pair; six countries around them
  const D = mapOf([[380, 390], [500, 335], [620, 390], [500, 445],                              // left, top, right, bottom
    [355, 550], [240, 390], [355, 230], [645, 230], [760, 390], [645, 550]], 150, 140, 850, 610);      // the ring, r0 ... r5
  const WANT = [[1, 3, 4, 5, 6], [0, 2, 3, 6, 7], [1, 3, 7, 8, 9], [0, 1, 2, 9, 4]];
  WANT.forEach((w, i) => must([...D.adj[i]].sort((a, b) => a - b).join() === w.slice().sort((a, b) => a - b).join(), "the diamond: country " + i + " touches " + [...D.adj[i]].join(" ")));
  for (let r = 0; r < 6; r++) must(D.adj[4 + r].has(4 + (r + 1) % 6), "the six around it form a ring");
  for (let i = 0; i < 4; i++) must(D.cells[i].every(([x, y]) => x > 151 && x < 849 && y > 141 && y < 609), "the four lie inside the ring, not on the edge of the map");
  const diamond = () => { let h = "";
    D.cells.forEach((p, i) => h += country(p.map(q => [30 + (q[0] - 150) * 0.66, 190 + (q[1] - 140) * 0.66]), i < 4 ? YEL : "#fff", 1, INK, 3));
    return h; };
  const tColour = 1.2, tBad = 4.6, tList = 7.4, tCut = 10.6, tEasy = 13.6, tOut = 15.6, tPaint = 17, tBack = 18.8, tEnd = 20.6, dur = tEnd + 3;
  const CAP = [[0, "A map."], [tColour, "Four colours: neighbours always differ."], [tBad, "Plan: suppose a map needs five. Take the smallest."],
    [tList, "Every map contains a patch from a finite list."], [tCut, "Cut a patch out, colour the rest, put it back."],
    [tEasy, "The easy case: a country with three neighbours."], [tOut, "Take it out."], [tPaint, "Colour the rest."], [tBack, "Put it back: one colour is still free."], [tEnd, "So it was not the smallest bad map."]];
  const draw = t => {
    let h = caption(CAP, t), m = "";
    if (t < tBad) { M.cells.forEach((p, i) => m += country(p, t >= tColour + i * 0.17 ? HUES[C[i]] : "#fff", 0.75)); return h + group(m, 1 - fadeIn(t, tBad - 0.3, 0.3)); }
    if (t < tList) { M.cells.forEach(p => m += country(p, "#fff"));
      return h + group(m + `<rect x="360" y="300" width="280" height="90" rx="12" fill="#fff" stroke="${INK}" stroke-width="3"/>` + text(500, 360, "needs five?", 46), Math.min(fadeIn(t, tBad), 1 - fadeIn(t, tList - 0.3, 0.3))); }
    if (t < tEasy) {
      m += diamond();
      for (const x of [545, 700]) m += `<rect x="${x}" y="290" width="130" height="130" rx="12" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="11 9"/>`;
      m += text(900, 368, "…", 60) + text(500, 580, "633 patches", 40, { fill: GREY });
      return h + group(m, Math.min(fadeIn(t, tList), 1 - fadeIn(t, tEasy - 0.3, 0.3)));
    }
    const away = ease((t - tOut) / 1.0) * (1 - ease((t - tBack) / 1.0));
    M.cells.forEach((p, i) => { if (i === e) return; const painted = t >= tPaint + i * 0.1 || t < tOut; m += country(p, painted ? HUES[t < tOut ? C[i] : R[i]] : "#fff", 0.75); });
    const c = centre(M.cells[e]), to = [c[0] + (c[0] < 500 ? -105 : 105), c[1] - 15];
    const moved = M.cells[e].map(p => [p[0] + (to[0] - c[0]) * away, p[1] + (to[1] - c[1]) * away]);
    if (away > 0) m += `<path d="M${M.cells[e].map(p => f1(p[0]) + " " + f1(p[1])).join("L")}Z" fill="#fff" stroke="${GREY}" stroke-width="3" stroke-dasharray="10 9"/>`;
    const mine = t >= tBack + 1 ? HUES[free] : t < tOut ? HUES[C[e]] : "#fff";
    m += country(moved, mine, mine === "#fff" ? 1 : 0.75, t < tOut || t >= tBack + 1 ? YEL : INK, t < tOut || t >= tBack + 1 ? 9 : 3);
    m += text(500, 660, "easy case only", 30, { fill: GREY });
    return h + group(m, fadeIn(t, tEasy));
  };
  await record("06_maps", H, dur, draw, 14);
}

// ================= 07: the same plan =================
async function same07() {
  const H = 700, M = mapOf(SEEDS, 120, 100, 880, 610), C = fourColour(M);
  const little = (x, y) => M.cells.map((p, i) => country(p.map(q => [x + (q[0] - 500) * 0.27, y + (q[1] - 355) * 0.27]), HUES[C[i]], 0.75, INK, 2)).join("");
  const TE = [[0, 1], [1, 2], [2, 3], [3, 4], [1, 5], [2, 6], [6, 7], [3, 8]], TT = tidy(9, TE);
  const tree = (x, y) => { const P = TT.pos.map(([a, d]) => [x + (a - TT.w / 2) * 60, y + (d - TT.h / 2) * 52]); return TE.map(([u, v]) => line(P[u], P[v])).join("") + P.map(p => dot(p, 10, INK, INK)).join(""); };
  const box = (x, y, k, mark) => {              // k: 0 to 1, how much of the tick is drawn
    let h = `<rect x="${x - 34}" y="${y - 34}" width="68" height="68" rx="8" fill="${mark === "open" ? YEL : "#fff"}" stroke="${INK}" stroke-width="3.5"/>`;
    if (mark === "tick" && k > 0) h += `<path d="M${x - 22} ${y + 2}l15 17l31 -40" fill="none" stroke="${GREEN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="90" stroke-dashoffset="${f1(90 * (1 - k))}"/>`;
    return h; };
  const t1 = 2, t2 = 3.4, t3 = 6, t4 = 8, t5 = 9.8, dur = t5 + 3.6;
  const CAP = [[0, "The same plan for maps and for trees."], [t1, "Half one."], [t3, "Half two."],
    [t5, "For trees, the second half is missing."]];
  const draw = t => {
    let h = caption(CAP, t);
    h += text(270, 130, "maps", 40) + text(730, 130, "trees", 40) + little(270, 245) + tree(730, 245) + line([500, 110], [500, 660], PALE, 3);
    const r1 = 450, r2 = 605, row = (y, s) => `<rect x="${500 - s.length * 7.4}" y="${y - 30}" width="${s.length * 14.8}" height="42" fill="#fff"/>` + text(500, y, s, 34);
    h += group(row(r1 - 58, "pieces we can cut out"), fadeIn(t, t1)) + group(row(r2 - 58, "every one contains such a piece"), fadeIn(t, t3));
    h += group(box(270, r1, fadeIn(t, t2, 0.6), "tick") + box(730, r1, fadeIn(t, t2 + 1, 0.6), "tick") + group(text(780, r1 + 12, "in part", 36, { anchor: "start" }), fadeIn(t, t2 + 1.4)), fadeIn(t, t1));
    h += group(box(270, r2, fadeIn(t, t4, 0.6), "tick") + box(730, r2, 0, t >= t5 ? "open" : "") + group(text(730, r2 + 18, "?", 52), fadeIn(t, t5)), fadeIn(t, t3));
    return h;
  };
  await record("07_same_plan", H, dur, draw, 14);
}

const ALL = { "03_hard": hard03, "04_caterpillar": caterpillar04, "05_lobster": lobster05, "06_maps": maps06, "07_same_plan": same07, "08_stack": stack08, "10_newest": newest10 };
(async () => { const want = process.argv.slice(2); for (const name of want.length ? want : Object.keys(ALL)) await ALL[name](); })();
