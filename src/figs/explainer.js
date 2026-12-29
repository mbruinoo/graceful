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
          nodes += text(a[0], a[1] + 9, s, 27, { op: a2 }); }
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
      for (const q of IN) pos[q].forEach((a, v) => nodes += dot(a, 20, "#fff", PIECE[q].col, 3) + text(a[0], a[1] + 9, g[q][v], 27));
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
      for (let v = 0; v < 6; v++) g += dot([X(v), Y], 22, "#fff", BLUE, 3) + text(X(v), Y + 9, v, 28);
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

const ALL = { "08_stack": stack08, "10_newest": newest10 };
(async () => { const want = process.argv.slice(2); for (const name of want.length ? want : Object.keys(ALL)) await ALL[name](); })();
