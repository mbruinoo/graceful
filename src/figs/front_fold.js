// The front-page animation (draft for the author's review), in the look of tools/relay/explain.html.
// Two views of one tree, side by side and the same size: "Standard graph form" on the left (still until an arc moves,
// then a d3-force graph that rearranges itself and comes to rest), and the linear diagram on the right.
// Seven sections of six seconds each (the author, 23 Dec 2026), each with one caption under the right-hand drawing:
//   1 a gracefully labelled tree; it becomes two equal copies, which part;
//   2 on the right the edges are pushed out one at a time until each is drawn to scale (an edge labelled k is k units);
//   3 the right tree comes down onto a line (d3-force: forceY to the row, forceX to each node's seat, rigid threads;
//     each edge bends up as it flattens), landing out of order;
//   4 one node at a time is folded over its neighbour, turning above the line only, its length kept, until the nodes
//     stand in order with 0 at the left;
//   5 the slide rule (README Lemma 1): the nodes stay put and one arc slides along the line as a solid thing. The
//     first slide closes a loop (red in both views, one node left out); a slide of another arc makes a tree again;
//   6 right slides (README Theorem 3): every arc goes to the left end (the star), then single steps to the right
//     turn the star into a path, a tree at every step;
//   7 adding a leaf (README Lemma 6): one new longest arc and one new node, at the right end and then at the left.
// Tree and labelling: the six-node example of the explainer.
//   figures/front_fold.gif
// Needs playwright with chromium, ffmpeg, and d3-force (v3), which is not in the repo:
//   npm install --prefix /tmp/d3 d3-force@3
// Run: NODE_PATH=/tmp/d3/node_modules node src/figs/front_fold.js
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");
const d3 = require("d3-force");

const W = 1200, H = 485, FPS = 20, SEC = 6, U = 60, EQ = 115, LY = 380;
const A = { cx: 300, cy: 230 }, B = { cx: 900, cy: 227 }, MID = { cx: 600, cy: 230 }, X0 = B.cx - 3.5 * U, XC = B.cx - 2.5 * U;
const LAB = [0, 5, 1, 4, 2, 3];                               // node -> label; node 0 is the root (label 0)
const TREE = [                                                // child, parent, direction in the plane (degrees)
  { c: 1, p: 0, deg: 0 }, { c: 2, p: 0, deg: -135 }, { c: 3, p: 0, deg: -50 }, { c: 4, p: 1, deg: -50 }, { c: 5, p: 1, deg: 40 }];
TREE.forEach(e => { e.k = Math.abs(LAB[e.c] - LAB[e.p]); });
const KS = TREE.map(e => e.k).concat([6, 7]);                 // the length of every arc, the two added leaves included
const GROUND = [0, 5, -1, 4, 8, 7];                           // where each node lands, in units from the root
const FLIPS = [2, 4, 5];                                      // the nodes folded over, in this order
const N = 6, cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };
const nodeAt = []; LAB.forEach((k, v) => { nodeAt[k] = v; });
const T = {                                                   // the caption of each section; "scale" is the author's wording, the rest are drafts
  start: "A gracefully labelled tree", scale: "Draw edge labels as lengths, to scale", land: "Lay the nodes on a line",
  fold: "Fold each node over until the nodes are in order", slide: "The slide rule",
  right: "Right slides: from the star to any caterpillar", leaf: "Add a leaf: one new longest arc", linear: "Linear diagram form" };

function plane(s, c) {                                        // s[i] = how far edge i has been pushed out; c = centre
  const pos = [[0, 0]];
  TREE.forEach((e, i) => { const L = EQ + (e.k * U - EQ) * s[i], a = e.deg * Math.PI / 180;
    pos[e.c] = [pos[e.p][0] + L * Math.cos(a), pos[e.p][1] + L * Math.sin(a)]; });
  const xs = pos.map(q => q[0]), ys = pos.map(q => q[1]);
  const dx = c.cx - (Math.min(...xs) + Math.max(...xs)) / 2, dy = c.cy - (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] + dx, q[1] + dy]);
}

