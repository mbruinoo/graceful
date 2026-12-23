// The front-page animation (draft for the author's review), in the look of tools/relay/explain.html.
// The author's storyboard (23 Dec 2026): 1 unlabelled tree; 2 it settles into a row; 3 the numbers 0..n-1 appear
// left to right; 4 the edge lengths appear one at a time, a repeated length in red; 5 two nodes exchange places,
// again and again, until every length is different. No words except the Nodes: and Edges: tally.
// Step 2 is a force layout in the manner of d3-force (written out here, as in the explainer: links, repulsion,
// collision, and a pull toward one height that grows). No floor is drawn. As the tree flattens the edges bend
// upward so they do not hide behind one another, and end as arcs. The placement is whatever the forces give; the
// small starting jitter is the first (seeded) whose placement is the wanted number of exchanges from graceful.
//   figures/front_tree_to_line.gif   (five nodes; one node at a time is taken out and put into a gap)
// Run: node src/figs/front_gifs.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const T6 = { n: 6, E: [[4, 1], [0, 3], [0, 2], [5, 1], [0, 1]],
  P: [[500, 235], [300, 235], [595, 140], [595, 330], [205, 140], [205, 330]] };
const T5 = { n: 5, E: [[0, 1], [1, 2], [2, 3], [1, 4]],
  P: [[205, 250], [325, 255], [445, 250], [595, 235], [520, 135]] };
const T8 = { n: 8, E: [[0, 1], [1, 2], [2, 3], [1, 4], [2, 5], [2, 6], [3, 7]],
  P: [[170, 250], [290, 250], [430, 250], [560, 250], [290, 135], [370, 355], [490, 355], [655, 165]] };

