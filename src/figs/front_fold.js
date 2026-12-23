// The front-page fold animation (draft for the author's review), in the look of tools/relay/explain.html.
// Two views of one tree, side by side and the same size: "Standard graph form" on the left, a live d3-force graph
// that floats and rearranges itself; "Linear diagram form" on the right. The author's storyboard (23 Dec 2026):
//   1 a gracefully labelled tree in an ordinary drawing, centred;
//   2 a snapshot: two equal copies part, one to each half. The left one comes alive as a force-directed graph;
//   3 on the right the edges are pushed out one at a time until each is drawn to scale (an edge labelled k is k units);
//   4 the right tree comes down onto the ground (d3-force: forceY to the row, forceX to each node's seat, rigid
//     threads; each edge bends up as it flattens), landing out of order;
//   5 one node at a time is folded over its neighbour, turning above the ground only, its length kept, until the
//     nodes stand in order with 0 at the left;
//   6 the nodes stay put and one arc is slid along the row as a solid thing. The edge now joins two other nodes, so
//     the left graph lets go and re-attaches. The first slide closes a loop (red in both views, one node left out);
//     a slide of another arc makes it a tree again.
// Tree and labelling: the six-node example of the explainer.
//   figures/front_fold.gif
// Needs playwright with chromium, ffmpeg, and d3-force (v3), which is not in the repo:
//   npm install --prefix /tmp/d3 d3-force@3
// Run: NODE_PATH=/tmp/d3/node_modules node src/figs/front_fold.js
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");
const d3 = require("d3-force");

const W = 1200, H = 485, FPS = 20, U = 60, EQ = 115, LY = 380;
const A = { cx: 300, cy: 230 }, B = { cx: 900, cy: 227 }, MID = { cx: 600, cy: 230 }, X0 = B.cx - 3.5 * U;
const LAB = [0, 5, 1, 4, 2, 3];                               // node -> label; node 0 is the root (label 0)
const TREE = [                                                // child, parent, direction in the plane (degrees)
  { c: 1, p: 0, deg: 0 }, { c: 2, p: 0, deg: -135 }, { c: 3, p: 0, deg: -50 }, { c: 4, p: 1, deg: -50 }, { c: 5, p: 1, deg: 40 }];
TREE.forEach(e => { e.k = Math.abs(LAB[e.c] - LAB[e.p]); });
const GROUND = [0, 5, -1, 4, 8, 7];                           // where each node lands, in units from the root
const FLIPS = [2, 4, 5];                                      // the nodes folded over, in this order
const N = 6, cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };
const nodeAt = []; LAB.forEach((k, v) => { nodeAt[k] = v; });
const T = {                                                   // the caption under the right-hand drawing at each step (the first sits under the single opening drawing); "scale" is the author's wording, the rest are drafts
  start: "A gracefully labelled tree", linear: "Linear diagram form", scale: "Draw edge labels as lengths, to scale",
  land: "Lay the nodes on a line", fold: "Fold each node over until the nodes are in order",
  slide1: "Slide one arc along the line", loop: "The edge joins two other nodes: here it closes a loop",
  slide2: "Slide another arc", tree: "A tree again, and a different one" };

function plane(s, c) {                                        // s[i] = how far edge i has been pushed out; c = centre
  const pos = [[0, 0]];
  TREE.forEach((e, i) => { const L = EQ + (e.k * U - EQ) * s[i], a = e.deg * Math.PI / 180;
    pos[e.c] = [pos[e.p][0] + L * Math.cos(a), pos[e.p][1] + L * Math.sin(a)]; });
  const xs = pos.map(q => q[0]), ys = pos.map(q => q[1]);
  const dx = c.cx - (Math.min(...xs) + Math.max(...xs)) / 2, dy = c.cy - (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] + dx, q[1] + dy]);
}

