// Progress relay: a running search POSTs short progress lines here; one private page shows them live.
// Nothing is stored on disk. Two secrets, both set as service variables, never in the code:
//   WRITE_TOKEN  required (as "Authorization: Bearer ...") to post a line
//   VIEW_TOKEN   part of the viewing address; anyone without it gets 404
// A line may be plain text, or JSON {msg, done, total, end?, keep? (card stays visible when quiet, until an end), state?:"working"|"done"|"waiting" (badge beside the title; "done" stays visible, unlike end), cum?:[counts per colour], legend?:[names], edges:[[u,v,colour?],...], panels?:[{t:title, edges, chips?:[[text,"ok"|"no"|""],...], c?:chips caption, n?:note}]} to draw the current tree, a progress bar, and several small drawings side by side. colour: 0 plain, 1 red highlight, 2.. one colour per group (e.g. per spider leg).
// Every other path answers 404. Lines are text only, capped in size and number.
const W = Bun.env.WRITE_TOKEN ?? "", V = Bun.env.VIEW_TOKEN ?? "";
// A second writer (another session) holds its own token; only its SHA-256 is kept here, so the token is in neither the code nor the variables.
const W2 = "e168723c3ec75ca1c830035fbcaf43e26b831aacb101f851b152b0a78bf8cf05";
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
.name{font:600 13px system-ui}.now{font-size:15px;margin:4px 0;overflow-wrap:anywhere;white-space:pre-wrap}.pn{display:flex;flex-wrap:wrap;gap:10px 14px;margin:6px 0}.pn>div{flex:1 1 280px;max-width:440px;border:1px solid color-mix(in srgb,CanvasText 15%,transparent);border-radius:6px;padding:6px 8px}.pn.sm{gap:6px;flex-wrap:nowrap}.pn.sm>div{flex:1 1 0;min-width:0;padding:3px 5px;cursor:pointer}.pn.sm>div.big{flex:0 0 440px}.pn.sm>div:not(.big) .pcn{display:none}.pn.sm>div:not(.big) .ch{font-size:9px;padding:0 3px}.pt{font:600 12px system-ui}.pc{font:11px system-ui;opacity:.85;margin-top:2px}.ch{display:inline-block;font:11px ui-monospace,monospace;border:1px solid color-mix(in srgb,CanvasText 30%,transparent);border-radius:9px;padding:0 6px;margin:2px 3px 0 0}.ch.ok{border-color:#2e9e68;color:#2e9e68}.ch.no{border-color:#d0453a;color:#d0453a;text-decoration:line-through}.age{font:11px system-ui;opacity:.6}
.bar{height:8px;border-radius:4px;background:color-mix(in srgb,CanvasText 15%,transparent);overflow:hidden;margin:6px 0}.bar{display:flex}.bar[hidden]{display:none}.st{font:600 11px system-ui;border-radius:9px;padding:1px 8px;margin-left:8px;color:#fff;vertical-align:1px}.st.w{background:#3b82c4;animation:pu 1.4s ease-in-out infinite}.st.d{background:#1f7a4d}.st.q{background:#888}@keyframes pu{50%{opacity:.45}}.bar div{height:100%;width:0;background:#3b82c4;flex:none}.lg{font:11px system-ui;opacity:.8}.lg i{display:inline-block;width:9px;height:9px;border-radius:2px;margin:0 4px 0 10px}svg{width:100%;max-width:600px;height:auto}
#log{margin-top:14px;max-height:50vh;overflow:auto;border-top:1px solid color-mix(in srgb,CanvasText 25%,transparent);padding-top:8px}
.hf .run.fin{display:none}#t{font:12px system-ui;display:block;margin:0 0 8px;cursor:pointer}
#log div{white-space:pre-wrap;overflow-wrap:anywhere;opacity:.85}</style></head><body>
<h1>Progress</h1><div id="s">Connecting…</div><label id="t"><input type="checkbox" id="hf" checked> Hide finished runs <span id="fc"></span></label><div id="runs"></div><div id="log"></div>
<script>
const BG=new Set(),runs=new Map(),R=document.getElementById("runs"),L=document.getElementById("log"),S=document.getElementById("s");let n=0;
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
  r.pn.replaceChildren();r.pn.className="pn"+(j.small?" sm":"");const rk=d.run;let pi=0;if(Array.isArray(j.panels))for(const q of j.panels.slice(0,24)){if(!q||typeof q!="object")continue;const d=document.createElement("div"),key=rk+"|"+pi++;if(j.small){if(BG.has(key))d.classList.add("big");d.onclick=()=>{BG.has(key)?BG.delete(key):BG.add(key);d.classList.toggle("big")}}const h=document.createElement("div");h.className="pt";h.textContent=String(q.t??"");d.append(h);
   if(Array.isArray(q.edges)){const s=document.createElementNS("http://www.w3.org/2000/svg","svg");s.setAttribute("viewBox","0 0 600 172");draw(s,q.edges);d.append(s)}
   if(Array.isArray(q.chips)){const w=document.createElement("div");w.className="pc";if(q.c)w.append(document.createTextNode(String(q.c)+" "));for(const z of q.chips.slice(0,40)){const sp=document.createElement("span");sp.className="ch"+(z[1]=="ok"?" ok":z[1]=="no"?" no":"");sp.textContent=String(Array.isArray(z)?z[0]:z);w.append(sp)}d.append(w)}
   if(q.n){const w=document.createElement("div");w.className="pc pcn";w.textContent=String(q.n);d.append(w)}r.pn.append(d)}
  const E={built:["Built (complete)","#1f7a4d"],done:["Check complete","#1f7a4d"],cap:["Stopped at the time cap, not decided","#c98a00"],stranded:["Exhausted: no build exists","#c0392b"],ended:["Run ended","#888"]}[j.end];
  if(!r.cum)r.f.style.background=E?E[1]:"#3b82c4";if(E)text=E[0]+(text?".  "+text:"")}
 else if(text=="finished")text="Run ended";
 r.end=!!(j&&j.end)||text=="Run ended";r.keep=!!(j&&j.keep)&&!r.end;r.state=j&&j.state?String(j.state):"";r.c.textContent=text;r.t=d.t;const x=document.createElement("div");x.textContent=new Date(d.t).toLocaleTimeString()+"  "+d.run+"  "+text;L.prepend(x);while(L.children.length>300)L.lastChild.remove()}