// The left view: the ordinary drawing, perfectly still until an arc moves. From then on it is a d3-force graph:
// an edge lets go, travels to its new pair of nodes, and the graph rearranges itself and comes to rest.
function Left() {
  const centre = { cx: MID.cx, cy: MID.cy }; let nodes = null, links = null, fl = null, sim = null; const free = new Map();
  const wake = () => { nodes = plane(TREE.map(() => 0), centre).map((q, i) => ({ index: i, x: q[0], y: q[1] }));
    links = TREE.map((e, i) => ({ source: nodes[e.p], target: nodes[e.c], i })); fl = d3.forceLink(links).distance(84).strength(0.8);
    sim = d3.forceSimulation(nodes).stop().alphaDecay(0.035).alphaTarget(0).velocityDecay(0.45)
      .force("link", fl).force("charge", d3.forceManyBody().strength(-520).distanceMax(300))
      .force("x", d3.forceX(centre.cx).strength(0.05)).force("y", d3.forceY(centre.cy).strength(0.07)).force("collide", d3.forceCollide(24)); };
  return {
    centre,
    cut(i, to) { if (!sim) wake(); const l = links.find(x => x.i === i); free.set(i, { from: [l.source.index, l.target.index], to, w: 0 });
      links = links.filter(x => x.i !== i); fl.links(links); sim.alpha(Math.max(sim.alpha(), 0.2)); },
    setW(i, w) { free.get(i).w = w; },
    join(i, heat = 1) { const f = free.get(i); links.push({ source: nodes[f.to[0]], target: nodes[f.to[1]], i }); fl.links(links); free.delete(i); sim.alpha(heat); },
    addLeaf(at, i) { if (!sim) wake(); const p = nodes[at], n = { index: nodes.length, x: p.x + (p.x < centre.cx ? -40 : 40), y: p.y - 40 };
      nodes.push(n); sim.nodes(nodes); links.push({ source: p, target: n, i }); fl.links(links); sim.alpha(0.9); },
    step() {
      if (!sim) { const P = plane(TREE.map(() => 0), centre); return { pos: P, ends: TREE.map(e => [...P[e.p], ...P[e.c]]) }; }
      if (sim.alpha() > 0.004) sim.tick(3);
      nodes.forEach(n => { n.x = Math.max(centre.cx - 255, Math.min(centre.cx + 255, n.x)); n.y = Math.max(55, Math.min(395, n.y)); });
      const m = links.length + free.size, ends = [];
      for (let i = 0; i < m; i++) { const l = links.find(x => x.i === i);
        if (l) { ends.push([l.source.x, l.source.y, l.target.x, l.target.y]); continue; }
        const f = free.get(i), p = k => nodes[f.from[k]], q = k => nodes[f.to[k]], w = f.w;
        ends.push([p(0).x + (q(0).x - p(0).x) * w, p(0).y + (q(0).y - p(0).y) * w, p(1).x + (q(1).x - p(1).x) * w, p(1).y + (q(1).y - p(1).y) * w]); }
      return { pos: nodes.map(n => [n.x, n.y]), ends }; },
  };
}