// The left view: the ordinary drawing, perfectly still until an arc slides. From then on it is a d3-force graph:
// the edge lets go, travels to its new pair of nodes, and the graph rearranges itself and comes to rest.
function Left() {
  const centre = { cx: MID.cx, cy: MID.cy }; let nodes = null, links = null, fl = null, sim = null, free = null;
  const wake = () => { nodes = plane(TREE.map(() => 0), centre).map((q, i) => ({ index: i, x: q[0], y: q[1] }));
    links = TREE.map((e, i) => ({ source: nodes[e.p], target: nodes[e.c], i })); fl = d3.forceLink(links).distance(88).strength(0.8);
    sim = d3.forceSimulation(nodes).stop().alphaDecay(0.035).alphaTarget(0).velocityDecay(0.45)
      .force("link", fl).force("charge", d3.forceManyBody().strength(-520).distanceMax(300))
      .force("x", d3.forceX(centre.cx).strength(0.05)).force("y", d3.forceY(centre.cy).strength(0.07)).force("collide", d3.forceCollide(24)); };
  return {
    centre,
    cut(i, to) { if (!sim) wake(); const l = links.find(x => x.i === i); free = { i, from: [l.source.index, l.target.index], to, w: 0 };
      links = links.filter(x => x.i !== i); fl.links(links); sim.alpha(0.2); },
    join() { links.push({ source: nodes[free.to[0]], target: nodes[free.to[1]], i: free.i }); fl.links(links); free = null; sim.alpha(1); },
    setW(w) { free.w = w; },
    step() {
      if (!sim) { const P = plane(TREE.map(() => 0), centre); return { pos: P, ends: TREE.map(e => [...P[e.p], ...P[e.c]]) }; }
      if (sim.alpha() > 0.004) sim.tick(3);
      nodes.forEach(n => { n.x = Math.max(centre.cx - 255, Math.min(centre.cx + 255, n.x)); n.y = Math.max(55, Math.min(395, n.y)); });
      const ends = TREE.map((e, i) => { const l = links.find(x => x.i === i);
        if (l) return [l.source.x, l.source.y, l.target.x, l.target.y];
        const p = k => nodes[free.from[k]], q = k => nodes[free.to[k]], w = free.w;
        return [p(0).x + (q(0).x - p(0).x) * w, p(0).y + (q(0).y - p(0).y) * w, p(1).x + (q(1).x - p(1).x) * w, p(1).y + (q(1).y - p(1).y) * w]; });
      return { pos: nodes.map(n => [n.x, n.y]), ends }; },
  };
}

