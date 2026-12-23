// Options for the front-page animation (drafts for the author's review), in the look of tools/relay/explain.html.
// The author's storyboard (23 Dec 2026): 1 unlabelled tree; 2 it drops onto the line in a random placement;
// 3 the numbers 0..n-1 appear left to right; 4 the edge lengths appear one at a time, a repeated length in red;
// 5 moves (two nodes exchange places, or one node is taken out and put in elsewhere) until every length is different.
// No words except the Nodes: and Edges: tally.
//   figures/front_1_six_exchange.gif   6 nodes, exchanges only
//   figures/front_2_six_insert.gif     6 nodes, take-out-and-put-in moves only
//   figures/front_3_eight_exchange.gif 8 nodes, exchanges only
//   figures/front_4_eight_mixed.gif    8 nodes, both kinds of move, no tally
// Step 2 is a small physics run, not a morph: the tree hangs still, light gravity brings it down onto the line as a
// stiff body (some nodes rest on others), the edges then give slack so every node can reach the line, the nodes even
// out, and only then do the straight edges become arcs. The placement is whatever the physics gives; the starting
// tilt is the first one (seeded) whose placement is the wanted number of moves from a graceful labelling.
// Run: node src/figs/front_gifs.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const T6 = { n: 6, E: [[4, 1], [0, 3], [0, 2], [5, 1], [0, 1]],
  P: [[500, 235], [300, 235], [595, 140], [595, 330], [205, 140], [205, 330]] };
const T8 = { n: 8, E: [[0, 1], [1, 2], [2, 3], [1, 4], [2, 5], [2, 6], [3, 7]],
  P: [[170, 250], [290, 250], [430, 250], [560, 250], [290, 135], [370, 355], [490, 355], [655, 165]] };