function build() {
  const cur = { capA: 0, title: "", prev: "", tw: 1, tx: 600, px: 600, lab: LAB.slice(), nop: 1 }, left = Left(); let live = false, lastArgs = null;
  const title = (t, x = 900) => { cur.prev = cur.title; cur.px = cur.tx; cur.title = t; cur.tx = x; cur.tw = 0; };
  const F = [], push = (pos, o = {}) => { lastArgs = [pos, o]; cur.tw = Math.min(1, cur.tw + 1 / (0.45 * FPS));
    F.push({ pos: pos.map(q => q.slice()), bend: 0, ring: -1, hl: -1, line: 0, ...cur, lab: cur.lab.slice(), std: live ? left.step() : null, ...o }); };
  const hold = (sec, pos, o) => { for (let f = 0; f < Math.round(sec * FPS); f++) push(pos, o); };
  const run = (sec, fn) => { const n = Math.round(sec * FPS); for (let f = 0; f < n; f++) fn(ez((f + 1) / n), (f + 1) / n); };
  let mark = 0;
  const endSection = name => { const used = F.length - mark, want = SEC * FPS;       // every section lasts exactly SEC seconds
    if (used > want) throw new Error(name + " runs " + used / FPS + " s"); console.log(name, used / FPS, "s of motion");
    while (F.length - mark < want) push(lastArgs[0], { ...lastArgs[1], hl: -1, ring: -1 }); mark = F.length; };

  // 1 the ordinary drawing, centred; it becomes two equal copies, which part
  const s = TREE.map(() => 0); title(T.start, 600); hold(2.4, plane(s, MID));
  live = true;
  run(1.5, (_, x) => { const w = x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;          // ease in and out
    cur.tx = MID.cx + (A.cx - MID.cx) * w;                    // the opening caption travels with the left copy
    left.centre.cx = MID.cx + (A.cx - MID.cx) * w; left.centre.cy = MID.cy + (A.cy - MID.cy) * w;
    push(plane(s, { cx: MID.cx + (B.cx - MID.cx) * w, cy: MID.cy + (B.cy - MID.cy) * w })); });
  hold(0.9, plane(s, B)); title("", A.cx); run(0.5, (_, x) => { cur.capA = Math.max(0, 2 * x - 1); push(plane(s, B)); });
  endSection("1 tree");

  // 2 push the edges out, shortest first
  title(T.scale); hold(0.7, plane(s, B));
  const order = TREE.map((e, i) => i).sort((a, b) => TREE[a].k - TREE[b].k);
  for (const i of order) { run(TREE[i].k === 1 ? 0.7 : 0.9, w => { s[i] = w; push(plane(s, B), { hl: i }); }); hold(0.1, plane(s, B), { hl: i }); }
  endSection("2 to scale");

  // 3 down onto the line: d3-force, played at two thirds of its speed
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
  hold(0.1, at(), on); endSection("3 landing");

  // 4 fold one node at a time over its neighbour, above the line, length kept; then centre the row
  title(T.fold); hold(0.5, at(), on);
  for (const v of FLIPS) { const e = TREE.find(x => x.c === v), from = g[v] > g[e.p] ? 0 : Math.PI, L = e.k * U, piv = X0 + g[e.p] * U;
    hold(0.25, at(), { ...on, ring: v });
    run(0.85, w => { const th = from + (Math.PI - 2 * from) * w, p = at(); p[v] = [piv + L * Math.cos(th), LY - L * Math.sin(th)]; push(p, { ...on, ring: v }); });
    g[v] = g[e.p] + (from === 0 ? -e.k : e.k); hold(0.35, at(), on); }
  run(0.7, w => push(at().map(q => [q[0] + (XC - X0) * w, q[1]]), on));
  let slot = LAB.slice(); const row = () => slot.map(k => [XC + k * U, LY]);          // from here the nodes never move
  hold(0.1, row(), on); endSection("4 folds");

  // 5 the slide rule: one arc at a time, as a solid thing
  let P = TREE.map(e => Math.min(LAB[e.c], LAB[e.p])), ends = () => P.map((a, i) => [a, a + KS[i]]);   // P[i] = left end of arc i, in slots
  const loop = Q => { const E = Q.map((a, i) => [a, a + KS[i]]), keep = E.map(() => true);              // the edges left after stripping leaves
    for (let again = true; again;) { again = false; const deg = {};
      E.forEach((e, i) => { if (keep[i]) { deg[e[0]] = (deg[e[0]] || 0) + 1; deg[e[1]] = (deg[e[1]] || 0) + 1; } });
      E.forEach((e, i) => { if (keep[i] && (deg[e[0]] === 1 || deg[e[1]] === 1)) { keep[i] = false; again = true; } }); }
    return keep; };
  const slides = Q => { const out = []; Q.forEach((a, i) => { for (let b = 0; b + KS[i] < N; b++) if (b !== a) { const R = Q.slice(); R[i] = b; out.push([i, R]); } }); return out; };
  let best = null;                                            // the smallest loop and the shortest slides
  for (const [i, Q] of slides(P)) { const nr = loop(Q).filter(Boolean).length; if (!nr) continue;
    for (const [j, R] of slides(Q)) { if (j === i || loop(R).some(Boolean)) continue;
      const cost = nr * 10 + Math.abs(Q[i] - P[i]) + Math.abs(R[j] - Q[j]); if (!best || cost < best.cost) best = { cost, steps: [[i, Q], [j, R]] }; } }
  const px = Q => Q.map((a, i) => [XC + a * U, XC + (a + KS[i]) * U]);
  const fr = (Q, o) => ({ ...on, arcs: px(Q), ...o });
  const at2 = k => nodeAt[k];                                 // which node sits at slot k (fixed until the last section)
  // slide the arcs in `moves` ({i: new left end}) together, over `sec` seconds
  const slide = (moves, sec, red, hl, heat) => { const from = P.slice();
    for (const i in moves) left.cut(+i, [at2(moves[i]), at2(moves[i] + KS[i])]);
    run(sec, w => { const Q = from.slice(); for (const i in moves) { Q[i] = from[i] + (moves[i] - from[i]) * w; left.setW(+i, w); }
      push(row(), fr(Q, { red: red && red.map((r, j) => r && !(j in moves)), hl })); });
    for (const i in moves) { left.join(+i, heat); P[i] = moves[i]; } };
  title(T.slide); hold(0.8, row(), fr(P)); let red = null;
  for (const [i, Q] of best.steps) { hold(0.3, row(), fr(P, { red, hl: i })); slide({ [i]: Q[i] }, 1.3, red, i);
    red = loop(P); hold(0.3, row(), fr(P, { red, hl: i })); if (red.some(Boolean)) hold(1.2, row(), fr(P, { red })); }
  hold(0.1, row(), fr(P)); endSection("5 slide rule");

  // 6 right slides: every arc to the left end (the star), then one step right at a time to the path
  title(T.right); hold(0.5, row(), fr(P));
  const star = {}; P.forEach((a, i) => { if (a !== 0) star[i] = 0; }); slide(star, 1.1, null, -1, 1); hold(0.6, row(), fr(P));
  const byLen = k => KS.indexOf(k);
  for (const k of [1, 2, 3, 4, 1, 2]) { const i = byLen(k); slide({ [i]: P[i] + 1 }, 0.42, null, i, 0.6);
    if (loop(P).some(Boolean)) throw new Error("right slide gave a loop"); hold(0.08, row(), fr(P, { hl: i })); }
  hold(0.1, row(), fr(P)); endSection("6 right slides");

  // 7 add a leaf: a new longest arc and a new node, at the right end, then at the left
  title(T.leaf); hold(0.6, row(), fr(P));
  const grow = (i, a, b, v, sec) => run(sec, w => { const arcs = px(P); arcs[i] = [XC + a * U, XC + (a + (b - a) * w) * U];
    push(row(), fr(P, { arcs, hl: i, fresh: { [v]: cl(w * 3) } })); });
  slot.push(6); cur.lab.push(6); P.push(0); left.addLeaf(at2(0), 5); grow(5, 0, 6, 6, 1.1);          // leaf at the node labelled 0
  hold(0.9, row(), fr(P));
  run(0.35, (_, x) => { cur.nop = 1 - x; push(row(), fr(P)); });                                       // every number goes up by one
  cur.lab = cur.lab.map(k => k + 1); slot.push(-1); cur.lab.push(0); P.push(-1); left.addLeaf(6, 6);   // leaf at the last node
  run(1.1, (w, x) => { cur.nop = cl(x * 3); const arcs = px(P); arcs[6] = [XC + (6 - 7 * w) * U, XC + 6 * U];
    push(row(), fr(P, { arcs, hl: 6, fresh: { 7: cl(w * 3) } })); });
  hold(0.5, row(), fr(P)); title(T.linear); hold(0.1, row(), fr(P)); endSection("7 leaves");
  return F;
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"></svg><script>
const YEL="#ffe98a", RED="#d0021b";
function draw(c,fr){
 const n=fr.pos.length, m=fr.arcs?fr.arcs.length:5, R=15, FS=18, LY=c.LY, CY=450; let h="";
 const col=i=>fr.red&&fr.red[i]?RED:"#111", vop=v=>fr.fresh&&v in fr.fresh?fr.fresh[v]:1;
 const elab=(x,y,i)=>'<circle cx="'+x+'" cy="'+y+'" r="10.5" fill="'+(fr.hl===i?YEL:"#fff")+'"/><text x="'+x+'" y="'+(y+6)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic" style="fill:'+col(i)+'">'+c.ks[i]+'</text>';
 const node=(q,v)=>'<g opacity="'+vop(v)+'"><circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+6)+'" text-anchor="middle" font-size="'+FS+'" opacity="'+fr.nop+'">'+fr.lab[v]+'</text></g>';
 // right: the tree that becomes the linear diagram
 if(fr.line>0) h+='<line x1="625" x2="1175" y1="'+LY+'" y2="'+LY+'" stroke="#ccc" stroke-width="1.5" opacity="'+fr.line+'"/>';
 if(fr.ring>=0){const q=fr.pos[fr.ring]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+7)+'" fill="'+YEL+'"/>';}
 const mid=[];
 for(let i=0;i<m;i++){const e=c.E[i],P=fr.arcs?[fr.arcs[i][0],LY]:fr.pos[e.p],Q=fr.arcs?[fr.arcs[i][1],LY]:fr.pos[e.c],dx=P[0]-Q[0],dy=P[1]-Q[1],hh=fr.bend*(fr.slope?dx*dx/(dx*dx+dy*dy||1):1)*4/3*Math.abs(dx)/2;
   const d='M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1];
   if(fr.arcs&&fr.hl===i) h+='<path d="'+d+'" fill="none" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round"/>';
   h+='<path d="'+d+'" fill="none" stroke="'+col(i)+'" stroke-width="2.5"/>';
   mid[i]=[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh];}
 for(let i=0;i<m;i++) h+=elab(mid[i][0],mid[i][1],i);
 for(let v=0;v<n;v++) h+=node(fr.pos[v],v);
 // left: the standard graph
 if(fr.std){const S=fr.std;
  S.ends.forEach((q,i)=>{ if(fr.arcs&&fr.hl===i) h+='<line x1="'+q[0]+'" y1="'+q[1]+'" x2="'+q[2]+'" y2="'+q[3]+'" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round"/>';
    h+='<line x1="'+q[0]+'" y1="'+q[1]+'" x2="'+q[2]+'" y2="'+q[3]+'" stroke="'+col(i)+'" stroke-width="2.5"/>';});
  S.ends.forEach((q,i)=>{h+=elab((q[0]+q[2])/2,(q[1]+q[3])/2,i);});
  for(let v=0;v<S.pos.length;v++) h+=node(S.pos[v],v);
 }
 if(fr.tw<1&&fr.prev) h+='<text x="'+fr.px+'" y="'+CY+'" text-anchor="middle" font-size="18" opacity="'+Math.max(0,1-2*fr.tw)+'">'+fr.prev+'</text>';
 if(fr.title) h+='<text x="'+fr.tx+'" y="'+CY+'" text-anchor="middle" font-size="18" opacity="'+Math.max(0,2*fr.tw-1)+'">'+fr.title+'</text>';
 if(fr.capA>0) h+='<text x="300" y="'+CY+'" text-anchor="middle" font-size="18" opacity="'+fr.capA+'">Standard graph form</text>';
 document.getElementById("s").innerHTML=h;
}
</script>`;

(async () => {
  const F = build(), tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontfold-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(PAGE);
  await pg.evaluate(c => { window.C = c; }, { E: TREE, ks: KS, LY });
  for (let i = 0; i < F.length; i++) {
    await pg.evaluate(fr => draw(window.C, fr), F[i]);
    await pg.screenshot({ path: path.join(tmp, String(i).padStart(4, "0") + ".png") });
  }
  await b.close();
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(tmp, "%04d.png"),
    "-vf", "fps=15,scale=1000:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=32[p];[b][p]paletteuse=dither=none", "-loop", "0", "figures/front_fold.gif"]);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", path.join(tmp, "%04d.png"),
    "-vf", "select='not(mod(n\\,30))',scale=600:-1,tile=4x7", "-frames:v", "1", path.join(tmp, "sheet.png")]);
  console.log(tmp, F.length / FPS + " s");
})();