function build() {
  const cur = { capA: 0, capB: 0, flash: 0, title: "", prev: "", tw: 1, tx: 600, px: 600 }, left = Left(); let live = false;
  const title = (t, x = 900) => { cur.prev = cur.title; cur.px = cur.tx; cur.title = t; cur.tx = x; cur.tw = 0; };
  const F = [], push = (pos, o = {}) => { cur.tw = Math.min(1, cur.tw + 1 / (0.45 * FPS)); F.push({ pos: pos.map(q => q.slice()), bend: 0, ring: -1, hl: -1, line: 0, ...cur,
    std: live ? left.step() : null, ...o }); };
  const hold = (sec, pos, o) => { for (let f = 0; f < sec * FPS; f++) push(pos, o); };
  // 1 the ordinary drawing, centred in the whole frame
  const s = TREE.map(() => 0); title(T.start, 600); hold(1.8, plane(s, MID));
  // 2 the drawing becomes two equal copies, which part
  hold(0.2, plane(s, MID));
  live = true;
  for (let f = 0; f < 1.5 * FPS; f++) { const x = (f + 1) / (1.5 * FPS), w = x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;   // ease in and out
    cur.tx = MID.cx + (A.cx - MID.cx) * w;                    // the opening caption travels with the left copy
    left.centre.cx = MID.cx + (A.cx - MID.cx) * w; left.centre.cy = MID.cy + (A.cy - MID.cy) * w;
    push(plane(s, { cx: MID.cx + (B.cx - MID.cx) * w, cy: MID.cy + (B.cy - MID.cy) * w })); }
  title("", A.cx); for (let f = 0; f < 0.5 * FPS; f++) { cur.capA = Math.max(0, 2 * (f + 1) / (0.5 * FPS) - 1); push(plane(s, B)); }
  hold(1.2, plane(s, B)); title(T.scale); hold(0.8, plane(s, B));
  // 3 push the edges out, shortest first
  const order = TREE.map((e, i) => i).sort((a, b) => TREE[a].k - TREE[b].k);
  for (const i of order) { const n = Math.round((TREE[i].k === 1 ? 0.8 : 1.1) * FPS);
    for (let f = 0; f < n; f++) { s[i] = ez((f + 1) / n); push(plane(s, B), { hl: i }); } hold(0.2, plane(s, B), { hl: i }); }
  hold(1.0, plane(s, B)); title(T.land); hold(0.7, plane(s, B));
  // 4 down onto the ground: d3-force
  const seat = i => X0 + GROUND[i] * U;
  const nodes = plane(s, B).map((q, i) => ({ index: i, x: q[0], y: q[1], vx: 0, vy: 0 }));
  const links = TREE.map(e => ({ source: e.c, target: e.p, len: e.k * U }));
  const fy = d3.forceY(LY), fx = d3.forceX(d => seat(d.index));
  const sim = d3.forceSimulation(nodes).stop().alphaDecay(0).alpha(1).velocityDecay(0.2)
    .force("thread", d3.forceLink(links).distance(l => l.len).strength(1).iterations(6)).force("row", fy).force("seat", fx);
  const rigid = () => { for (let it = 0; it < 30; it++) {      // threads exactly rigid, nothing below the ground
    for (const l of links) { const a = l.source, b = l.target, dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy) || 1e-6, c = (d - l.len) / d / 2;
      a.x -= dx * c; a.y -= dy * c; b.x += dx * c; b.y += dy * c; }
    for (const n of nodes) if (n.y > LY) { n.y = LY; if (n.vy > 0) n.vy = 0; } } };
  const err = () => Math.max(...nodes.map(n => Math.hypot(n.x - seat(n.index), n.y - LY)));
  for (let fr = 0, blend = -1; ;) {
    for (let k = 0; k < 2; k++) { const t = (fr + k / 2) / FPS; fy.strength(0.018 * ez(t / 0.5)); fx.strength(0.003 + 0.011 * ez(t / 1.0)); sim.tick(); rigid(); }
    fr++; if (blend < 0 && (err() < 3 || fr > 3.2 * FPS)) blend = 0;
    const u = blend < 0 ? 0 : ez(++blend / 5);
    push(nodes.map(n => [n.x + (seat(n.index) - n.x) * u, n.y + (LY - n.y) * u]), { bend: ez(fr / FPS / 0.45), slope: 1, line: ez(fr / FPS / 0.8) });
    if (u >= 1) { console.log("landing", fr / FPS, "s"); break; }
  }
  const g = GROUND.slice(), at = () => g.map(k => [X0 + k * U, LY]), on = { bend: 1, line: 1 };
  hold(1.0, at(), on); title(T.fold); hold(0.6, at(), on);
  // 5 fold one node at a time over its neighbour, above the ground, length kept
  for (const v of FLIPS) { const e = TREE.find(x => x.c === v), from = g[v] > g[e.p] ? 0 : Math.PI, L = e.k * U, piv = X0 + g[e.p] * U;
    hold(0.25, at(), { ...on, ring: v });
    for (let f = 0; f < 0.85 * FPS; f++) { const w = ez((f + 1) / (0.85 * FPS)), th = from + (Math.PI - 2 * from) * w, p = at();
      p[v] = [piv + L * Math.cos(th), LY - L * Math.sin(th)]; push(p, { ...on, ring: v }); }
    g[v] = g[e.p] + (from === 0 ? -e.k : e.k); hold(0.3, at(), on); }
  // centre the finished row in its half
  const shift = B.cx - (X0 + 2.5 * U);
  title(T.linear); for (let f = 0; f < 0.7 * FPS; f++) { push(at().map(q => [q[0] + shift * ez((f + 1) / (0.7 * FPS)), q[1]]), on); }
  const end = at().map(q => [q[0] + shift, q[1]]);
  hold(1.4, end, on);
  // 6 slide one arc at a time; the nodes never move
  const xc = X0 + shift, arcs = TREE.map(e => Math.min(LAB[e.c], LAB[e.p]));          // left end of each arc, in slots
  const loop = P => { const E = P.map((a, i) => [a, a + TREE[i].k]), keep = E.map(() => true);   // edges left after stripping leaves
    for (let again = true; again;) { again = false; const deg = Array(N).fill(0);
      E.forEach((e, i) => { if (keep[i]) { deg[e[0]]++; deg[e[1]]++; } });
      E.forEach((e, i) => { if (keep[i] && (deg[e[0]] === 1 || deg[e[1]] === 1)) { keep[i] = false; again = true; } }); }
    return keep; };
  const slides = P => { const out = []; P.forEach((a, i) => { for (let b = 0; b + TREE[i].k < N; b++) if (b !== a) { const Q = P.slice(); Q[i] = b; out.push([i, Q]); } }); return out; };
  let best = null;                                            // the smallest loop and the shortest slides
  for (const [i, P] of slides(arcs)) { const nr = loop(P).filter(Boolean).length; if (!nr) continue;
    for (const [j, Q] of slides(P)) { if (j === i || loop(Q).some(Boolean)) continue;
      const cost = nr * 10 + Math.abs(P[i] - arcs[i]) + Math.abs(Q[j] - P[j]); if (!best || cost < best.cost) best = { cost, steps: [[i, P], [j, Q]] }; } }
  const fr = (P, o) => ({ ...on, arcs: P.map((a, i) => [xc + a * U, xc + (a + TREE[i].k) * U]), ...o });
  let P = arcs.slice(), red = P.map(() => false);
  for (const [i, Q] of best.steps) { const n = Math.round((0.9 + 0.4 * Math.abs(Q[i] - P[i])) * FPS), last = Q === best.steps[1][1];
    title(last ? T.slide2 : T.slide1); hold(0.6, end, fr(P, { red, hl: i }));
    left.cut(i, [nodeAt[Q[i]], nodeAt[Q[i] + TREE[i].k]]);
    for (let f = 0; f < n; f++) { const w = ez((f + 1) / n), C = P.slice(); C[i] = P[i] + (Q[i] - P[i]) * w; left.setW(w);
      push(end, fr(C, { red: red.map((r, j) => r && j !== i), hl: i })); }
    left.join(); P = Q; red = loop(P); title(last ? T.tree : T.loop);
    hold(0.25, end, fr(P, { red, hl: i })); hold(last ? 3.2 : 2.4, end, fr(P, { red })); }
  console.log("slides", arcs.join(""), "->", best.steps.map(x => x[1].join("")).join(" -> "));
  return F;
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"></svg><script>
const YEL="#ffe98a", RED="#d0021b";
function draw(c,fr){
 const n=c.E.length+1, R=15, FS=18, LY=c.LY; let h="";
 const col=i=>fr.red&&fr.red[i]?RED:"#111";
 const elab=(x,y,i)=>'<circle cx="'+x+'" cy="'+y+'" r="10.5" fill="'+(fr.hl===i?YEL:"#fff")+'"/><text x="'+x+'" y="'+(y+6)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic" style="fill:'+col(i)+'">'+c.E[i].k+'</text>';
 const node=(q,v)=>'<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+6)+'" text-anchor="middle" font-size="'+FS+'">'+c.lab[v]+'</text>';
 // right: the tree that becomes the linear diagram
 if(fr.line>0) h+='<line x1="625" x2="1175" y1="'+LY+'" y2="'+LY+'" stroke="#ccc" stroke-width="1.5" opacity="'+fr.line+'"/>';
 if(fr.ring>=0){const q=fr.pos[fr.ring]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+7)+'" fill="'+YEL+'"/>';}
 const mid=[];
 c.E.forEach((e,i)=>{const P=fr.arcs?[fr.arcs[i][0],LY]:fr.pos[e.p],Q=fr.arcs?[fr.arcs[i][1],LY]:fr.pos[e.c],dx=P[0]-Q[0],dy=P[1]-Q[1],hh=fr.bend*(fr.slope?dx*dx/(dx*dx+dy*dy||1):1)*4/3*Math.abs(dx)/2;
   const d='M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1];
   if(fr.arcs&&fr.hl===i) h+='<path d="'+d+'" fill="none" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round"/>';
   h+='<path d="'+d+'" fill="none" stroke="'+col(i)+'" stroke-width="2.5"/>';
   mid[i]=[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh];});
 c.E.forEach((e,i)=>{h+=elab(mid[i][0],mid[i][1],i);});
 for(let v=0;v<n;v++) h+=node(fr.pos[v],v);
 // left: the standard graph, alive
 if(fr.std){const S=fr.std;
  S.ends.forEach((q,i)=>{ if(fr.arcs&&fr.hl===i) h+='<line x1="'+q[0]+'" y1="'+q[1]+'" x2="'+q[2]+'" y2="'+q[3]+'" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round"/>';
    h+='<line x1="'+q[0]+'" y1="'+q[1]+'" x2="'+q[2]+'" y2="'+q[3]+'" stroke="'+col(i)+'" stroke-width="2.5"/>';});
  S.ends.forEach((q,i)=>{h+=elab((q[0]+q[2])/2,(q[1]+q[3])/2,i);});
  for(let v=0;v<n;v++) h+=node(S.pos[v],v);
 }
 if(fr.flash>0){const xs=fr.pos.map(q=>q[0]),ys=fr.pos.map(q=>q[1]);
  h+='<rect x="'+(Math.min(...xs)-40)+'" y="'+(Math.min(...ys)-40)+'" width="'+(Math.max(...xs)-Math.min(...xs)+80)+'" height="'+(Math.max(...ys)-Math.min(...ys)+80)+'" fill="none" stroke="#999" stroke-width="1.2" opacity="'+fr.flash+'"/>';
  if(fr.std){const xs=fr.std.pos.map(q=>q[0]),ys=fr.std.pos.map(q=>q[1]);
   h+='<rect x="'+(Math.min(...xs)-40)+'" y="'+(Math.min(...ys)-40)+'" width="'+(Math.max(...xs)-Math.min(...xs)+80)+'" height="'+(Math.max(...ys)-Math.min(...ys)+80)+'" fill="none" stroke="#999" stroke-width="1.2" opacity="'+fr.flash+'"/>';}}
 const CY=450;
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
  await pg.evaluate(c => { window.C = c; }, { E: TREE, LY, lab: LAB });
  for (let i = 0; i < F.length; i++) {
    await pg.evaluate(fr => draw(window.C, fr), F[i]);
    await pg.screenshot({ path: path.join(tmp, String(i).padStart(4, "0") + ".png") });
  }
  await b.close();
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(tmp, "%04d.png"),
    "-vf", "fps=15,scale=1000:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=32[p];[b][p]paletteuse=dither=none", "-loop", "0", "figures/front_fold.gif"]);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", path.join(tmp, "%04d.png"),
    "-vf", "select='not(mod(n\\," + Math.floor(F.length / 24) + "))',scale=600:-1,tile=4x6", "-frames:v", "1", path.join(tmp, "sheet.png")]);
  console.log(tmp, F.length / FPS + " s");
})();
