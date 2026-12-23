// Options for the front-page animation (drafts for the author's review), in the look of tools/relay/explain.html.
// The author's storyboard (23 Dec 2026): 1 unlabelled tree; 2 it drops onto the line in a random placement;
// 3 the numbers 0..n-1 appear left to right; 4 the edge lengths appear one at a time, a repeated length in red;
// 5 moves (two nodes exchange places, or one node is taken out and put in elsewhere) until every length is different.
// No words except the Nodes: and Edges: tally.
//   figures/front_1_six_exchange.gif   6 nodes, exchanges only
//   figures/front_2_six_insert.gif     6 nodes, take-out-and-put-in moves only
//   figures/front_3_eight_exchange.gif 8 nodes, exchanges only
//   figures/front_4_eight_mixed.gif    8 nodes, both kinds of move, no tally
// The start placement is a seeded random one at a fixed number of moves from a graceful labelling (breadth-first search).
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
function plan(tree, kinds, dist, seed) {
  const { n, E } = tree, key = p => p.join("");
  const graceful = p => new Set(E.map(([u, v]) => Math.abs(p[u] - p[v]))).size === n - 1;
  const all = []; (function rec(p, used) { if (p.length === n) { all.push(p.slice()); return; }
    for (let s = 0; s < n; s++) if (!used[s]) { used[s] = 1; p.push(s); rec(p, used); p.pop(); used[s] = 0; } })([], []);
  const D = new Map(); let front = all.filter(graceful); front.forEach(p => D.set(key(p), 0));
  for (let d = 1; d <= dist; d++) { const next = [];
    for (const p of front) for (const q of neighbours(p, kinds)) if (!D.has(key(q))) { D.set(key(q), d); next.push(q); }
    front = next; }
  const r = rng(seed); let cur = front[Math.floor(r() * front.length)]; const stages = [cur];
  while (D.get(key(cur)) > 0) { const down = neighbours(cur, kinds).filter(q => D.get(key(q)) === D.get(key(cur)) - 1);
    cur = down[Math.floor(r() * down.length)]; stages.push(cur); }
  return stages;
}

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const RED="#d0021b", YEL="#ffe98a";
const cl=x=>Math.max(0,Math.min(1,x)), ez=x=>{x=cl(x);return x*x*(3-2*x)};
function setup(c){
 const n=c.n, m=c.stages.length-1;
 c.tDrop=[1.0,2.6]; c.tNum=2.9; c.dNum=0.13; c.tEdge=c.tNum+n*c.dNum+0.5; c.dEdge=0.3;
 c.tMove=c.tEdge+(n-1)*c.dEdge+1.1; c.mv=1.3; c.gap=1.2; c.tEnd=c.tMove+m*(c.mv+c.gap)-c.gap+0.5;
 c.dur=Math.ceil((c.tEnd+2.6)*20)/20; c.LY=c.tally?400:440; c.X=k=>150+k*500/(n-1);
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
 const pos=v=>{const k=A[v]+(B[v]-A[v])*s, q=c.P[v]; const dip=(moving&&v===dipper)?Math.sin(Math.PI*s)*46:0; return [q[0]+(X(k)-q[0])*p, q[1]+(LY-q[1])*p+dip]};
 const since=st>0?t-(c.tMove+(st-1)*(c.mv+c.gap)+c.mv):99;
 const shown=i=>st===0&&!moving?cl((t-(c.tEdge+c.rank[i]*c.dEdge))/0.25):moving?(movers.includes(c.E[i][0])||movers.includes(c.E[i][1])?0:1):1;
 const fresh=i=>{const e=c.E[i],Z=c.stages[st-1]; return st>0&&(Z[e[0]]!==A[e[0]]||Z[e[1]]!==A[e[1]])};
 const op=i=>shown(i)*(fresh(i)&&!moving?cl(since/0.3):1);
 const val=c.E.map(e=>Math.abs(A[e[0]]-A[e[1]]));
 const vis=c.E.map((e,i)=>op(i)>0);
 const dup=val.map((x,i)=>vis[i]&&val.some((y,j)=>j!==i&&vis[j]&&y===x));
 let h="";
 if(p>0) h+='<line x1="110" x2="690" y1="'+LY+'" y2="'+LY+'" stroke="#bbb" stroke-width="1.5" opacity="'+p+'"/>';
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
    const stages = plan(tree, kinds, dist, seed);
    console.log(name, stages.map(s => s.join("")).join(" -> "));
    const dur = await pg.evaluate(c => { window.C = c; return setup(c); }, { ...tree, stages, tally });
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