function tick(){let fc=0;for(const r of runs.values()){const s=Math.round((Date.now()-r.t)/1000);const fin=r.end||(!r.keep&&s>1800);r.b.classList.toggle("fin",fin);const dn=r.end||r.state=="done",wk=!dn&&r.state!="waiting"&&(r.state=="working"?s<900:s<120);r.st.className="st "+(dn?"d":wk?"w":"q");r.st.textContent=dn?"\u2713 Done":wk?"\u25cf Working":r.state=="waiting"?"Waiting":"Quiet "+(s<120?s+" s":Math.round(s/60)+" min");if(fin)fc++;r.e.textContent=s<3?"updating now":s<120?s+" s ago":Math.round(s/60)+" min ago"}document.getElementById("fc").textContent=fc?"("+fc+" hidden or finished)":""}
const HF=document.getElementById("hf");HF.onchange=()=>R.classList.toggle("hf",HF.checked);R.classList.add("hf");
setInterval(tick,1000);
const es=new EventSource(location.pathname.replace(/\\/$/,"")+"/stream");
es.onopen=()=>S.textContent="Connected. Lines appear as the search posts them.";
es.onmessage=e=>{try{add(JSON.parse(e.data));tick()}catch{}};
es.onerror=()=>S.textContent="Connection lost. Retrying…";
</script></body></html>`;
Bun.serve({
  port: Number(Bun.env.PORT ?? 3000),
  idleTimeout: 0,
  async fetch(req) {
    if (!W || !V) return new Response("Not configured", { status: 503, headers: base });
    const url = new URL(req.url), parts = url.pathname.split("/").filter(Boolean);
    if (req.method === "POST" && url.pathname === "/in") {
      const auth = req.headers.get("authorization") ?? "";
      if (!same(auth, "Bearer " + W) && !(auth.startsWith("Bearer ") && same(new Bun.CryptoHasher("sha256").update(auth.slice(7)).digest("hex"), W2))) return nf();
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
