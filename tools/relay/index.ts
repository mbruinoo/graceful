// Progress relay: a running search POSTs short progress lines here; one private page shows them live.
// Nothing is stored on disk. Two secrets, both set as service variables, never in the code:
//   WRITE_TOKEN  required (as "Authorization: Bearer ...") to post a line
//   VIEW_TOKEN   part of the viewing address; anyone without it gets 404
// A line may be plain text, or JSON {msg, done, total, end?, keep? (card stays visible when quiet, until an end), state?:"working"|"done"|"waiting" (badge beside the title; "done" stays visible, unlike end), cum?:[counts per colour], legend?:[names], edges:[[u,v,colour?],...], panels?:[{t:title, edges, chips?:[[text,"ok"|"no"|""],...], c?:chips caption, n?:note}]} to draw the current tree, a progress bar, and several small drawings side by side. colour: 0 plain, 1 red highlight, 2.. one colour per group (e.g. per spider leg).
// /v/VIEW_TOKEN/play serves a self-contained playground page (source: play.html, copied in by build_play.py).
// Every other path answers 404. Lines are text only, capped in size and number.
const W = Bun.env.WRITE_TOKEN ?? "", V = Bun.env.VIEW_TOKEN ?? "";
const MAX_LINES = 400, MAX_LEN = 24000, MAX_VIEWERS = 6, MAX_PER_10S = 200;
type Line = { t: number; run: string; text: string };
const lines: Line[] = [];
const viewers = new Set<ReadableStreamDefaultController<Uint8Array>>();
const enc = new TextEncoder();
let windowStart = 0, windowCount = 0;
function same(a: string, b: string) {
  if (!a || !b || a.length !== b.length) return false;
  let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
const base = { "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer", "X-Content-Type-Options": "nosniff" };
const nf = () => new Response("Not found", { status: 404, headers: base });
function send(c: ReadableStreamDefaultController<Uint8Array>, s: string) { try { c.enqueue(enc.encode(s)); } catch { viewers.delete(c); } }
const PAGE = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Progress</title>
<style>:root{color-scheme:light dark}body{font:14px/1.4 ui-monospace,Menlo,monospace;margin:0;padding:16px;background:Canvas;color:CanvasText}
h1{font:600 18px system-ui;margin:0 0 4px}#s{font:12px system-ui;opacity:.7;margin-bottom:12px}
.run{border:1px solid color-mix(in srgb,CanvasText 25%,transparent);border-radius:8px;padding:10px 12px;margin:8px 0}
.name{font:600 13px system-ui}.now{font-size:15px;margin:4px 0;overflow-wrap:anywhere;white-space:pre-wrap}.pn{display:flex;flex-wrap:wrap;gap:10px 14px;margin:6px 0}.pn>div{flex:1 1 280px;max-width:440px;border:1px solid color-mix(in srgb,CanvasText 15%,transparent);border-radius:6px;padding:6px 8px}.pt{font:600 12px system-ui}.pc{font:11px system-ui;opacity:.85;margin-top:2px}.ch{display:inline-block;font:11px ui-monospace,monospace;border:1px solid color-mix(in srgb,CanvasText 30%,transparent);border-radius:9px;padding:0 6px;margin:2px 3px 0 0}.ch.ok{border-color:#2e9e68;color:#2e9e68}.ch.no{border-color:#d0453a;color:#d0453a;text-decoration:line-through}.age{font:11px system-ui;opacity:.6}
.bar{height:8px;border-radius:4px;background:color-mix(in srgb,CanvasText 15%,transparent);overflow:hidden;margin:6px 0}.bar{display:flex}.bar[hidden]{display:none}.st{font:600 11px system-ui;border-radius:9px;padding:1px 8px;margin-left:8px;color:#fff;vertical-align:1px}.st.w{background:#3b82c4;animation:pu 1.4s ease-in-out infinite}.st.d{background:#1f7a4d}.st.q{background:#888}@keyframes pu{50%{opacity:.45}}.bar div{height:100%;width:0;background:#3b82c4;flex:none}.lg{font:11px system-ui;opacity:.8}.lg i{display:inline-block;width:9px;height:9px;border-radius:2px;margin:0 4px 0 10px}svg{width:100%;max-width:600px;height:auto}
#log{margin-top:14px;max-height:50vh;overflow:auto;border-top:1px solid color-mix(in srgb,CanvasText 25%,transparent);padding-top:8px}
.hf .run.fin{display:none}#t{font:12px system-ui;display:block;margin:0 0 8px;cursor:pointer}
#log div{white-space:pre-wrap;overflow-wrap:anywhere;opacity:.85}</style></head><body>
<h1>Progress</h1><a id="pl" href="#" style="font:13px system-ui;color:#3b82c4;float:right">Playground: tree on the floor</a><div id="s">Connecting…</div><label id="t"><input type="checkbox" id="hf" checked> Hide finished runs <span id="fc"></span></label><div id="runs"></div><div id="log"></div>
<script>
const runs=new Map(),R=document.getElementById("runs"),L=document.getElementById("log"),S=document.getElementById("s");let n=0;
function draw(svg,e){while(svg.firstChild)svg.firstChild.remove();if(!Array.isArray(e)||!e.length)return;const NS="http://www.w3.org/2000/svg",P=[0,"#d0453a","#3b82c4","#2e9e68","#c98a00","#8e5bd0","#1aa3a3","#d0589b"];let mx=1;
 for(const q of e){if(!Array.isArray(q))return;mx=Math.max(mx,+q[0]||0,+q[1]||0)}const W=600,p=14,u=(W-2*p)/mx,y=150;
 for(const q of e){const a=Math.min(+q[0],+q[1]),b=Math.max(+q[0],+q[1]);if(!(b>a))continue;const r=(b-a)*u/2,h=Math.min(140,r*.9);const t=document.createElementNS(NS,"path");
  t.setAttribute("d","M"+(p+a*u)+","+y+" A"+r+","+h+" 0 0 1 "+(p+b*u)+","+y);const c=+q[2]||0;t.setAttribute("fill","none");t.setAttribute("stroke",c?P[c%8]||P[1]:"currentColor");t.setAttribute("stroke-width",c?"2.2":"1.2");t.setAttribute("opacity",c?"1":".7");svg.append(t)}
 for(let i=0;i<=mx;i++){const k=document.createElementNS(NS,"line");k.setAttribute("x1",p+i*u);k.setAttribute("x2",p+i*u);k.setAttribute("y1",y);k.setAttribute("y2",y+3);k.setAttribute("stroke","currentColor");k.setAttribute("opacity",".5");svg.append(k);
  if(mx<=24||i%5==0){const n=document.createElementNS(NS,"text");n.setAttribute("x",p+i*u);n.setAttribute("y",y+17);n.setAttribute("text-anchor","middle");n.setAttribute("font-size","14");n.setAttribute("fill","currentColor");n.setAttribute("opacity",".75");n.textContent=i;svg.append(n)}}
 const l=document.createElementNS(NS,"line");l.setAttribute("x1",p);l.setAttribute("x2",W-p);l.setAttribute("y1",y);l.setAttribute("y2",y);l.setAttribute("stroke","currentColor");l.setAttribute("opacity",".4");svg.append(l)}
function add(d){n++;let r=runs.get(d.run);if(!r){const b=document.createElement("div");b.className="run";const a=document.createElement("div");a.className="name";const nm=document.createElement("span");nm.textContent=d.run;const st=document.createElement("span");st.className="st";a.append(nm,st);
 const c=document.createElement("div");c.className="now";const g=document.createElement("div");g.className="bar";const f=document.createElement("div");g.append(f);g.hidden=true;
 const v=document.createElementNS("http://www.w3.org/2000/svg","svg");v.setAttribute("viewBox","0 0 600 172");v.style.display="none";const pn=document.createElement("div");pn.className="pn";
 const e=document.createElement("div");e.className="age";const k=document.createElement("div");k.className="lg";b.append(a,c,g,k,v,pn,e);R.prepend(b);r={b,c,e,g,f,v,k,pn,st,t:0,cum:null};runs.set(d.run,r)}
 let text=d.text,j=null;if(text[0]=="{"){try{j=JSON.parse(text)}catch{}}
 if(j&&typeof j=="object"){text=String(j.msg??"");const dn=+j.done,tt=+j.total;if(tt>0&&dn>=0){r.g.hidden=false;const pc=Math.min(100,100*dn/tt);if(Array.isArray(j.cum)){const C=["#1f7a4d","#3b82c4","#c0392b","#c98a00"],sm=x=>x.reduce((p,q)=>p+(+q||0),0);r.f.style.width="0";
   if(!r.cum||sm(j.cum)<sm(r.cum)||r.tt!==tt){while(r.g.children.length>1)r.g.lastChild.remove();r.cum=j.cum.map(()=>0);r.tt=tt}
   j.cum.forEach((x,i)=>{const dl=(+x||0)-(r.cum[i]||0);if(dl>0){const la=r.g.lastChild;if(la!==r.f&&la.dataset.i==i){la.style.width=(parseFloat(la.style.width)+100*dl/tt)+"%"}else{const z=document.createElement("div");z.dataset.i=i;z.style.background=C[i%4];z.style.width=(100*dl/tt)+"%";r.g.append(z)}}});r.cum=j.cum.slice();
   if(Array.isArray(j.legend)&&!r.k.firstChild)j.legend.slice(0,4).forEach((t,i)=>{const q=document.createElement("i");q.style.background=C[i];r.k.append(q,document.createTextNode(String(t)))})}
  else if(!r.cum)r.f.style.width=pc+"%";text=(text?text+"  ":"")+dn+" of "+tt+" ("+pc.toFixed(pc<10?1:0)+"%)"}
  if(j.edges){r.v.style.display="block";draw(r.v,j.edges)}else r.v.style.display="none";
  r.pn.replaceChildren();if(Array.isArray(j.panels))for(const q of j.panels.slice(0,24)){if(!q||typeof q!="object")continue;const d=document.createElement("div"),h=document.createElement("div");h.className="pt";h.textContent=String(q.t??"");d.append(h);
   if(Array.isArray(q.edges)){const s=document.createElementNS("http://www.w3.org/2000/svg","svg");s.setAttribute("viewBox","0 0 600 172");draw(s,q.edges);d.append(s)}
   if(Array.isArray(q.chips)){const w=document.createElement("div");w.className="pc";if(q.c)w.append(document.createTextNode(String(q.c)+" "));for(const z of q.chips.slice(0,40)){const sp=document.createElement("span");sp.className="ch"+(z[1]=="ok"?" ok":z[1]=="no"?" no":"");sp.textContent=String(Array.isArray(z)?z[0]:z);w.append(sp)}d.append(w)}
   if(q.n){const w=document.createElement("div");w.className="pc";w.textContent=String(q.n);d.append(w)}r.pn.append(d)}
  const E={built:["Built (complete)","#1f7a4d"],done:["Check complete","#1f7a4d"],cap:["Stopped at the time cap, not decided","#c98a00"],stranded:["Exhausted: no build exists","#c0392b"],ended:["Run ended","#888"]}[j.end];
  if(!r.cum)r.f.style.background=E?E[1]:"#3b82c4";if(E)text=E[0]+(text?".  "+text:"")}
 else if(text=="finished")text="Run ended";
 r.end=!!(j&&j.end)||text=="Run ended";r.keep=!!(j&&j.keep)&&!r.end;r.state=j&&j.state?String(j.state):"";r.c.textContent=text;r.t=d.t;const x=document.createElement("div");x.textContent=new Date(d.t).toLocaleTimeString()+"  "+d.run+"  "+text;L.prepend(x);while(L.children.length>300)L.lastChild.remove()}
function tick(){let fc=0;for(const r of runs.values()){const s=Math.round((Date.now()-r.t)/1000);const fin=r.end||(!r.keep&&s>1800);r.b.classList.toggle("fin",fin);const dn=r.end||r.state=="done",wk=!dn&&r.state!="waiting"&&(r.state=="working"?s<900:s<120);r.st.className="st "+(dn?"d":wk?"w":"q");r.st.textContent=dn?"\u2713 Done":wk?"\u25cf Working":r.state=="waiting"?"Waiting":"Quiet "+(s<120?s+" s":Math.round(s/60)+" min");if(fin)fc++;r.e.textContent=s<3?"updating now":s<120?s+" s ago":Math.round(s/60)+" min ago"}document.getElementById("fc").textContent=fc?"("+fc+" hidden or finished)":""}
document.getElementById("pl").href=location.pathname.replace(/\\/$/,"")+"/play";const HF=document.getElementById("hf");HF.onchange=()=>R.classList.toggle("hf",HF.checked);R.classList.add("hf");
setInterval(tick,1000);
const es=new EventSource(location.pathname.replace(/\\/$/,"")+"/stream");
es.onopen=()=>S.textContent="Connected. Lines appear as the search posts them.";
es.onmessage=e=>{try{add(JSON.parse(e.data));tick()}catch{}};
es.onerror=()=>S.textContent="Connection lost. Retrying…";
</script></body></html>`;
const PLAY = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Tree on the floor</title>
<style>:root{color-scheme:light dark}body{font:14px/1.45 system-ui;margin:0;padding:16px;background:Canvas;color:CanvasText;max-width:1100px}
h1{font:600 18px system-ui;margin:0 0 4px}.sub{opacity:.75;margin-bottom:10px;max-width:800px}a{color:#3b82c4}
.ctl{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin:8px 0}.ctl label{font-size:13px}
button,select,input{font:13px system-ui}button{padding:5px 10px;border-radius:7px;border:1px solid color-mix(in srgb,CanvasText 35%,transparent);background:color-mix(in srgb,CanvasText 6%,Canvas);color:CanvasText;cursor:pointer}
svg{width:100%;height:auto;display:block}#line{touch-action:none;user-select:none;-webkit-user-select:none}#tree{max-height:300px}
.box{border:1px solid color-mix(in srgb,CanvasText 22%,transparent);border-radius:8px;padding:8px 10px;margin:8px 0}.cap{font:600 12px system-ui;opacity:.75;margin-bottom:2px}
.axis{stroke:currentColor;opacity:.45}.arc{fill:none;stroke-width:2.4}.arc.ok{stroke:#2e9e68}.arc.no{stroke:#d0453a}.arc.wrap{stroke-dasharray:6 4}
.lab{font:600 15px ui-monospace,monospace;text-anchor:middle}.lab.ok{fill:#2e9e68}.lab.no{fill:#d0453a}
.tk{font:12px ui-monospace,monospace;text-anchor:middle;fill:currentColor;opacity:.65}.hole{fill:none;stroke:currentColor;opacity:.35}
.node{fill:#3b82c4;stroke:Canvas;stroke-width:2;cursor:grab}.node.dr{fill:#c98a00}.nl{font:600 13px system-ui;text-anchor:middle;fill:#fff;pointer-events:none}
.mk{font:600 15px ui-monospace,monospace;text-anchor:middle;cursor:pointer}.mk.sq{fill:#2e9e68}.mk.bad{fill:#d0453a;opacity:.6}.mk.ins{fill:currentColor;opacity:.4}
.te{stroke-width:2.4}.te.ok{stroke:#2e9e68}.te.no{stroke:#d0453a}.tn{font:12px ui-monospace,monospace;fill:currentColor;opacity:.8}
#msg{font:600 14px system-ui;margin:6px 0;min-height:20px}#msg.ok{color:#2e9e68}#msg.no{color:#d0453a}
.ch{display:inline-block;font:12px ui-monospace,monospace;border:1px solid color-mix(in srgb,CanvasText 30%,transparent);border-radius:9px;padding:0 7px;margin:2px 3px 0 0;opacity:.55}.ch.ok{border-color:#2e9e68;color:#2e9e68;opacity:1}.ch.no{border-color:#d0453a;color:#fff;background:#d0453a;opacity:1}</style></head><body>
<h1>Tree on the floor</h1>
<div class="sub">A tree dropped onto a line. Each edge becomes a bracket whose number is the distance between its two ends. Drag a dot to another slot (dropping on a taken slot swaps). The tree is graceful when the line has no spare slots and every bracket has a different number. <a id="back" href="#">Back to progress</a></div>
<div class="ctl"><label>Tree <select id="shape"><option value="rand">random</option><option value="path">path</option><option value="star">star</option><option value="spider">spider</option><option value="cat">caterpillar</option><option value="bin">binary</option></select></label>
<label>dots <input type="range" id="n" min="4" max="16" value="9"> <span id="nv">9</span></label>
<label id="legl">legs <input type="number" id="legs" min="2" max="8" value="3" style="width:44px"></label>
<label>Rule <select id="rule"><option value="line">distance on a line (graceful)</option><option value="circle">distance around a circle</option></select></label></div>
<div class="ctl"><button id="bdrop">Drop it again</button><button id="bloose">Stretch: lay it out loose</button><button id="bsq">Squeeze out spare slots</button><button id="bsolve">Show one answer</button></div>
<div id="msg"></div>
<div class="box"><div class="cap">On the floor: drag the dots</div><svg id="line" viewBox="0 0 1000 330"></svg></div>
<div class="box"><div class="cap">Bracket numbers in use</div><div id="ledger"></div></div>
<div class="box"><div class="cap">The same tree as an object (letters match; small numbers are the slots)</div><svg id="tree"></svg></div>
<div class="sub" id="note"></div>
<script>
const NS="http://www.w3.org/2000/svg",$=i=>document.getElementById(i),AX=250,AB="ABCDEFGHIJKLMNOP";
let n=9,m=8,E=[],pos=[],K=8,rule="line",drag=null,orig=null,extra="";
function el(t,a,x){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(x!==undefined)e.textContent=x;return e}
function mk(){E=[];const sh=$("shape").value,add=(a,b)=>E.push([a,b]);n=+$("n").value;m=n-1;
 if(sh=="path")for(let i=1;i<n;i++)add(i-1,i);
 else if(sh=="star")for(let i=1;i<n;i++)add(0,i);
 else if(sh=="spider"){const L=Math.max(2,Math.min(8,+$("legs").value||3)),last=[];for(let i=1;i<n;i++){const l=(i-1)%L;add(last[l]===undefined?0:last[l],i);last[l]=i}}
 else if(sh=="cat"){const s=Math.ceil(n/2);for(let i=1;i<s;i++)add(i-1,i);for(let i=s;i<n;i++)add((i-s)%s,i)}
 else if(sh=="bin")for(let i=1;i<n;i++)add((i-1)>>1,i);
 else for(let i=1;i<n;i++)add(Math.floor(Math.random()*i),i)}
function K0(){return rule=="circle"?2*m:m}
function drop(){K=K0();const s=[];for(let i=0;i<=K;i++)s.push(i);for(let i=K;i>0;i--){const j=Math.floor(Math.random()*(i+1)),t=s[i];s[i]=s[j];s[j]=t}pos=s.slice(0,n);extra="";render()}
function len(e,p,k){const d=Math.abs(p[e[0]]-p[e[1]]);return rule=="circle"?Math.min(d,k+1-d):d}
function stats(p,k){const c={};let cl=0;for(const e of E){const l=len(e,p,k);c[l]=(c[l]||0)+1}for(const q in c)if(c[q]>1)cl+=c[q]-1;return{c,cl}}
function cut(s){return pos.map(p=>p>s?p-1:p)}
function order(){const adj=[];for(let i=0;i<n;i++)adj.push([]);for(const e of E){adj[e[0]].push(e[1]);adj[e[1]].push(e[0])}
 let root=0,best=1e9;for(let r=0;r<n;r++){const d=bfs(adj,r).dep,ec=Math.max.apply(null,d);if(ec<best){best=ec;root=r}}return Object.assign(bfs(adj,root),{root})}
function bfs(adj,r){const par=[],dep=[],o=[r];for(let i=0;i<n;i++){par.push(-1);dep.push(-1)}dep[r]=0;for(let i=0;i<o.length;i++)for(const w of adj[o[i]])if(dep[w]<0){dep[w]=dep[o[i]]+1;par[w]=o[i];o.push(w)}return{par,dep,o}}
function loose(){rule="line";$("rule").value="line";const t=order(),used={};let mx=0;pos=[];pos[t.root]=0;for(const v of t.o.slice(1)){let p=mx+1+Math.floor(Math.random()*3);while(used[Math.abs(p-pos[t.par[v]])])p++;used[Math.abs(p-pos[t.par[v]])]=1;pos[v]=p;mx=p}K=mx;
 extra="Laid out loose: each dot was put far enough right (with some random slack) that its bracket got a new number. Now squeeze.";render()}
function cutSet(p,ss){return p.map(q=>{let c=0;for(const s of ss)if(q>s)c++;return q-c})}
function squeezeAll(){if(rule!="line")return;let did=0,big=0,go=true;while(go&&K>m){go=false;const occ={},em=[];pos.forEach(p=>occ[p]=1);for(let s=0;s<=K;s++)if(!occ[s])em.push(s);
  const tryS=ss=>{if(stats(cutSet(pos,ss),K-ss.length).cl==0){pos=cutSet(pos,ss);K-=ss.length;did+=ss.length;big=Math.max(big,ss.length);go=true;return true}return false};
  for(let a=0;a<em.length&&!go;a++)tryS([em[a]]);
  for(let a=0;a<em.length&&!go;a++)for(let b=a+1;b<em.length&&!go;b++)tryS([em[a],em[b]]);
  if(K-m>=3&&em.length<=45)for(let a=0;a<em.length&&!go;a++)for(let b=a+1;b<em.length&&!go;b++)for(let c=b+1;c<em.length&&!go;c++)tryS([em[a],em[b],em[c]])}
 extra=(did?"Squeezed out "+did+" slot"+(did>1?"s":"")+(big>1?" (up to "+big+" at once, where no single slot could go)":"")+". ":"")+(K>m?"Stuck: "+(K-m)+" spare slot"+(K-m>1?"s":"")+" left; removing any one, two or three of them makes two brackets equal. Move a dot, then squeeze again.":"");render()}
function solve(){const t=order(),k=K0();let lab,ul,ud,cnt,ok=false;
 function rec(i){if(i==n)return true;if(++cnt>150000)return false;const v=t.o[i],pl=i?lab[t.par[v]]:0,o=Math.floor(Math.random()*(k+1));
  for(let x=0;x<=k;x++){const l=(x+o)%(k+1);if(ul[l])continue;let d=0;if(i){d=Math.abs(l-pl);if(rule=="circle")d=Math.min(d,k+1-d);if(ud[d])continue;ud[d]=1}ul[l]=1;lab[v]=l;if(rec(i+1))return true;ul[l]=0;if(i)ud[d]=0}return false}
 for(let r=0;r<60&&!ok;r++){lab=[];ul={};ud={};cnt=0;ok=rec(0)}
 if(ok){pos=lab.slice();K=k;extra="One answer (there are usually many)."}else extra="The quick search gave up on this one.";render()}
function U(){return 940/K}
function render(){const S=$("line"),u=U(),X=s=>30+s*u,st=stats(pos,K),occ={};pos.forEach((p,v)=>occ[p]=v);S.replaceChildren();
 S.append(el("line",{x1:18,x2:982,y1:AX,y2:AX,class:"axis"}));
 for(const e of E){const a=Math.min(pos[e[0]],pos[e[1]]),b=Math.max(pos[e[0]],pos[e[1]]),l=len(e,pos,K),ok=st.c[l]==1,r=(b-a)*u/2,h=Math.min(215,Math.max(14,r*.85));
  S.append(el("path",{d:"M"+X(a)+","+AX+" A"+r+","+h+" 0 0 1 "+X(b)+","+AX,class:"arc "+(ok?"ok":"no")+(l!=b-a?" wrap":"")}));
  S.append(el("text",{x:(X(a)+X(b))/2,y:AX-h-5,class:"lab "+(ok?"ok":"no")},l))}
 const line=rule=="line";
 for(let s=0;s<=K;s++){if(K<=32||s%5==0)S.append(el("text",{x:X(s),y:AX+36,class:"tk"},s));
  if(occ[s]===undefined){S.append(el("circle",{cx:X(s),cy:AX,r:4,class:"hole"}));
   if(line&&K>m&&!drag){const safe=stats(cut(s),K-1).cl<=st.cl&&true,good=stats(cut(s),K-1).cl==0,q=el("text",{x:X(s),y:AX+60,class:"mk "+(good?"sq":"bad")},"x");q.onclick=()=>{pos=cut(s);K--;extra="";render()};S.append(q)}}}
 if(line&&K<60&&!drag)for(let g=0;g<=K+1;g++){const q=el("text",{x:X(g)-u/2,y:AX+60,class:"mk ins"},"+");q.onclick=()=>{pos=pos.map(p=>p>=g?p+1:p);K++;extra="";render()};S.append(q)}
 const R=Math.max(7,Math.min(15,u*.45));
 pos.forEach((p,v)=>{S.append(el("circle",{cx:X(p),cy:AX,r:R,class:"node"+(drag&&drag.v==v?" dr":"")}));S.append(el("text",{x:X(p),y:AX+4.5,class:"nl"},AB[v]))});
 const M=$("msg"),spare=K-K0();
 if(st.cl==0&&spare==0){M.className="ok";M.textContent=(line?"Graceful: no spare slots and every bracket from 1 to "+m+" appears exactly once.":"Every distance around the circle from 1 to "+m+" appears exactly once.")}
 else if(st.cl==0){M.className="";M.textContent="All brackets are different, but the line has "+spare+" spare slot"+(spare>1?"s":"")+". Squeeze: a green x removes an empty slot safely."}
 else{M.className="no";M.textContent=st.cl+" clash"+(st.cl>1?"es":"")+": red brackets share a number."+(spare>0?"  ("+spare+" spare slots)":"")}
 const Lg=$("ledger");Lg.replaceChildren();let top=m;for(const q in st.c)top=Math.max(top,+q);
 for(let l=1;l<=top;l++){const c=st.c[l]||0,sp=document.createElement("span");sp.className="ch"+(c==1?" ok":c>1?" no":"");sp.textContent=l+(c>1?" x"+c:"");Lg.append(sp)}
 $("note").textContent=extra||(line?"+ adds an empty slot (every bracket passing over it grows by 1). x removes an empty slot (every bracket passing over it shrinks by 1); green means no two brackets become equal.":"Circle rule: slots 0 to "+K+" are bent into a ring, and a bracket counts the shorter way round (dashed when that is the way round the back). There are "+(K+1)+" slots for "+n+" dots, so most slots stay empty.");
 tree(st)}
function tree(st){const T=$("tree"),t=order(),ch=[],y=[];T.replaceChildren();for(let i=0;i<n;i++)ch.push([]);for(const v of t.o)if(t.par[v]>=0)ch[t.par[v]].push(v);
 let lf=0;(function go(v){if(!ch[v].length){y[v]=lf++;return}let s=0;for(const w of ch[v]){go(w);s+=y[w]}y[v]=s/ch[v].length})(t.root);
 const md=Math.max.apply(null,t.dep)||1,H=Math.max(60,lf*30+20),px=v=>40+t.dep[v]*Math.min(110,900/md),py=v=>lf>1?25+y[v]*(H-50)/(lf-1):H/2;T.setAttribute("viewBox","0 0 1000 "+H);
 for(const e of E){const l=len(e,pos,K),ok=st.c[l]==1;T.append(el("line",{x1:px(e[0]),y1:py(e[0]),x2:px(e[1]),y2:py(e[1]),class:"te "+(ok?"ok":"no")}));
  T.append(el("text",{x:(px(e[0])+px(e[1]))/2,y:(py(e[0])+py(e[1]))/2-4,class:"lab "+(ok?"ok":"no"),"font-size":12},l))}
 for(let v=0;v<n;v++){T.append(el("circle",{cx:px(v),cy:py(v),r:10,class:"node"}));T.append(el("text",{x:px(v),y:py(v)+4.5,class:"nl"},AB[v]));T.append(el("text",{x:px(v)+13,y:py(v)+15,class:"tn"},pos[v]))}}
const S=$("line");function pt(ev){const r=S.getBoundingClientRect();return[(ev.clientX-r.left)*1000/r.width,(ev.clientY-r.top)*330/r.height]}
S.addEventListener("pointerdown",ev=>{const p=pt(ev),u=U();if(Math.abs(p[1]-AX)>28)return;let v=-1,bd=Math.max(18,u/2);pos.forEach((q,i)=>{const d=Math.abs(30+q*u-p[0]);if(d<bd){bd=d;v=i}});if(v<0)return;drag={v};orig=pos.slice();extra="";S.setPointerCapture(ev.pointerId);render();ev.preventDefault()});
S.addEventListener("pointermove",ev=>{if(!drag)return;const p=pt(ev),s=Math.max(0,Math.min(K,Math.round((p[0]-30)/U())));if(s==pos[drag.v])return;pos=orig.slice();const w=orig.indexOf(s);if(w>=0&&w!=drag.v)pos[w]=orig[drag.v];pos[drag.v]=s;render()});
const up=()=>{if(drag){drag=null;render()}};S.addEventListener("pointerup",up);S.addEventListener("pointercancel",up);
function fresh(){$("nv").textContent=$("n").value;$("legl").style.display=$("shape").value=="spider"?"":"none";mk();drop()}
$("shape").onchange=fresh;$("n").oninput=fresh;$("legs").onchange=fresh;$("rule").onchange=()=>{rule=$("rule").value;drop()};
$("bdrop").onclick=()=>{if($("shape").value=="rand")mk();drop()};$("bloose").onclick=loose;$("bsq").onclick=squeezeAll;$("bsolve").onclick=solve;
$("back").href=location.pathname.split("/play")[0];fresh();
</script></body></html>`; // END PLAY
Bun.serve({
  port: Number(Bun.env.PORT ?? 3000),
  idleTimeout: 0,
  async fetch(req) {
    if (!W || !V) return new Response("Not configured", { status: 503, headers: base });
    const url = new URL(req.url), parts = url.pathname.split("/").filter(Boolean);
    if (req.method === "POST" && url.pathname === "/in") {
      const auth = req.headers.get("authorization") ?? "";
      if (!same(auth, "Bearer " + W)) return nf();
      const now = Date.now();
      if (now - windowStart > 10000) { windowStart = now; windowCount = 0; }
      if (++windowCount > MAX_PER_10S) return new Response("Slow down", { status: 429, headers: base });
      const raw = (await req.text()).slice(0, 32000);
      let run = "run", text = raw;
      try { const j = JSON.parse(raw); run = String(j.run ?? "run"); text = String(j.text ?? ""); } catch {}
      const line = { t: now, run: run.slice(0, 80), text: text.slice(0, MAX_LEN) };
      lines.push(line); if (lines.length > MAX_LINES) lines.shift();
      const msg = "data: " + JSON.stringify(line) + "\n\n";
      for (const c of viewers) send(c, msg);
      return new Response("ok", { headers: base });
    }
    if (req.method === "GET" && parts[0] === "v" && same(parts[1] ?? "", V)) {
      if (parts.length === 2) return new Response(PAGE, { headers: { ...base, "Content-Type": "text/html; charset=utf-8", "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'" } });
      if (parts.length === 3 && parts[2] === "play") return new Response(PLAY, { headers: { ...base, "Content-Type": "text/html; charset=utf-8", "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'" } });
      if (parts.length === 3 && parts[2] === "stream") {
        if (viewers.size >= MAX_VIEWERS) return new Response("Busy", { status: 429, headers: base });
        let me: ReadableStreamDefaultController<Uint8Array>, beat: ReturnType<typeof setInterval>;
        const stream = new ReadableStream<Uint8Array>({
          start(c) { me = c; viewers.add(c); for (const l of lines) send(c, "data: " + JSON.stringify(l) + "\n\n"); beat = setInterval(() => send(c, ": keep\n\n"), 20000); },
          cancel() { viewers.delete(me); clearInterval(beat); },
        });
        return new Response(stream, { headers: { ...base, "Content-Type": "text/event-stream", "X-Accel-Buffering": "no" } });
      }
    }
    return nf();
  },
});