function rng(seed) { let s = seed >>> 0; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
function neighbours(pos, kinds) {            // pos[v] = slot of node v
  const n = pos.length, out = [];
  if (kinds.includes("swap")) for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) {
    const q = pos.slice(); q[a] = pos[b]; q[b] = pos[a]; out.push(q); }
  if (kinds.includes("insert")) for (let v = 0; v < n; v++) for (let j = 0; j < n; j++) {
    const i = pos[v]; if (Math.abs(i - j) < 2) continue;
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
// The drop. Returns positions for every frame (20 per second) and the placement it ends in.
function simulate(tree, angle, LY) {
  const n = tree.n, FPS = 20, SUB = 10, dt = 1 / (FPS * SUB), RC = (n > 6 ? 17 : 19) + 1.5, G = 1100;
  const cx = tree.P.reduce((a, q) => a + q[0], 0) / n, cy = tree.P.reduce((a, q) => a + q[1], 0) / n;
  let pos = tree.P.map(([x, y]) => { const dx = x - cx, dy = y - cy, c = Math.cos(angle), s = Math.sin(angle);
    return [400 + dx * c - dy * s, 0 + dx * s + dy * c]; });
  const top = Math.min(...pos.map(q => q[1])); pos = pos.map(([x, y]) => [x, y + 45 - top]);
  let prev = pos.map(q => q.slice());
  const rest = []; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++)
    rest.push([i, j, Math.hypot(pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]), tree.E.some(e => (e[0] === i && e[1] === j) || (e[0] === j && e[1] === i))]);
  const T0 = 0.9, T1 = 3.1, T2 = 5.0, T3 = 5.9, frames = [];
  const cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };
  for (let f = 0; f < Math.round(T2 * FPS); f++) {
    frames.push(pos.map(q => q.slice()));
    for (let k = 0; k < SUB; k++) {
      const t = (f + k / SUB) / FPS; if (t < T0) continue;
      const stiff = 1 - ez((t - T1) / 0.5), spread = ez((t - T1) / 1.2);
      for (let i = 0; i < n; i++) { const vx = (pos[i][0] - prev[i][0]) * 0.992, vy = (pos[i][1] - prev[i][1]) * 0.992;
        prev[i] = pos[i].slice(); pos[i][0] += vx; pos[i][1] += vy + G * dt * dt; }
      for (let it = 0; it < 8; it++) {
        for (const [i, j, L, isE] of rest) {
          let dx = pos[j][0] - pos[i][0], dy = pos[j][1] - pos[i][1], d = Math.hypot(dx, dy) || 1e-6;
          const kk = (isE ? 0.9 : 0.35) * stiff;
          if (kk > 0) { const c = kk * (d - L) / d / 2; pos[i][0] += dx * c; pos[i][1] += dy * c; pos[j][0] -= dx * c; pos[j][1] -= dy * c; }
          dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]; d = Math.hypot(dx, dy) || 1e-6;
          if (d < 2 * RC) { const c = (d - 2 * RC) / d / 2; pos[i][0] += dx * c; pos[i][1] += dy * c; pos[j][0] -= dx * c; pos[j][1] -= dy * c; }
          if (spread > 0) { const want = spread * 2.5 * RC, ax = Math.abs(dx);          // slack: nodes ease apart along the line
            if (ax < want) { const c = 0.08 * (want - ax) / 2 * (dx >= 0 ? 1 : -1); pos[i][0] -= c; pos[j][0] += c; } }
        }
        for (let i = 0; i < n; i++) {
          if (pos[i][1] > LY) { pos[i][1] = LY; prev[i][0] = pos[i][0] - (pos[i][0] - prev[i][0]) * 0.9; }
          pos[i][0] = Math.max(140, Math.min(660, pos[i][0])); }
      }
    }
  }
  const order = [...Array(n).keys()].sort((a, b) => pos[a][0] - pos[b][0]), slot = []; order.forEach((v, k) => slot[v] = k);
  const settled = pos.every(q => q[1] > LY - 1);
  const X = k => 150 + k * 500 / (n - 1);
  for (let f = 0; f < Math.round((T3 - T2) * FPS); f++) { const u = ez(f / ((T3 - T2) * FPS - 1));
    frames.push(pos.map((q, v) => [q[0] + (X(slot[v]) - q[0]) * u, q[1] + (LY - q[1]) * u])); }
  return { frames, slot, settled, T0 };
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const RED="#d0021b", YEL="#ffe98a";
const cl=x=>Math.max(0,Math.min(1,x)), ez=x=>{x=cl(x);return x*x*(3-2*x)};
function setup(c){
 const n=c.n, m=c.stages.length-1;
 c.tPhys=c.frames.length/20; c.tDrop=[c.tPhys+0.2,c.tPhys+1.1]; c.tNum=c.tPhys+1.5; c.dNum=0.13; c.tEdge=c.tNum+n*c.dNum+0.5; c.dEdge=0.3;
 c.tMove=c.tEdge+(n-1)*c.dEdge+1.1; c.mv=1.3; c.gap=1.2; c.tEnd=c.tMove+m*(c.mv+c.gap)-c.gap+0.5;
 c.dur=Math.ceil((c.tEnd+2.6)*20)/20; c.X=k=>150+k*500/(n-1);
 const p0=c.stages[0]; c.order=c.E.map((e,i)=>[Math.abs(p0[e[0]]-p0[e[1]]),Math.min(p0[e[0]],p0[e[1]]),i]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(x=>x[2]);
 c.rank=[]; c.order.forEach((i,j)=>c.rank[i]=j); return c.dur;
}
function draw(c,t){
 const n=c.n, LY=c.LY, X=c.X, m=c.stages.length-1, R=n>6?17:19, FS=n>6?19:21;
 const p=ez((t-c.tDrop[0])/(c.tDrop[1]-c.tDrop[0]));
 let st=0, s=0; for(let k=0;k<m;k++){const a=c.tMove+k*(c.mv+c.gap); if(t>=a+c.mv){st=k+1;s=0}else if(t>a){st=k;s=ez((t-a)/c.mv)}}
 const A=c.stages[st], B=c.stages[Math.min(st+1,m)], moving=s>0;
 const movers=[]; if(moving) for(let v=0;v<n;v++) if(A[v]!==B[v]) movers.push(v);
 movers.sort((u,v)=>Math.abs(B[v]-A[v])-Math.abs(B[u]-A[u])); const dipper=movers[0];
 const fi=Math.min(c.frames.length-1,Math.round(t*20)), phys=t<c.tPhys;
 const pos=v=>{if(phys)return c.frames[fi][v]; const k=A[v]+(B[v]-A[v])*s; const dip=(moving&&v===dipper)?Math.sin(Math.PI*s)*46:0; return [X(k), LY+dip]};
 const since=st>0?t-(c.tMove+(st-1)*(c.mv+c.gap)+c.mv):99;
 const shown=i=>st===0&&!moving?cl((t-(c.tEdge+c.rank[i]*c.dEdge))/0.25):moving?(movers.includes(c.E[i][0])||movers.includes(c.E[i][1])?0:1):1;
 const fresh=i=>{const e=c.E[i],Z=c.stages[st-1]; return st>0&&(Z[e[0]]!==A[e[0]]||Z[e[1]]!==A[e[1]])};
 const op=i=>shown(i)*(fresh(i)&&!moving?cl(since/0.3):1);
 const val=c.E.map(e=>Math.abs(A[e[0]]-A[e[1]]));
 const vis=c.E.map((e,i)=>op(i)>0);
 const dup=val.map((x,i)=>vis[i]&&val.some((y,j)=>j!==i&&vis[j]&&y===x));
 let h="";
 {const a=cl((t-(c.T0-0.4))/0.4); if(a>0) h+='<line x1="110" x2="690" y1="'+LY+'" y2="'+LY+'" stroke="#bbb" stroke-width="1.5" opacity="'+a+'"/>';}
 for(const v of movers){const q=pos(v); h+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="'+(R+8)+'" fill="'+YEL+'" opacity="'+Math.sin(Math.PI*cl(s*1.02))**0.4+'"/>';}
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
  ["front_1_six_exchange", T6, ["swap"], 2, 7, true],
  ["front_2_six_insert", T6, ["insert"], 2, 5, true],
  ["front_3_eight_exchange", T8, ["swap"], 3, 11, true],
  ["front_4_eight_mixed", T8, ["swap", "insert"], 3, 4, false],
];

(async () => {
  const FPS = 20, tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontgif-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  await pg.setContent(PAGE);
  for (const [name, tree, kinds, dist, seed, tally] of OPTS) {
    const D = distances(tree, kinds), r = rng(seed), LY = tally ? 400 : 440; let sim, tilt;
    let best = -1;                       // the wanted number of moves if some tilt gives it, else the nearest below
    for (let tries = 0; tries < 80; tries++) { const tl = (r() - 0.5) * 1.6, sm = simulate(tree, tl, LY), d = D.get(sm.slot.join(""));
      if (sm.settled && d >= 1 && d <= dist && d > best) { best = d; sim = sm; tilt = tl; if (d === dist) break; } }
    if (!sim) throw new Error("no tilt found for " + name);
    const stages = pathDown(D, sim.slot, kinds, r);
    console.log(name, "tilt", tilt.toFixed(2), stages.map(s => s.join("")).join(" -> "));
    const dur = await pg.evaluate(c => { window.C = c; return setup(c); }, { ...tree, stages, tally, frames: sim.frames, LY, T0: sim.T0 });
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
