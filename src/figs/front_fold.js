// A second front-page animation (draft for the author's review), in the look of tools/relay/explain.html.
// The author's storyboard (23 Dec 2026):
//   1 a gracefully labelled tree in an ordinary drawing;
//   2 the edges are pushed out one at a time until each is drawn to scale (an edge labelled k is k units long);
//   3 the nodes come down onto the ground, wherever the forces put them (lengths kept: the edges are rigid threads);
//   4 one node at a time is folded over its neighbour, turning above the ground only and keeping its length,
//     until the nodes stand in order with 0 at the left.
// The drawn arcs are allowed to give (they flatten to a spoke as a node turns over); the lengths never change.
// Tree and labelling: the six-node example of the explainer.
//   figures/front_fold.gif
// Run: node src/figs/front_fold.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const FPS = 20, U = 62, LY = 430, X0 = 183, EQ = 115;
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
  const dx = 400 - (Math.min(...xs) + Math.max(...xs)) / 2, dy = 230 - (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] + dx, q[1] + dy]);
}

function build() {
  const F = [], push = (pos, o = {}) => F.push({ pos: pos.map(q => q.slice()), bend: 0, ring: -1, hl: -1, line: 0, done: 0, ...o });
  const hold = (sec, pos, o) => { for (let f = 0; f < sec * FPS; f++) push(pos, o); };
  // 1 the ordinary drawing
  const s = TREE.map(() => 0); hold(1.2, plane(s));
  // 2 push the edges out, shortest first
  const order = TREE.map((e, i) => i).sort((a, b) => TREE[a].k - TREE[b].k);
  for (const i of order) { for (let f = 0; f < 0.75 * FPS; f++) { s[i] = ez((f + 1) / (0.75 * FPS)); push(plane(s), { hl: i }); } hold(0.2, plane(s), { hl: i }); }
  hold(0.6, plane(s));
  // 3 down onto the ground: rigid threads, a pull to one height, a light pull toward where each node will lie
  let pos = plane(s); const vel = pos.map(() => [0, 0]), ext = () => Math.max(...pos.map(q => Math.abs(q[1] - LY))), ext0 = ext();
  const T = 2.6;
  for (let f = 0; f < T * FPS; f++) {
    for (let k = 0; k < 4; k++) { const t = (f + k / 4) / FPS, pull = 0.06 * ez(t / 1.2), seat = 0.03 * ez(t / 1.5);
      for (let i = 0; i < N; i++) { vel[i][1] += (LY - pos[i][1]) * pull; vel[i][0] += (X0 + GROUND[i] * U - pos[i][0]) * seat;
        vel[i][0] *= 0.6; vel[i][1] *= 0.6; pos[i][0] += vel[i][0]; pos[i][1] += vel[i][1]; }
      for (let it = 0; it < 12; it++) for (const e of TREE) { const dx = pos[e.c][0] - pos[e.p][0], dy = pos[e.c][1] - pos[e.p][1],
        d = Math.hypot(dx, dy) || 1e-6, c = (d - e.k * U) / d / 2; pos[e.p][0] += dx * c; pos[e.p][1] += dy * c; pos[e.c][0] -= dx * c; pos[e.c][1] -= dy * c; } }
    const u = ez((f / FPS - (T - 0.5)) / 0.5);                 // settle exactly
    const shown = pos.map((q, i) => [q[0] + (X0 + GROUND[i] * U - q[0]) * u, q[1] + (LY - q[1]) * u]);
    if (u >= 1) pos = shown;
    push(shown, { bend: Math.max(Math.pow(cl(1 - ext() / ext0), 1.4), u), line: ez(f / FPS / 0.8) });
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
  for (let f = 0; f < 2.8 * FPS; f++) push(end, { bend: 1, line: 1, done: cl(f / FPS / 0.4) });
  return F;
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const YEL="#ffe98a";
function draw(c,fr){
 const n=c.lab.length, R=19, FS=21, LY=c.LY; let h="";
 if(fr.line>0) h+='<line x1="90" x2="710" y1="'+LY+'" y2="'+LY+'" stroke="#ccc" stroke-width="1.5" opacity="'+fr.line+'"/>';
 if(fr.ring>=0){const q=fr.pos[fr.ring]; h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+8)+'" fill="'+YEL+'"/>';}
 const mid=[];
 c.E.forEach((e,i)=>{const P=fr.pos[e.p],Q=fr.pos[e.c],hh=fr.bend*4/3*Math.abs(P[0]-Q[0])/2;
   h+='<path d="M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1]+'" fill="none" stroke="#111" stroke-width="2.5"/>';
   mid[i]=[(P[0]+Q[0])/2,(P[1]+Q[1])/2-0.75*hh];});
 c.E.forEach((e,i)=>{const m=mid[i];
   h+='<circle cx="'+m[0]+'" cy="'+m[1]+'" r="13" fill="'+(fr.hl===i?YEL:"#fff")+'"/><text x="'+m[0]+'" y="'+(m[1]+7)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic">'+e.k+'</text>';});
 for(let v=0;v<n;v++){const q=fr.pos[v];
   h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+q[0]+'" y="'+(q[1]+7)+'" text-anchor="middle" font-size="'+FS+'">'+c.lab[v]+'</text>';}
 h+='<text x="270" y="511" text-anchor="end" font-size="21">Nodes:</text>';
 for(let k=0;k<n;k++) h+='<circle cx="'+(300+k*38)+'" cy="504" r="14" fill="#fff" stroke="#111" stroke-width="1.5"/><text x="'+(300+k*38)+'" y="510" text-anchor="middle" font-size="18">'+k+'</text>';
 h+='<text x="270" y="555" text-anchor="end" font-size="21">Edges:</text>';
 if(fr.done>0) h+='<rect x="282" y="534" width="'+(38*(n-1)-2)+'" height="30" rx="3" fill="'+YEL+'" opacity="'+fr.done+'"/>';
 for(let k=1;k<n;k++){const on=fr.hl>=0&&c.E[fr.hl].k===k; if(on) h+='<circle cx="'+(300+(k-1)*38)+'" cy="548" r="14" fill="'+YEL+'"/>';
   h+='<text x="'+(300+(k-1)*38)+'" y="555" text-anchor="middle" font-size="21" font-style="italic">'+k+'</text>';}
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
