// Front-page animation, take B: the same storyboard as front_fold.js with a different motion model,
// so the author can compare the two (23 Dec 2026).
//   1 a gracefully labelled tree in an ordinary drawing, every edge one unit long;
//   2 the edges are pushed out one at a time, shortest first, until an edge labelled k is k units long.
//     Each edge is a damped spring on its own length (it overshoots a little and settles);
//   3 the nodes come down onto one row. This step is a real d3-force simulation: forceY pulls every node to
//     the row, forceX pulls it toward its own seat, forceLink plus a projection pass keeps the threads rigid,
//     and nothing may go below the row. An edge bends up into an arc as it flattens (bend ~ cos^2 of its slope);
//   4 folds, each one a hinged swing above the row with the length kept: a pendulum that is flicked up,
//     slows over the top, falls and lands with one small bounce. Order: node 2 over node 5, node 4 over
//     node 0, then the whole branch {5, 2, 3} over node 0. The view pans so the row stays in frame.
// Tree and labelling: the six-node example of the explainer (edges 0-5, 0-1, 0-4, 5-2, 5-3).
//   figures/front_fold_b.gif
// Needs playwright with chromium, ffmpeg, and d3-force (v3), which is not in the repo:
//   npm install --prefix /tmp/d3 d3-force@3
//   NODE_PATH=/tmp/d3/node_modules node src/figs/front_fold_b.js
// The frames and two contact sheets (sheet.png, dense.png) are left in the temp directory that is printed.
const { chromium } = require("playwright");
const d3 = require("d3-force");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const FPS = 20, U = 72, LY = 465, PCY = 250, R = 13;   // small nodes, so the edge of length 1 shows on both sides of its label
// nodes are named by their labels here
const EDGES = [                                               // child c hangs from parent p; deg = direction in the plane
  { c: 1, p: 0, deg: 20 }, { c: 4, p: 0, deg: -125 }, { c: 5, p: 0, deg: 170 }, { c: 2, p: 5, deg: -150 }, { c: 3, p: 5, deg: 50 }];
EDGES.forEach(e => { e.k = Math.abs(e.c - e.p); });
const N = 6;
const SEAT = [0, 1, -8, -3, -4, -5];                          // where node i lands, in units from node 0
const FOLDS = [                                               // set of nodes that turns, the node it turns about
  { set: [2], piv: 5, sec: 1.25 }, { set: [4], piv: 0, sec: 1.35 }, { set: [5, 2, 3], piv: 0, sec: 1.7 }];
const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };

function plane(L) {                                           // L[i] = current length of edge i in pixels
  const pos = []; pos[0] = [0, 0];
  EDGES.forEach((e, i) => { const a = e.deg * Math.PI / 180; pos[e.c] = [pos[e.p][0] + L[i] * Math.cos(a), pos[e.p][1] + L[i] * Math.sin(a)]; });
  const xs = pos.map(q => q[0]), ys = pos.map(q => q[1]);
  const dx = 400 - (Math.min(...xs) + Math.max(...xs)) / 2, dy = PCY - (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] + dx, q[1] + dy]);
}

function swing(nf) {                                          // angle 0..pi of a hinged swing, sampled on nf frames
  const G = 1, M = 3.2, TM = 0.9, REST = 0.22, dt = 0.002, tr = [];
  let th = 0, w = 0, bounces = 0;
  for (let s = 0; s < 200000; s++) {
    tr.push(th);
    w += (-G * Math.cos(th) + (th < TM && bounces === 0 ? M * (1 - th / TM) : 0)) * dt; th += w * dt;
    if (th >= Math.PI) { th = Math.PI; if (bounces >= 1 || Math.abs(w) < 0.1) break; w = -REST * w; bounces++; }
  }
  tr.push(Math.PI);
  return Array.from({ length: nf }, (_, f) => tr[Math.round((f + 1) / nf * (tr.length - 1))]);
}

