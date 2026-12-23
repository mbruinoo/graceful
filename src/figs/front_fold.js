// A second front-page animation (draft for the author's review), in the look of tools/relay/explain.html.
// The author's storyboard (23 Dec 2026):
//   1 a gracefully labelled tree in an ordinary drawing;
//   2 the edges are pushed out one at a time until each is drawn to scale (an edge labelled k is k units long);
//   3 the nodes come down onto the ground, wherever the forces put them (lengths kept: the edges are rigid threads);
//   4 one node at a time is folded over its neighbour, turning above the ground only and keeping its length,
//     until the nodes stand in order with 0 at the left.
//   Before step 2 a snapshot of the ordinary drawing shrinks into the corner as an inset ("Standard graph form").
//   5 at the end the nodes stay put and one arc is slid along the row as a solid thing (its length kept). The edge
//     now joins two other nodes, so the inset changes with it. The first slide closes a loop (those edges turn red,
//     in the row and in the inset alike, and one node is left out); a slide of another arc makes it a tree again.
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
  const cur = { snap: -1, flash: 0, cap: 0, lab: LAB.slice(), nop: LAB.map(() => 1), eop: TREE.map(() => 1) };
  const F = [], push = (pos, o = {}) => F.push({ pos: pos.map(q => q.slice()), bend: 0, ring: -1, hl: -1, line: 0, ...cur,
    lab: cur.lab.slice(), nop: cur.nop.slice(), eop: cur.eop.slice(), ...o });
  const hold = (sec, pos, o) => { for (let f = 0; f < sec * FPS; f++) push(pos, o); };
  // 1 the ordinary drawing
  const s = TREE.map(() => 0); hold(1.1, plane(s));
  // the snapshot: a frame closes round the drawing, and a copy shrinks into the corner
  cur.snap = 0; for (let f = 0; f < 0.3 * FPS; f++) { cur.flash = (f + 1) / (0.3 * FPS); push(plane(s)); }
  for (let f = 0; f < 0.8 * FPS; f++) { cur.snap = ez((f + 1) / (0.8 * FPS)); push(plane(s)); }
  for (let f = 0; f < 0.4 * FPS; f++) { cur.cap = (f + 1) / (0.4 * FPS); push(plane(s)); }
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
    hold(0.25, at(), { bend: 1, line: 1, ring: v });
    for (let f = 0; f < 0.85 * FPS; f++) { const w = ez((f + 1) / (0.85 * FPS)), th = from + (Math.PI - 2 * from) * w, p = at();
      p[v] = [piv + L * Math.cos(th), LY - L * Math.sin(th)]; push(p, { bend: 1, line: 1, ring: v }); }
    g[v] = g[e.p] + (from === 0 ? -e.k : e.k); hold(0.3, at(), { bend: 1, line: 1 }); }
  // centre the finished row
  const shift = 400 - (X0 + 2.5 * U);
  for (let f = 0; f < 0.7 * FPS; f++) push(at().map(q => [q[0] + shift * ez((f + 1) / (0.7 * FPS)), q[1]]), { bend: 1, line: 1 });
  const end = at().map(q => [q[0] + shift, q[1]]);
  hold(1.0, end, { bend: 1, line: 1 });
  // 5 slide one arc at a time; the nodes never move
  const P0 = plane(TREE.map(() => 0)), nodeAt = []; LAB.forEach((k, v) => { nodeAt[k] = v; });
  const xc = X0 + shift, arcs = TREE.map(e => Math.min(LAB[e.c], LAB[e.p]));          // left end of each arc, in slots
  const loop = A => { const E = A.map((a, i) => [a, a + TREE[i].k]), live = E.map(() => true);   // edges left after stripping leaves
    for (let again = true; again;) { again = false; const deg = Array(N).fill(0);
      E.forEach((e, i) => { if (live[i]) { deg[e[0]]++; deg[e[1]]++; } });
      E.forEach((e, i) => { if (live[i] && (deg[e[0]] === 1 || deg[e[1]] === 1)) { live[i] = false; again = true; } }); }
    return live; };
  const slides = A => { const out = []; A.forEach((a, i) => { for (let b = 0; b + TREE[i].k < N; b++) if (b !== a) { const B = A.slice(); B[i] = b; out.push([i, B]); } }); return out; };
  const clash = A => A.some((a, i) => { const p = P0[nodeAt[a]], q = P0[nodeAt[a + TREE[i].k]];     // an inset edge running through a third node
    return P0.some((r, v) => { if (v === nodeAt[a] || v === nodeAt[a + TREE[i].k]) return false;
      const t = Math.max(0, Math.min(1, ((r[0] - p[0]) * (q[0] - p[0]) + (r[1] - p[1]) * (q[1] - p[1])) / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)));
      return Math.hypot(p[0] + t * (q[0] - p[0]) - r[0], p[1] + t * (q[1] - p[1]) - r[1]) < 26; }); });
  let best = null;
  for (const [i, B] of slides(arcs)) { const red = loop(B), nr = red.filter(Boolean).length; if (!nr) continue;
    for (const [j, C] of slides(B)) { if (j === i || loop(C).some(Boolean)) continue;
      const cost = nr * 10 + Math.abs(B[i] - arcs[i]) + Math.abs(C[j] - B[j]) + (clash(B) || clash(C) ? 1000 : 0); if (!best || cost < best.cost) best = { cost, steps: [[i, B], [j, C]] }; } }
  const frameOf = (A, o) => ({ bend: 1, line: 1, arcs: A.map((a, i) => [xc + a * U, xc + (a + TREE[i].k) * U]),
    ins: A.map((a, i) => { const lo = Math.floor(a + 1e-9), w = a - lo, k = TREE[i].k, q = (s0) => P0[nodeAt[Math.min(N - 1, s0)]],
      L = [q(lo), q(lo + 1)], R = [q(lo + k), q(lo + k + 1)];
      return [L[0][0] + (L[1][0] - L[0][0]) * w, L[0][1] + (L[1][1] - L[0][1]) * w, R[0][0] + (R[1][0] - R[0][0]) * w, R[0][1] + (R[1][1] - R[0][1]) * w]; }), ...o });
  let A = arcs.slice(), red = A.map(() => false);
  for (const [i, B] of best.steps) { const n = Math.round((0.7 + 0.35 * Math.abs(B[i] - A[i])) * FPS);
    hold(0.35, end, frameOf(A, { red, hl: i }));
    for (let f = 0; f < n; f++) { const C = A.slice(); C[i] = A[i] + (B[i] - A[i]) * ez((f + 1) / n); push(end, frameOf(C, { red: red.map((r, j) => r && j !== i), hl: i })); }
    A = B; red = loop(A); hold(0.25, end, frameOf(A, { red, hl: i })); hold(B === best.steps[1][1] ? 2.8 : 1.4, end, frameOf(A, { red })); }
  console.log("slides", arcs.join(""), "->", best.steps.map(x => x[1].join("")).join(" -> "));
  return F;
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const YEL="#ffe98a", RED="#d0021b";
function draw(c,fr){
 const n=c.E.length+1, R=15, FS=18, LY=c.LY, lab=fr.lab; let h="";
 const val=c.E.map(e=>Math.abs(lab[e.c]-lab[e.p])), on=c.E.map((e,i)=>fr.eop[i]>0.5);
 const dup=val.map((x,i)=>fr.red?fr.red[i]:(on[i]&&val.some((y,j)=>j!==i&&on[j]&&y===x))), col=i=>dup[i]?RED:"#111";
 if(fr.line>0) h+='<line x1="90" x2="710" y1="'+LY+'" y2="'+LY+'" stroke="#ccc" stroke-width="1.5" opacity="'+fr.line+'"/>';
 if(fr.ring>=0){const q=fr.pos[fr.ring]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+7)+'" fill="'+YEL+'"/>';}
 const mid=[];
 c.E.forEach((e,i)=>{const P=fr.arcs?[fr.arcs[i][0],LY]:fr.pos[e.p],Q=fr.arcs?[fr.arcs[i][1],LY]:fr.pos[e.c],dx=P[0]-Q[0],dy=P[1]-Q[1],hh=fr.bend*(fr.slope?dx*dx/(dx*dx+dy*dy||1):1)*4/3*Math.abs(dx)/2;
   const d='M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1];
   if(fr.arcs&&fr.hl===i) h+='<path d="'+d+'" fill="none" stroke="'+YEL+'" stroke-width="11" stroke-linecap="round"/>';
   h+='<path d="'+d+'" fill="none" stroke="'+col(i)+'" stroke-width="2.5"/>';
   mid[i]=[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh];});
 c.E.forEach((e,i)=>{const m=mid[i]; if(fr.eop[i]<=0)return;
   h+='<g opacity="'+fr.eop[i]+'"><circle cx="'+m[0]+'" cy="'+m[1]+'" r="10.5" fill="'+(fr.hl===i?YEL:"#fff")+'"/><text x="'+m[0]+'" y="'+(m[1]+6)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic" style="fill:'+col(i)+'">'+(fr.arcs?e.k:val[i])+'</text></g>';});
 for(let v=0;v<n;v++){const q=fr.pos[v];
   h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+6)+'" text-anchor="middle" font-size="'+FS+'" opacity="'+fr.nop[v]+'">'+lab[v]+'</text>';}
 if(fr.snap>=0){                                            // the inset: the ordinary drawing, kept in step
  const k=1+(0.6-1)*fr.snap, cx=400+(122-400)*fr.snap, cy=250+(92-250)*fr.snap, T=q=>[cx+(q[0]-400)*k, cy+(q[1]-250)*k];
  const xs=c.P0.map(q=>q[0]), ys=c.P0.map(q=>q[1]), A=T([Math.min(...xs)-36,Math.min(...ys)-36]), B=T([Math.max(...xs)+36,Math.max(...ys)+36]);
  h+='<rect x="'+A[0]+'" y="'+A[1]+'" width="'+(B[0]-A[0])+'" height="'+(B[1]-A[1])+'" fill="#fff" stroke="#999" stroke-width="1.2" stroke-opacity="'+fr.flash+'"/>';
  const r=R*k+1, fs=FS*k+1.5;
  c.E.forEach((e,i)=>{const P=fr.ins?T([fr.ins[i][0],fr.ins[i][1]]):T(c.P0[e.p]),Q=fr.ins?T([fr.ins[i][2],fr.ins[i][3]]):T(c.P0[e.c]),mx=(P[0]+Q[0])/2,my=(P[1]+Q[1])/2;
    if(fr.ins&&fr.hl===i) h+='<line x1="'+P[0]+'" y1="'+P[1]+'" x2="'+Q[0]+'" y2="'+Q[1]+'" stroke="'+YEL+'" stroke-width="8" stroke-linecap="round"/>';
    h+='<line x1="'+P[0]+'" y1="'+P[1]+'" x2="'+Q[0]+'" y2="'+Q[1]+'" stroke="'+col(i)+'" stroke-width="'+(2.5*k+0.3)+'"/>';
    if(fr.eop[i]>0) h+='<g opacity="'+fr.eop[i]+'"><circle cx="'+mx+'" cy="'+my+'" r="'+(10.5*k+0.5)+'" fill="#fff"/><text x="'+mx+'" y="'+(my+fs/3)+'" text-anchor="middle" font-size="'+fs+'" font-style="italic" style="fill:'+col(i)+'">'+(fr.ins?e.k:val[i])+'</text></g>';});
  for(let v=0;v<n;v++){const q=T(c.P0[v]);
    h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+r+'" fill="#fff" stroke="#111" stroke-width="'+(2.2*k+0.2)+'"/><text x="'+q[0]+'" y="'+(q[1]+fs/3)+'" text-anchor="middle" font-size="'+fs+'" opacity="'+fr.nop[v]+'">'+lab[v]+'</text>';}
  if(fr.cap>0) h+='<text x="'+((A[0]+B[0])/2)+'" y="'+(B[1]+21)+'" text-anchor="middle" font-size="16" opacity="'+fr.cap+'">Standard graph form</text>';
 }
 document.getElementById("s").innerHTML=h;
}
</script>`;

(async () => {
  const F = build(), tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontfold-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  await pg.setContent(PAGE);
  await pg.evaluate(c => { window.C = c; }, { E: TREE, LY, P0: plane(TREE.map(() => 0)) });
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