function rng(seed) { let s = seed >>> 0; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
function neighbours(pos, kinds) {            // pos[v] = slot of node v
  const n = pos.length, out = [];
  if (kinds.includes("swap")) for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) {
    const q = pos.slice(); q[a] = pos[b]; q[b] = pos[a]; out.push(q); }
  if (kinds.includes("insert")) for (let v = 0; v < n; v++) for (let j = 0; j < n; j++) {
    const i = pos[v]; if (i === j || (j === i - 1)) continue;     // j = i - 1 is the same move as its neighbour going right
    out.push(pos.map((s, u) => u === v ? j : i < j ? (s > i && s <= j ? s - 1 : s) : (s >= j && s < i ? s + 1 : s))); }
  return out;
}
function distances(tree, kinds) {
  const { n, E } = tree, key = p => p.join("");
  const graceful = p => new Set(E.map(([u, v]) => Math.abs(p[u] - p[v]))).size === n - 1;
  const all = []; (function rec(p, used) { if (p.length === n) { all.push(p.slice()); return; }
    for (let s = 0; s < n; s++) if (!used[s]) { used[s] = 1; p.push(s); rec(p, used); p.pop(); used[s] = 0; } })([], []);
  const D = new Map(); let front = all.filter(graceful); front.forEach(p => D.set(key(p), 0));
  for (let d = 1; front.length; d++) { const next = [];
    for (const p of front) for (const q of neighbours(p, kinds)) if (!D.has(key(q))) { D.set(key(q), d); next.push(q); }
    front = next; }
  return D;
}
function pathDown(D, start, kinds, r) {
  const key = p => p.join(""); let cur = start; const stages = [cur];
  while (D.get(key(cur)) > 0) { const down = neighbours(cur, kinds).filter(q => D.get(key(q)) === D.get(key(cur)) - 1);
    cur = down[Math.floor(r() * down.length)]; stages.push(cur); }
  return stages;
}
// The flattening. Returns positions and the bend of the edges for every frame (20 per second), and the placement.
function simulate(tree, r, LY, mode) {
  const n = tree.n, FPS = 20, SUB = 3, RC = (n > 6 ? 17 : 19) + 3;
  const cy = tree.P.reduce((a, q) => a + q[1], 0) / n;
  const pos = tree.P.map(([x, y]) => [x + (r() - 0.5) * 16, y - cy + 210 + (r() - 0.5) * 16]), vel = pos.map(() => [0, 0]);
  const L = tree.E.map(([u, v]) => Math.hypot(pos[u][0] - pos[v][0], pos[u][1] - pos[v][1]));
  const ext = () => Math.max(...pos.map(q => q[1])) - Math.min(...pos.map(q => q[1])), ext0 = ext();
  const T0 = 0.9, T2 = 3.4, T3 = 4.1, frames = [], bend = [];
  const X = k => 150 + k * 500 / (n - 1);
  const rank0 = [...Array(n).keys()].sort((a, b) => pos[a][0] - pos[b][0]), slot0 = []; rank0.forEach((v, k) => slot0[v] = k);
  const cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };
  for (let f = 0; f < Math.round(T2 * FPS); f++) {
    frames.push(pos.map(q => q.slice())); bend.push(Math.pow(cl(1 - ext() / ext0), 1.4));
    for (let k = 0; k < SUB; k++) {
      const t = (f + k / SUB) / FPS; if (t < T0) continue;
      // mode "room": the links let go early and the nodes make room along the row while they come down, so nothing jams.
      // mode "seat": every node is also drawn toward its own seat in the row (its left-to-right rank at the start).
      const pull = (mode === "seat" ? 0.07 : 0.09) * ez((t - T0) / 1.1), link = 0.25 * (1 - 0.95 * ez((t - T0 - 0.1) / 0.8)),
        spread = mode === "seat" ? 0 : ez((t - T0 - 0.1) / 0.9), seat = mode === "seat" ? 0.06 * ez((t - T0) / 1.3) : 0;
      tree.E.forEach(([u, v], i) => { const dx = pos[v][0] - pos[u][0], dy = pos[v][1] - pos[u][1], d = Math.hypot(dx, dy) || 1e-6, c = link * (d - L[i]) / d / 2;
        vel[u][0] += dx * c; vel[u][1] += dy * c; vel[v][0] -= dx * c; vel[v][1] -= dy * c; });
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        const dx = pos[j][0] - pos[i][0], dy = pos[j][1] - pos[i][1], d2 = dx * dx + dy * dy + 1, c = 260 / d2 / Math.sqrt(d2);   // repulsion
        vel[i][0] -= dx * c; vel[i][1] -= dy * c; vel[j][0] += dx * c; vel[j][1] += dy * c;
        const want = spread * 2.6 * RC, ax = Math.abs(dx);                               // room along the row
        if (ax < want) { const c2 = 0.05 * (want - ax) * (dx >= 0 ? 1 : -1); vel[i][0] -= c2; vel[j][0] += c2; } }
      for (let i = 0; i < n; i++) { vel[i][1] += (LY - pos[i][1]) * pull; vel[i][0] += (400 - pos[i][0]) * 0.002 + (X(slot0[i]) - pos[i][0]) * seat;
        vel[i][0] *= 0.6; vel[i][1] *= 0.6; pos[i][0] += vel[i][0]; pos[i][1] += vel[i][1]; }
      for (let it = 0; it < 4; it++) for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {   // collision
        const dx = pos[j][0] - pos[i][0], dy = pos[j][1] - pos[i][1], d = Math.hypot(dx, dy) || 1e-6;
        if (d < 2 * RC) { const c = (d - 2 * RC) / d / 2; pos[i][0] += dx * c; pos[i][1] += dy * c; pos[j][0] -= dx * c; pos[j][1] -= dy * c; } }
    }
  }
  const order = [...Array(n).keys()].sort((a, b) => pos[a][0] - pos[b][0]), slot = []; order.forEach((v, k) => slot[v] = k);
  const settled = pos.every(q => Math.abs(q[1] - LY) < 6), b0 = bend[bend.length - 1];
  for (let f = 0; f < Math.round((T3 - T2) * FPS); f++) { const u = ez(f / ((T3 - T2) * FPS - 1));
    frames.push(pos.map((q, v) => [q[0] + (X(slot[v]) - q[0]) * u, q[1] + (LY - q[1]) * u])); bend.push(b0 + (1 - b0) * u); }
  return { frames, bend, slot, settled, T0 };
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const RED="#d0021b", YEL="#ffe98a";
const cl=x=>Math.max(0,Math.min(1,x)), ez=x=>{x=cl(x);return x*x*(3-2*x)};
function setup(c){
 const n=c.n, m=c.stages.length-1;
 c.tPhys=c.frames.length/20; c.tNum=c.tPhys+0.6; c.dNum=0.13; c.tEdge=c.tNum+n*c.dNum+0.5; c.dEdge=0.3;
 c.tMove=c.tEdge+(n-1)*c.dEdge+1.1; c.mv=1.3; c.gap=1.2; c.tEnd=c.tMove+m*(c.mv+c.gap)-c.gap+0.5;
 c.dur=Math.ceil((c.tEnd+2.6)*20)/20; c.X=k=>150+k*500/(n-1);
 const p0=c.stages[0]; c.order=c.E.map((e,i)=>[Math.abs(p0[e[0]]-p0[e[1]]),Math.min(p0[e[0]],p0[e[1]]),i]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(x=>x[2]);
 c.rank=[]; c.order.forEach((i,j)=>c.rank[i]=j); return c.dur;
}
function draw(c,t){
 const n=c.n, LY=c.LY, X=c.X, m=c.stages.length-1, R=n>6?17:19, FS=n>6?19:21;
 
 let st=0, s=0; for(let k=0;k<m;k++){const a=c.tMove+k*(c.mv+c.gap); if(t>=a+c.mv){st=k+1;s=0}else if(t>a){st=k;s=ez((t-a)/c.mv)}}
 const A=c.stages[st], B=c.stages[Math.min(st+1,m)], moving=s>0;
 const movers=[]; if(moving) for(let v=0;v<n;v++) if(A[v]!==B[v]) movers.push(v);
 movers.sort((u,v)=>Math.abs(B[v]-A[v])-Math.abs(B[u]-A[u])); const dipper=movers[0];
 const fi=Math.min(c.frames.length-1,Math.round(t*20)), phys=t<c.tPhys, p=phys?c.bend[fi]:1;
 const pos=v=>{if(phys)return c.frames[fi][v]; const k=A[v]+(B[v]-A[v])*s; const dip=(moving&&v===dipper)?Math.sin(Math.PI*s)*46:0; return [X(k), LY+dip]};
 const since=st>0?t-(c.tMove+(st-1)*(c.mv+c.gap)+c.mv):99;
 const shown=i=>st===0&&!moving?cl((t-(c.tEdge+c.rank[i]*c.dEdge))/0.25):moving?(movers.includes(c.E[i][0])||movers.includes(c.E[i][1])?0:1):1;
 const fresh=i=>{const e=c.E[i],Z=c.stages[st-1]; return st>0&&(Z[e[0]]!==A[e[0]]||Z[e[1]]!==A[e[1]])};
 const op=i=>shown(i)*(fresh(i)&&!moving?cl(since/0.3):1);
 const val=c.E.map(e=>Math.abs(A[e[0]]-A[e[1]]));
 const vis=c.E.map((e,i)=>op(i)>0);
 const dup=val.map((x,i)=>vis[i]&&val.some((y,j)=>j!==i&&vis[j]&&y===x));
 let h="";
  for(const v of movers.slice(0,1)){const q=pos(v); h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+8)+'" fill="'+YEL+'" opacity="'+Math.sin(Math.PI*cl(s*1.02))**0.4+'"/>';}
 c.E.forEach((e,i)=>{const P=pos(e[0]),Q=pos(e[1]),r=Math.abs(P[0]-Q[0])/2,hh=p*4/3*r;
   h+='<path d="M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1]+'" fill="none" stroke="'+(dup[i]?RED:"#111")+'" stroke-width="2.5"/>';});
 c.E.forEach((e,i)=>{const a=op(i); if(a<=0)return; const P=pos(e[0]),Q=pos(e[1]),r=Math.abs(P[0]-Q[0])/2,mx=(P[0]+Q[0])/2,my=(P[1]+Q[1])/2-0.75*4/3*r,col=dup[i]?RED:"#111";
   h+='<g opacity="'+a+'"><circle cx="'+mx+'" cy="'+my+'" r="12" fill="#fff"/><text x="'+mx+'" y="'+(my+7)+'" text-anchor="middle" font-size="'+FS+'" font-style="italic" style="fill:'+col+'">'+val[i]+'</text></g>';});
 const numOp=k=>cl((t-(c.tNum+k*c.dNum))/0.22);
 for(let v=0;v<n;v++){const q=pos(v), mv=movers.includes(v), k=A[v];
   const a=mv?0:numOp(k)*((st>0&&c.stages[st-1][v]!==A[v])?cl(since/0.3):1);
   h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+R+'" fill="#fff" stroke="#111" stroke-width="2.2"/>';
   if(a>0) h+='<text x="'+q[0]+'" y="'+(q[1]+FS/3)+'" text-anchor="middle" font-size="'+FS+'" opacity="'+a+'">'+k+'</text>';}
 if(c.tally){
  const a0=cl((t-(c.tNum-0.3))/0.3); h+='<text x="250" y="511" text-anchor="end" font-size="21" opacity="'+a0+'">Nodes:</text>';
  for(let k=0;k<n;k++){const a=numOp(k); if(a>0) h+='<g opacity="'+a+'"><circle cx="'+(280+k*38)+'" cy="504" r="14" fill="#fff" stroke="#111" stroke-width="1.5"/><text x="'+(280+k*38)+'" y="510" text-anchor="middle" font-size="18">'+k+'</text></g>';}
  const a1=cl((t-(c.tEdge-0.3))/0.3); h+='<text x="250" y="555" text-anchor="end" font-size="21" opacity="'+a1+'">Edges:</text>';
  if(t>c.tEnd) h+='<rect x="262" y="534" width="'+(38*(n-1)-2)+'" height="30" rx="3" fill="'+YEL+'" opacity="'+cl((t-c.tEnd)/0.4)+'"/>';
  const ord=val.map((x,i)=>[x,i]).sort((a,b)=>a[0]-b[0]||c.rank[a[1]]-c.rank[b[1]]);
  ord.forEach(([x,i],j)=>{const a=moving?0.25:(st===0?shown(i):cl(since/0.3)*0.75+0.25); if(a<=0)return; const col=dup[i]||(moving&&false)?RED:"#111";
    h+='<text x="'+(280+j*38)+'" y="555" text-anchor="middle" font-size="21" font-style="italic" opacity="'+a+'" style="fill:'+col+'">'+x+'</text>';});
 }
 document.getElementById("s").innerHTML=h;
}
</script>`;

const OPTS = [
  ["front_tree_to_line", T5, ["insert"], 2, 3, true, "seat"],
];

(async () => {
  const FPS = 20, tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontgif-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  await pg.setContent(PAGE);
  for (const [name, tree, kinds, dist, seed, tally, mode] of OPTS) {
    const D = distances(tree, kinds), r = rng(seed), LY = tally ? 400 : 440; let sim, tilt;
    let best = -1;                       // the wanted number of moves if some tilt gives it, else the nearest below
    for (let tries = 0; tries < 200; tries++) { const sm = simulate(tree, r, LY, mode), d = D.get(sm.slot.join(""));
      if (sm.settled && d >= 1 && d <= dist && d > best) { best = d; sim = sm; tilt = tries; if (d === dist) break; } }
    if (!sim) throw new Error("no tilt found for " + name);
    const stages = pathDown(D, sim.slot, kinds, r);
    console.log(name, "try", tilt, stages.map(s => s.join("")).join(" -> "));
    const dur = await pg.evaluate(c => { window.C = c; return setup(c); }, { ...tree, stages, tally, frames: sim.frames, bend: sim.bend, LY, T0: sim.T0 });
    const dir = path.join(tmp, name); fs.mkdirSync(dir);
    const N = Math.round(dur * FPS);
    for (let i = 0; i < N; i++) {
      await pg.evaluate(t => draw(window.C, t), i / FPS);
      await pg.screenshot({ path: path.join(dir, String(i).padStart(4, "0") + ".png") });
    }
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(dir, "%04d.png"),
      "-vf", "split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none", "-loop", "0",
      "figures/" + name + ".gif"]);
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", path.join(dir, "%04d.png"),
      "-vf", "select='not(mod(n\\," + Math.floor(N / 12) + "))',scale=400:-1,tile=4x3", "-frames:v", "1", path.join(tmp, name + "_sheet.png")]);
  }
  await b.close(); console.log(tmp);
})();