function build() {
  const F = [], push = (pos, o = {}) => F.push({ pos: pos.map(q => q.slice()), on: 0, nodes: [], edges: [], ...o });
  const hold = (sec, pos, o) => { for (let f = 0; f < Math.round(sec * FPS); f++) push(pos, o); };

  // 1 the ordinary drawing: every edge one unit
  const L = EDGES.map(() => U), V = EDGES.map(() => 0), T = EDGES.map(() => U);
  hold(1.1, plane(L));

  // 2 push out, shortest first; each edge length is a damped spring (w = 13 rad/s, zeta = 0.55)
  const W = 13, Z = 0.55, SUB = 20;
  const order = EDGES.map((e, i) => i).sort((a, b) => EDGES[a].k - EDGES[b].k);
  for (const i of order) {
    const k = EDGES[i].k; T[i] = k * U;
    if (k === 1) V[i] = 230;                                  // already to scale: just a tug
    for (let f = 0; f < Math.round((k === 1 ? 0.55 : 0.8) * FPS); f++) {
      for (let s = 0; s < SUB; s++) for (let j = 0; j < L.length; j++) { const h = 1 / FPS / SUB;
        V[j] += (W * W * (T[j] - L[j]) - 2 * Z * W * V[j]) * h; L[j] += V[j] * h; }
      push(plane(L), { edges: [i] });
    }
  }
  T.forEach((t, j) => { L[j] = t; }); hold(0.5, plane(L));

  // 3 down onto the row: d3-force
  const cam0 = (Math.min(...SEAT) + Math.max(...SEAT)) / 2, sx = (u, cam) => 400 + (u - cam) * U;
  const nodes = plane(L).map((q, i) => ({ index: i, x: q[0], y: q[1], vx: 0, vy: 0 }));
  const links = EDGES.map(e => ({ source: e.c, target: e.p, len: e.k * U }));
  const fy = d3.forceY(LY), fx = d3.forceX(d => sx(SEAT[d.index], cam0));
  const sim = d3.forceSimulation(nodes).stop().alphaDecay(0).alpha(1).velocityDecay(0.2)
    .force("thread", d3.forceLink(links).distance(l => l.len).strength(1).iterations(6))
    .force("row", fy).force("seat", fx);
  const rigid = () => {                                       // threads exactly rigid, nothing below the row
    for (let it = 0; it < 30; it++) {
      for (const l of links) { const a = l.source, b = l.target, dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy) || 1e-6, c = (d - l.len) / d / 2;
        a.x -= dx * c; a.y -= dy * c; b.x += dx * c; b.y += dy * c; }
      for (const n of nodes) if (n.y > LY) { n.y = LY; if (n.vy > 0) n.vy = 0; }
    } };
  const TICKS = 2, err = () => Math.max(...nodes.map(n => Math.hypot(n.x - sx(SEAT[n.index], cam0), n.y - LY)));
  let fr = 0, blend = -1;
  while (true) {
    for (let s = 0; s < TICKS; s++) { const t = (fr + s / TICKS) / FPS;
      fy.strength(0.018 * sm(t / 0.5)); fx.strength(0.003 + 0.011 * sm(t / 1.0)); sim.tick(); rigid(); }
    fr++;
    if (blend < 0 && (err() < 3 || fr > 3.2 * FPS)) blend = 0;
    const u = blend < 0 ? 0 : sm(++blend / 5);
    push(nodes.map(n => [n.x + (sx(SEAT[n.index], cam0) - n.x) * u, n.y + (LY - n.y) * u]), { on: sm(fr / FPS / 0.45) });
    if (u >= 1) break;
  }
  const landFrames = fr;
  const g = SEAT.slice(); let cam = cam0;
  const at = c => g.map(u => [sx(u, c), LY]);
  hold(0.7, at(cam), { on: 1 });

  // 4 the folds
  for (const fo of FOLDS) {
    const es = EDGES.map((e, i) => i).filter(i => fo.set.includes(EDGES[i].c));
    const hi = { on: 1, nodes: fo.set, edges: es };
    hold(0.3, at(cam), hi);
    const after = g.slice(); fo.set.forEach(v => { after[v] = 2 * g[fo.piv] - g[v]; });
    const cam1 = (Math.min(...after) + Math.max(...after)) / 2, nf = Math.round(fo.sec * FPS), TH = swing(nf);
    for (let f = 0; f < nf; f++) { const c = cam + (cam1 - cam) * sm((f + 1) / (nf * 0.8)), p = at(c), th = TH[f];
      fo.set.forEach(v => { const d = g[v] - g[fo.piv]; p[v] = [sx(g[fo.piv] + d * Math.cos(th), c), LY - Math.abs(d) * U * Math.sin(th)]; });
      push(p, hi); }
    fo.set.forEach(v => { g[v] = after[v]; }); cam = cam1;
    hold(0.15, at(cam), hi); hold(0.3, at(cam), { on: 1 });
  }
  hold(2.5, at(cam), { on: 1 });
  return { F, landFrames };
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const YEL="#ffe98a";
function draw(c,fr){
 const R=c.R, FS=17; let h="";
 const geo=c.E.map(e=>{const P=fr.pos[e.p],Q=fr.pos[e.c],dx=Q[0]-P[0],dy=Q[1]-P[1],d=Math.hypot(dx,dy)||1,
   hh=fr.on*Math.pow(Math.abs(dx)/d,2)*4/3*Math.abs(dx)/2;
   return {d:'M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1], m:[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh]};});
 const ord=a=>a.map((x,i)=>i).sort((i,j)=>(a===geo?fr.edges:fr.nodes).includes(i)-(a===geo?fr.edges:fr.nodes).includes(j));
 const eo=ord(geo), no=ord(fr.pos);
 for(const i of fr.edges) h+='<path d="'+geo[i].d+'" fill="none" stroke="'+YEL+'" stroke-width="13" stroke-linecap="round"/>';
 for(const v of fr.nodes){const q=fr.pos[v]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+6)+'" fill="'+YEL+'"/>';}
 for(const i of eo) h+='<path d="'+geo[i].d+'" fill="none" stroke="#111" stroke-width="2.5"/>';
 for(const i of eo){const m=geo[i].m;
   h+='<circle cx="'+m[0]+'" cy="'+m[1]+'" r="9" fill="'+(fr.edges.includes(i)?YEL:"#fff")+'"/><text x="'+m[0]+'" y="'+(m[1]+6)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic">'+c.E[i].k+'</text>';}
 for(const v of no){const q=fr.pos[v];
   h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+6)+'" text-anchor="middle" font-size="'+FS+'">'+v+'</text>';}
 document.getElementById("s").innerHTML=h;
}
</script>`;

(async () => {
  const { F, landFrames } = build(), tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontfoldb-"));
  let lo = [1e9, 1e9], hi = [-1e9, -1e9];
  for (const fr of F) for (const q of fr.pos) { lo = [Math.min(lo[0], q[0]), Math.min(lo[1], q[1])]; hi = [Math.max(hi[0], q[0]), Math.max(hi[1], q[1])]; }
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  await pg.setContent(PAGE);
  await pg.evaluate(c => { window.C = c; }, { E: EDGES, R });
  for (let i = 0; i < F.length; i++) {
    await pg.evaluate(fr => draw(window.C, fr), F[i]);
    await pg.screenshot({ path: path.join(tmp, String(i).padStart(4, "0") + ".png") });
  }
  await b.close();
  const out = path.join(__dirname, "..", "..", "figures", "front_fold_b.gif");
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(tmp, "%04d.png"),
    "-vf", "split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none", "-loop", "0", out]);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", path.join(tmp, "%04d.png"),
    "-vf", "select='not(mod(n\\," + Math.floor(F.length / 20) + "))',scale=400:-1,tile=5x4", "-frames:v", "1", path.join(tmp, "sheet.png")]);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", path.join(tmp, "%04d.png"),
    "-vf", "select='not(mod(n\\,3))',scale=266:-1,tile=10x12", "-frames:v", "1", path.join(tmp, "dense.png")]);
  console.log(tmp, F.length / FPS + " s", "landing " + landFrames / FPS + " s",
    "node centres x " + lo[0].toFixed(0) + ".." + hi[0].toFixed(0) + ", y " + lo[1].toFixed(0) + ".." + hi[1].toFixed(0));
})();
