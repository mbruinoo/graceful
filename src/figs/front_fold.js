// A second front-page animation (draft for the author's review), in the look of tools/relay/explain.html.
// The author's storyboard (23 Dec 2026):
//   1 a gracefully labelled tree in an ordinary drawing;
//   2 the edges are pushed out one at a time until each is drawn to scale (an edge labelled k is k units long);
//   3 the nodes come down onto the ground, wherever the forces put them (lengths kept: the edges are rigid threads);
//   4 one node at a time is folded over its neighbour, turning above the ground only and keeping its length,
//     until the nodes stand in order with 0 at the left.
// The drawn arcs are allowed to give (they flatten to a spoke as a node turns over); the lengths never change.
// Tree and labelling: the six-node example of the explainer.
// Timing of step 2 and the whole of step 3 follow the second take (src/figs/front_fold_b.js), which the author
// preferred for those: step 3 is a d3-force run (forceY to the row, forceX to each node's seat, rigid threads),
// and each edge bends up as it flattens (bend ~ cos^2 of its slope).
//   figures/front_fold.gif
// Needs playwright with chromium, ffmpeg, and d3-force (v3), which is not in the repo:
//   npm install --prefix /tmp/d3 d3-force@3
// Run: NODE_PATH=/tmp/d3/node_modules node src/figs/front_fold.js
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");
const d3 = require("d3-force");

const FPS = 20, U = 70, LY = 500, X0 = 155, EQ = 115;   // nodes are small enough that the edge of length 1 stays in view
const LAB = [0, 5, 1, 4, 2, 3];                               // node -> label; node 0 is the root (label 0)
const TREE = [                                                // child, parent, direction in the plane (degrees)
  { c: 1, p: 0, deg: 0 }, { c: 2, p: 0, deg: -135 }, { c: 3, p: 0, deg: -50 }, { c: 4, p: 1, deg: -50 }, { c: 5, p: 1, deg: 40 }];
TREE.forEach(e => { e.k = Math.abs(LAB[e.c] - LAB[e.p]); });
const GROUND = [0, 5, -1, 4, 8, 7];                           // where each node lands, in units from the root
const FLIPS = [2, 4, 5];                                      // the nodes folded over, in this order
const N = 6, cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };

function plane(s) {                                           // s[i] = how far edge i has been pushed out, 0..1
  const pos = [[0, 0]];
  TREE.forEach((e, i) => { const L = EQ + (e.k * U - EQ) * s[i], a = e.deg * Math.PI / 180;
    pos[e.c] = [pos[e.p][0] + L * Math.cos(a), pos[e.p][1] + L * Math.sin(a)]; });
  const xs = pos.map(q => q[0]), ys = pos.map(q => q[1]);
  const dx = 400 - (Math.min(...xs) + Math.max(...xs)) / 2, dy = 250 - (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] + dx, q[1] + dy]);
}

