// Playground: one static page, no data, no secrets. Source: play.html (wrapped by build_play.py).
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
.node{fill:#3b82c4;stroke:Canvas;stroke-width:2;cursor:grab}.node.cl{stroke:#c0392b;stroke-width:3.5}.node.dr{fill:#c98a00}.nl{font:600 13px system-ui;text-anchor:middle;fill:#fff;pointer-events:none}
.mk{font:600 15px ui-monospace,monospace;text-anchor:middle;cursor:pointer}.mk.sq{fill:#2e9e68}.mk.bad{fill:#d0453a;opacity:.6}.mk.ins{fill:currentColor;opacity:.4}
.te{stroke-width:2.4}.te.ok{stroke:#2e9e68}.te.no{stroke:#d0453a}.tn{font:12px ui-monospace,monospace;fill:currentColor;opacity:.8}
#msg{font:600 14px system-ui;margin:6px 0;min-height:20px}#msg.ok{color:#2e9e68}#msg.no{color:#d0453a}
.node.hit{fill:#d0453a}.ghost{fill:none;stroke:#c98a00;stroke-width:2.5;stroke-dasharray:5 4}.ch{display:inline-block;font:12px ui-monospace,monospace;border:1px solid color-mix(in srgb,CanvasText 30%,transparent);border-radius:9px;padding:0 7px;margin:2px 3px 0 0;opacity:.55}.ch.ok{border-color:#2e9e68;color:#2e9e68;opacity:1}.ch.no{border-color:#d0453a;color:#fff;background:#d0453a;opacity:1}.rd{color:#d0453a}#rlog{font:12px ui-monospace,monospace;white-space:pre-wrap;max-height:240px;overflow:auto;margin:4px 0}#rnote{width:100%;box-sizing:border-box;font:13px system-ui;margin-bottom:6px}</style></head><body>
<h1>Tree on the floor</h1>
<div class="sub">A tree dropped onto a line. Each edge becomes a bracket whose number is the distance between its two ends. Drag a dot to another slot (dropping on a taken slot swaps; dropping on the gap between two slots inserts it there, and the slot it left closes; dragging past either end of the line opens a new slot there). The tree is graceful when the line has no spare slots and every bracket has a different number.</div>
<div class="ctl"><label>Tree <select id="shape"><option value="rand">random</option><option value="path">path</option><option value="star">star</option><option value="spider">spider</option><option value="cat">caterpillar</option><option value="bin">binary</option></select></label>
<label>dots <input type="range" id="n" min="4" max="16" value="9"> <span id="nv">9</span></label>
<label id="legl">legs <input type="number" id="legs" min="2" max="8" value="3" style="width:44px"></label>
<label>Rule <select id="rule"><option value="line">distance on a line (graceful)</option><option value="circle">distance around a circle</option></select></label></div>
<div class="ctl"><button id="bdrop">Drop it again</button><button id="bloose">Stretch: lay it out loose</button><button id="bsq">Squeeze out spare slots</button><button id="bsolve">Show one answer</button><label><input type="checkbox" id="lock"> Lock the brackets and swivel</label><label><input type="checkbox" id="flipm"> Flip a stretch</label><button id="bcopy">Copy link to this position</button><button id="brec"><span class="rd">●</span><span> Record</span></button></div>
<div id="msg"></div>
<div class="box"><div class="cap">On the floor: drag the dots</div><svg id="line" viewBox="0 0 1000 330"></svg></div>
<div class="box"><div class="cap">Bracket numbers in use</div><div id="ledger"></div></div>
<div class="box" id="recbox" hidden><div class="cap">Recording: every decision with its timing, and the line after it (letters in slot order, a dot for an empty slot). Nothing leaves this page until you copy it.</div><pre id="rlog"></pre><textarea id="rnote" rows="2" placeholder="Think out loud: click here, turn on dictation, and keep playing. Whatever is in this box goes into the log just before your next move (or press Enter)."></textarea><button id="rcopy">Copy log</button> <button id="rclear">Clear</button></div>
<div class="box"><div class="cap">The same tree as an object (letters match; small numbers are the slots)</div><svg id="tree"></svg></div>
<div class="sub" id="note"></div>
<script>
const NS="http://www.w3.org/2000/svg",$=i=>document.getElementById(i),AX=250,AB="ABCDEFGHIJKLMNOP";
let n=9,m=8,E=[],pos=[],K=8,rule="line",drag=null,orig=null,extra="",lock=false,anim=null,ghost=null,fsel=-1;
let rec=[],recOn=false,rn=0,t0=0,tl=0,ns=0;const NL=String.fromCharCode(10);
function href(){return location.origin+location.pathname+enc()}
function snap(){const by={};pos.forEach((p,v)=>{by[p]=(by[p]||"")+AB[v]});let s="";for(let i=0;i<=K;i++)s+=by[i]?(by[i].length>1?"("+by[i]+")":by[i]):".";const st=stats(pos,K);return s+"   ["+E.map(e=>AB[e[0]]+AB[e[1]]+"="+len(e,pos,K)).join(" ")+"]   "+(st.cl?st.cl+" clash"+(st.cl>1?"es":""):"all different")+", "+(K-K0())+" spare"}
function showLog(){$("rlog").textContent=rec.join(NL);$("rlog").scrollTop=1e6}
function sec(x){return (x/1000).toFixed(1)+"s"}
function note(){const T=$("rnote"),v=T.value.split(NL).join(" ").trim();if(!recOn||!v)return;const now=performance.now();rec.push("   note: "+v+"   [started +"+sec((ns||now)-t0)+", ended +"+sec(now-t0)+"]");T.value="";ns=0;showLog()}
function log(t){if(!recOn)return;note();const now=performance.now();rn++;rec.push(rn+". "+t+"   [+"+sec(now-t0)+", "+sec(now-tl)+" after the last]"+NL+"     "+snap());tl=now;showLog()}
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
function nb(){const a=[];for(let i=0;i<n;i++)a.push([]);for(const e of E){a[e[0]].push(e[1]);a[e[1]].push(e[0])}return a}
function flip(v,w){const a=nb(),c={},stk=[v];c[v]=1;while(stk.length){const x=stk.pop();for(const y of a[x])if(!c[y]&&!(x==v&&y==w)){c[y]=1;stk.push(y)}}
 const from=pos.slice(),to=pos.map((p,i)=>c[i]?2*pos[w]-p:p),all=from.concat(to),lo=Math.min.apply(null,all);
 anim={c,pw:pos[w]-lo,from:from.map(p=>p-lo),t0:performance.now(),K:Math.max.apply(null,all)-lo};pos=to.map(p=>p-lo);extra="";const cr=[];for(let i=0;i<n;i++)if(c[i]&&i!=v)cr.push(AB[i]);anim.tx="swivel "+AB[v]+" over "+AB[w]+(cr.length?" (carrying "+cr.join("")+")":"");requestAnimationFrame(step)}
function step(){if(!anim)return;if(performance.now()-anim.t0<420){render();requestAnimationFrame(step)}else{const tx=anim.tx;anim=null;const lo=Math.min.apply(null,pos);pos=pos.map(p=>p-lo);K=Math.max(m,Math.max.apply(null,pos));log(tx);render()}}
function render(){const S=$("line"),Kd=anim?anim.K:K,u=940/Kd,X=s=>30+s*u,st=stats(pos,K),occ={};pos.forEach((p,v)=>occ[p]=v);S.replaceChildren();
 S.append(el("line",{x1:18,x2:982,y1:AX,y2:AX,class:"axis"}));
 let ez=0;if(anim){ez=Math.min(1,(performance.now()-anim.t0)/420);ez=ez*ez*(3-2*ez)}
 const P=v=>{if(anim&&anim.c[v]){const d=anim.from[v]-anim.pw,th=Math.PI*ez;return[X(anim.pw+d*Math.cos(th)),AX-Math.min(225,Math.abs(d)*u*.45)*Math.sin(th)]}return[pos[v]<0?11:pos[v]>Kd?989:X(pos[v]),AX]};
 for(const e of E){const A=P(e[0]),B=P(e[1]),l=len(e,pos,K),ok=st.c[l]==1;
  if(A[1]==AX&&B[1]==AX){const a=Math.min(A[0],B[0]),b=Math.max(A[0],B[0]),r=(b-a)/2,h=Math.min(215,Math.max(14,r*.85));
   S.append(el("path",{d:"M"+a+","+AX+" A"+r+","+h+" 0 0 1 "+b+","+AX,class:"arc "+(ok?"ok":"no")+(l!=Math.abs(pos[e[0]]-pos[e[1]])?" wrap":"")}));
   S.append(el("text",{x:(a+b)/2,y:AX-h-5,class:"lab "+(ok?"ok":"no")},l))}
  else{S.append(el("line",{x1:A[0],y1:A[1],x2:B[0],y2:B[1],class:"arc "+(ok?"ok":"no")}));S.append(el("text",{x:(A[0]+B[0])/2,y:(A[1]+B[1])/2-7,class:"lab "+(ok?"ok":"no")},l))}}
 const line=rule=="line";
 for(let s=0;s<=Kd;s++){if(Kd<=32||s%5==0)S.append(el("text",{x:X(s),y:AX+36,class:"tk"},s));
  if(occ[s]===undefined){S.append(el("circle",{cx:X(s),cy:AX,r:4,class:"hole"}));
   if(line&&K>m&&!drag&&!lock&&!anim){const safe=stats(cut(s),K-1).cl<=st.cl&&true,good=stats(cut(s),K-1).cl==0,q=el("text",{x:X(s),y:AX+60,class:"mk "+(good?"sq":"bad")},"x");q.onclick=()=>{pos=cut(s);K--;extra="";log("remove empty slot "+s);render()};S.append(q)}}}
 if(line&&K<60&&!drag&&!lock&&!anim)for(let g=0;g<=K+1;g++){const q=el("text",{x:X(g)-u/2,y:AX+60,class:"mk ins"},"+");q.onclick=()=>{pos=pos.map(p=>p>=g?p+1:p);K++;extra="";log("add an empty slot at "+g);render()};S.append(q)}
 const R=Math.max(7,Math.min(15,u*.45));
 const seen={};let coll=0;
 const cd={};for(const e of E)if(st.c[len(e,pos,K)]>1){cd[e[0]]=1;cd[e[1]]=1}pos.forEach((p,v)=>{const q=P(v);let k=0;if(!anim){k=seen[p]||0;seen[p]=k+1;if(k)coll++}const cy=q[1]-k*R*1.8;S.append(el("circle",{cx:q[0],cy:cy,r:R,class:"node"+((drag&&drag.v==v)||fsel==v?" dr":"")+(cd[v]?" cl":"")+(k?" hit":"")}));S.append(el("text",{x:q[0],y:cy+4.5,class:"nl"},AB[v]))});
 if(ghost)S.append(el("circle",{cx:Math.max(8,Math.min(992,X(ghost.s))),cy:AX,r:R,class:"ghost"}));
 const M=$("msg"),spare=K-K0();
 if(coll){M.className="no";M.textContent=coll+" dot"+(coll>1?"s":"")+" landed on a taken slot (stacked, red). Swivel something out of the way."}
 else if(lock&&st.cl==0&&spare>0){M.className="";M.textContent="Brackets locked and all different. Fold it: swivel dots until the whole tree fits in slots 0 to "+m+" ("+spare+" too wide now)."}
 else if(st.cl==0&&spare==0){M.className="ok";M.textContent=(line?"Graceful: no spare slots and every bracket from 1 to "+m+" appears exactly once.":"Every distance around the circle from 1 to "+m+" appears exactly once.")}
 else if(st.cl==0){M.className="";M.textContent="All brackets are different, but the line has "+spare+" spare slot"+(spare>1?"s":"")+". Squeeze: a green x removes an empty slot safely."}
 else{M.className="no";M.textContent=st.cl+" clash"+(st.cl>1?"es":"")+": red brackets share a number."+(spare>0?"  ("+spare+" spare slots)":"")}
 const Lg=$("ledger");Lg.replaceChildren();let top=m;for(const q in st.c)top=Math.max(top,+q);
 for(let l=1;l<=top;l++){const c=st.c[l]||0,sp=document.createElement("span");sp.className="ch"+(c==1?" ok":c>1?" no":"");sp.textContent=l+(c>1?" x"+c:"");Lg.append(sp)}
 $("note").textContent=extra||(lock?"Lock mode: every bracket keeps its number. Drag a dot across one of its neighbours and let go: it swivels over that neighbour, carrying everything attached behind it. The dashed ring shows where it will land.":line?"+ adds an empty slot (every bracket passing over it grows by 1). x removes an empty slot (every bracket passing over it shrinks by 1); green means no two brackets become equal.":"Circle rule: slots 0 to "+K+" are bent into a ring, and a bracket counts the shorter way round (dashed when that is the way round the back). There are "+(K+1)+" slots for "+n+" dots, so most slots stay empty.");
 if(!anim&&!drag&&ready)try{history.replaceState(null,"",enc())}catch(x){}
 tree(st)}
function tree(st){const T=$("tree"),t=order(),ch=[],y=[];T.replaceChildren();for(let i=0;i<n;i++)ch.push([]);for(const v of t.o)if(t.par[v]>=0)ch[t.par[v]].push(v);
 let lf=0;(function go(v){if(!ch[v].length){y[v]=lf++;return}let s=0;for(const w of ch[v]){go(w);s+=y[w]}y[v]=s/ch[v].length})(t.root);
 const md=Math.max.apply(null,t.dep)||1,H=Math.max(60,lf*30+20),px=v=>40+t.dep[v]*Math.min(110,900/md),py=v=>lf>1?25+y[v]*(H-50)/(lf-1):H/2;T.setAttribute("viewBox","0 0 1000 "+H);
 for(const e of E){const l=len(e,pos,K),ok=st.c[l]==1;T.append(el("line",{x1:px(e[0]),y1:py(e[0]),x2:px(e[1]),y2:py(e[1]),class:"te "+(ok?"ok":"no")}));
  T.append(el("text",{x:(px(e[0])+px(e[1]))/2,y:(py(e[0])+py(e[1]))/2-4,class:"lab "+(ok?"ok":"no"),"font-size":12},l))}
 for(let v=0;v<n;v++){T.append(el("circle",{cx:px(v),cy:py(v),r:10,class:"node"}));T.append(el("text",{x:px(v),y:py(v)+4.5,class:"nl"},AB[v]));T.append(el("text",{x:px(v)+13,y:py(v)+15,class:"tn"},pos[v]))}}
const S=$("line");function pt(ev){const r=S.getBoundingClientRect();return[(ev.clientX-r.left)*1000/r.width,(ev.clientY-r.top)*330/r.height]}
S.addEventListener("pointerdown",ev=>{if(anim)return;const p=pt(ev),u=U();let v=-1,bd=30;const sn={},RR=Math.max(7,Math.min(15,u*.45));pos.forEach((q,i)=>{const k=sn[q]||0;sn[q]=k+1;const d=Math.hypot(30+q*u-p[0],AX-k*RR*1.8-p[1]);if(d<bd){bd=d;v=i}});if(v<0)return;if($("flipm").checked){ev.preventDefault();if(fsel<0||fsel==v){fsel=fsel==v?-1:v;extra=fsel<0?"":"Flip: now click the dot at the other end of the stretch. Everything from "+AB[v]+" to that dot turns around.";render();return}const lo=Math.min(pos[fsel],pos[v]),hi=Math.max(pos[fsel],pos[v]),a=fsel;pos=pos.map(q=>q>=lo&&q<=hi?lo+hi-q:q);fsel=-1;extra="Flipped slots "+lo+" to "+hi+". Brackets wholly inside the stretch kept their numbers.";log("flip the stretch from "+AB[a]+" to "+AB[v]+" (slots "+lo+" to "+hi+")");render();return}if(lock){drag={v,lock:1};ghost=null;S.setPointerCapture(ev.pointerId);render();ev.preventDefault();return}drag={v};orig=pos.slice();extra="";S.setPointerCapture(ev.pointerId);render();ev.preventDefault()});
S.addEventListener("pointermove",ev=>{if(!drag)return;if(drag.lock){const x=(pt(ev)[0]-30)/U(),v=drag.v;let best=Math.abs(x-pos[v]),g=null;for(const w of nb()[v]){const c=2*pos[w]-pos[v],d=Math.abs(x-c);if(d<best){best=d;g={s:c,w}}}ghost=g;render();return}const p=pt(ev),sf=(p[0]-30)/U(),ext=rule!="line"||K>=60?0:p[0]<14?-1:p[0]>986?1:0,s=ext<0?-1:ext>0?K+1:Math.max(0,Math.min(K,Math.round(sf)));if(!drag.tr)drag.tr=[];if(drag.tr[drag.tr.length-1]!==s)drag.tr.push(s);const fr=sf-Math.floor(sf),gi=Math.floor(sf)+1;if(rule=="line"&&!ext&&sf>0&&sf<K&&fr>0.3&&fr<0.7){if(drag.key==="g"+gi)return;drag.key="g"+gi;const a=orig[drag.v];drag.ext=0;if(gi==a||gi==a+1){drag.ins=null;pos=orig.slice()}else{const g2=gi>a?gi-1:gi;pos=orig.map(q=>{const c=q>a?q-1:q;return c>=g2?c+1:c});pos[drag.v]=g2;drag.ins={g:gi,a:orig.indexOf(gi-1),b:orig.indexOf(gi)}}render();return}drag.ins=null;if(drag.key==="s"+s)return;drag.key="s"+s;drag.ext=ext;pos=orig.slice();const w=orig.indexOf(s);if(w>=0&&w!=drag.v)pos[w]=orig[drag.v];pos[drag.v]=s;render()});
const up=()=>{if(drag){const d=drag,g=ghost;drag=null;ghost=null;if(d.lock&&g)flip(d.v,g.w);else{const a=orig[d.v],sw=orig.indexOf(pos[d.v]);let tx="";if(d.ext){if(d.ext<0)pos=pos.map(p=>p+1);K++;extra="Opened a new slot at the "+(d.ext<0?"left":"right")+" end.";tx="drag "+AB[d.v]+" from slot "+a+" past the "+(d.ext<0?"left":"right")+" end (new slot opened)"}else if(d.ins)tx="insert "+AB[d.v]+" (slot "+a+") between "+(d.ins.a>=0?AB[d.ins.a]:"empty slot "+(d.ins.g-1))+" and "+(d.ins.b>=0?AB[d.ins.b]:"empty slot "+d.ins.g)+" (the slot it left closes)";else if(pos[d.v]!=a)tx=sw>=0&&sw!=d.v?"swap "+AB[d.v]+" (slot "+a+") with "+AB[sw]+" (slot "+pos[d.v]+")":"move "+AB[d.v]+" from slot "+a+" to empty slot "+pos[d.v];const tr=(d.tr||[]).slice(0,-1).filter(x=>x!=a&&x>=0&&x<=K);if(tx&&tr.length)tx+=" (hovered over slot"+(tr.length>1?"s ":" ")+tr.join(", ")+" first)";if(!tx&&(d.tr||[]).some(x=>x!=a))tx="picked up "+AB[d.v]+", hovered over slot"+(d.tr.filter(x=>x!=a).length>1?"s ":" ")+d.tr.filter(x=>x!=a).join(", ")+", put it back";if(tx&&rule=="line"){const lo=Math.min.apply(null,pos),k2=Math.max(m,Math.max.apply(null,pos)-lo);if(lo>0||k2<K){tx+=" (empty end slots dropped)";pos=pos.map(p=>p-lo);K=k2}}if(tx)log(tx);render()}}};S.addEventListener("pointerup",up);S.addEventListener("pointercancel",up);
let ready=false;
function enc(){return "#e="+E.map(e=>e[0]+"-"+e[1]).join(".")+"&p="+pos.join(".")+"&k="+K+(rule=="circle"?"&r=c":"")+(lock?"&l=1":"")}
function load(){const h={};for(const kv of location.hash.slice(1).split("&")){const i=kv.indexOf("=");if(i>0)h[kv.slice(0,i)]=kv.slice(i+1)}if(!h.e||!h.p)return false;
 const ok=x=>Number.isInteger(x)&&x>=0,p=h.p.split(".").map(Number),e=h.e.split(".").map(q=>q.split("-").map(Number)),N=p.length,k=Math.max(+h.k||0,Math.max.apply(null,p));
 if(N<2||N>16||e.length!=N-1||!p.every(x=>ok(x)&&x<=400)||!e.every(q=>q.length==2&&ok(q[0])&&ok(q[1])&&q[0]<N&&q[1]<N&&q[0]!=q[1]))return false;
 const a=[],sn={0:1},st=[0];let c=1;for(let i=0;i<N;i++)a.push([]);for(const q of e){a[q[0]].push(q[1]);a[q[1]].push(q[0])}while(st.length)for(const y of a[st.pop()])if(!sn[y]){sn[y]=1;c++;st.push(y)}if(c!=N)return false;
 n=N;m=N-1;E=e;pos=p;K=Math.max(k,m);rule=h.r=="c"?"circle":"line";lock=h.l=="1"&&rule=="line";$("rule").value=rule;$("lock").checked=lock;$("n").value=Math.max(4,n);$("nv").textContent=n;$("legl").style.display=$("shape").value=="spider"?"":"none";extra="Loaded this position from the link.";log("loaded a link: "+href());render();return true}
function fresh(){$("nv").textContent=$("n").value;$("legl").style.display=$("shape").value=="spider"?"":"none";mk();drop()}
const fr=()=>{fresh();log("new tree ("+$("shape").value+", "+n+" dots): "+E.map(e=>AB[e[0]]+"-"+AB[e[1]]).join(" "))};$("shape").onchange=fr;$("n").oninput=fr;$("legs").onchange=fr;$("rule").onchange=()=>{rule=$("rule").value;if(rule=="circle"){lock=false;$("lock").checked=false}drop();log("rule: "+rule)};$("flipm").onchange=()=>{fsel=-1;extra=$("flipm").checked?"Flip mode: click the two dots at the ends of a stretch and the whole stretch turns around. Brackets inside it keep their numbers; only brackets crossing its ends change.":"";log("flip mode: "+($("flipm").checked?"ON":"OFF"));render()};$("lock").onchange=()=>{lock=$("lock").checked;if(lock&&rule!="line"){rule="line";$("rule").value="line";K=Math.max(m,Math.max.apply(null,pos))}log("lock the brackets: "+(lock?"ON":"OFF"));render()};
$("bdrop").onclick=()=>{if($("shape").value=="rand")mk();drop();log("Drop it again: "+E.map(e=>AB[e[0]]+"-"+AB[e[1]]).join(" "))};$("bloose").onclick=()=>{loose();log("Stretch: lay it out loose")};$("bsq").onclick=()=>{squeezeAll();log("Squeeze out spare slots")};$("bsolve").onclick=()=>{solve();log("Show one answer")};
$("brec").onclick=()=>{const B=$("brec").lastChild;if(!recOn){recOn=true;rn=0;if(rec.length)rec.push("");rec.push("start: "+href(),"tree: "+E.map(e=>AB[e[0]]+"-"+AB[e[1]]).join(" ")+(lock?"   (brackets locked)":""),"0. start"+NL+"     "+snap());t0=tl=performance.now();ns=0;$("recbox").hidden=false;B.textContent=" Stop recording"}else{note();rec.push("end: "+href()+"   [+"+sec(performance.now()-t0)+"]");recOn=false;B.textContent=" Record"}showLog()};
$("rnote").oninput=()=>{if(!ns)ns=performance.now()};$("rnote").onkeydown=ev=>{if(ev.key=="Enter"&&!ev.shiftKey){ev.preventDefault();note()}};
$("rclear").onclick=()=>{rec=[];showLog();if(!recOn)$("recbox").hidden=true};
$("rcopy").onclick=()=>{const t=rec.join(NL);try{navigator.clipboard.writeText(t).then(()=>{$("rcopy").textContent="Copied"},()=>{$("rcopy").textContent="Select the text and copy"})}catch(x){$("rcopy").textContent="Select the text and copy"}setTimeout(()=>{$("rcopy").textContent="Copy log"},1500)};
$("bcopy").onclick=()=>{const done=t=>{extra=t;render()};try{navigator.clipboard.writeText(location.href).then(()=>done("Link copied. It holds the tree and where every dot is."),()=>done("Could not copy; the link is in the address bar."))}catch(x){done("Could not copy; the link is in the address bar.")}};
window.addEventListener("hashchange",()=>{if(location.hash!=enc())load()});
ready=true;if(!load())fresh();
</script></body></html>`;
const H = { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer", "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'" };
Bun.serve({ port: Number(Bun.env.PORT ?? 3000), fetch(req) { return new URL(req.url).pathname === "/" && req.method === "GET" ? new Response(PLAY, { headers: H }) : new Response("Not found", { status: 404 }); } });