function build() {
  const F = [], push = (pos, o = {}) => F.push({ pos: pos.map(q => q.slice()), bend: 0, ring: -1, hl: -1, line: 0, done: 0, ...o });
  const hold = (sec, pos, o) => { for (let f = 0; f < sec * FPS; f++) push(pos, o); };
  // 1 the ordinary drawing
  const s = TREE.map(() => 0); hold(1.1, plane(s));
  // 2 push the edges out, shortest first
  const order = TREE.map((e, i) => i).sort((a, b) => TREE[a].k - TREE[b].k);
  for (const i of order) { const n = Math.round((TREE[i].k === 1 ? 0.55 : 0.8) * FPS);
    for (let f = 0; f < n; f++) { s[i] = ez((f + 1) / n); push(plane(s), { hl: i }); } }
  hold(0.5, plane(s));
  // 3 down onto the ground: d3-force, as in the second take
  const seat = i => X0 + GROUND[i] * U;
  const nodes = plane(s).map((q, i) => ({ index: i, x: q[0], y: q[1], vx: 0, vy: 0 }));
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
  const g = GROUND.slice(), at = () => g.map(k => [X0 + k * U, LY]);
  hold(0.7, at(), { bend: 1, line: 1 });
  // 4 fold one node at a time over its neighbour, above the ground, length kept
  for (const v of FLIPS) { const e = TREE.find(x => x.c === v), from = g[v] > g[e.p] ? 0 : Math.PI, L = e.k * U, piv = X0 + g[e.p] * U;
    hold(0.35, at(), { bend: 1, line: 1, ring: v });
    for (let f = 0; f < 1.4 * FPS; f++) { const w = ez((f + 1) / (1.4 * FPS)), th = from + (Math.PI - 2 * from) * w, p = at();
      p[v] = [piv + L * Math.cos(th), LY - L * Math.sin(th)]; push(p, { bend: 1, line: 1, ring: v }); }
    g[v] = g[e.p] + (from === 0 ? -e.k : e.k); hold(0.45, at(), { bend: 1, line: 1 }); }
  // centre the finished row
  const shift = 400 - (X0 + 2.5 * U);
  for (let f = 0; f < 0.7 * FPS; f++) push(at().map(q => [q[0] + shift * ez((f + 1) / (0.7 * FPS)), q[1]]), { bend: 1, line: 1 });
  const end = at().map(q => [q[0] + shift, q[1]]);
  for (let f = 0; f < 2.8 * FPS; f++) push(end, { bend: 1, line: 1 });
  return F;
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const YEL="#ffe98a";
function draw(c,fr){
 const n=c.lab.length, R=15, FS=18, LY=c.LY; let h="";
 if(fr.line>0) h+='<line x1="90" x2="710" y1="'+LY+'" y2="'+LY+'" stroke="#ccc" stroke-width="1.5" opacity="'+fr.line+'"/>';
 if(fr.ring>=0){const q=fr.pos[fr.ring]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+7)+'" fill="'+YEL+'"/>';}
 const mid=[];
 c.E.forEach((e,i)=>{const P=fr.pos[e.p],Q=fr.pos[e.c],dx=P[0]-Q[0],dy=P[1]-Q[1],hh=fr.bend*(fr.slope?dx*dx/(dx*dx+dy*dy||1):1)*4/3*Math.abs(dx)/2;
   h+='<path d="M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1]+'" fill="none" stroke="#111" stroke-width="2.5"/>';
   mid[i]=[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh];});
 c.E.forEach((e,i)=>{const m=mid[i];
   h+='<circle cx="'+m[0]+'" cy="'+m[1]+'" r="10.5" fill="'+(fr.hl===i?YEL:"#fff")+'"/><text x="'+m[0]+'" y="'+(m[1]+6)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic">'+e.k+'</text>';});
 for(let v=0;v<n;v++){const q=fr.pos[v];
   h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+6)+'" text-anchor="middle" font-size="'+FS+'">'+c.lab[v]+'</text>';}
 document.getElementById("s").innerHTML=h;
}
</script>`;

(async () => {
  const F = build(), tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontfold-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  await pg.setContent(PAGE);
  await pg.evaluate(c => { window.C = c; }, { lab: LAB, E: TREE, LY });
  for (let i = 0; i < F.length; i++) {
    await pg.evaluate(fr => draw(window.C, fr), F[i]);
    await pg.screenshot({ path: path.join(tmp, String(i).padStart(4, "0") + ".png") });
  }
  await b.close();
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(tmp, "%04d.png"),
    "-vf", "split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none", "-loop", "0", "figures/front_fold.gif"]);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", path.join(tmp, "%04d.png"),
    "-vf", "select='not(mod(n\\," + Math.floor(F.length / 20) + "))',scale=400:-1,tile=5x4", "-frames:v", "1", path.join(tmp, "sheet.png")]);
  console.log(tmp, F.length / FPS + " s");
})();
