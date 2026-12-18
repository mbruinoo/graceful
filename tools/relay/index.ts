// Progress relay: a running search POSTs short progress lines here; one private page shows them live.
// Nothing is stored on disk. Two secrets, both set as service variables, never in the code:
//   WRITE_TOKEN  required (as "Authorization: Bearer ...") to post a line
//   VIEW_TOKEN   part of the viewing address; anyone without it gets 404
// A line may be plain text, or JSON {msg, done, total, end?, keep? (card stays visible when quiet, until an end), cum?:[counts per colour], legend?:[names], edges:[[u,v,highlight?],...]} to draw the current tree and a progress bar.
// Every other path answers 404. Lines are text only, capped in size and number.
const W = Bun.env.WRITE_TOKEN ?? "", V = Bun.env.VIEW_TOKEN ?? "";
const MAX_LINES = 400, MAX_LEN = 3000, MAX_VIEWERS = 6, MAX_PER_10S = 200;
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
.name{font:600 13px system-ui}.now{font-size:15px;margin:4px 0;overflow-wrap:anywhere}.age{font:11px system-ui;opacity:.6}
.bar{height:8px;border-radius:4px;background:color-mix(in srgb,CanvasText 15%,transparent);overflow:hidden;margin:6px 0}.bar{display:flex}.bar div{height:100%;width:0;background:#3b82c4;flex:none}.lg{font:11px system-ui;opacity:.8}.lg i{display:inline-block;width:9px;height:9px;border-radius:2px;margin:0 4px 0 10px}svg{width:100%;max-width:600px;height:auto}
#log{margin-top:14px;max-height:50vh;overflow:auto;border-top:1px solid color-mix(in srgb,CanvasText 25%,transparent);padding-top:8px}
.hf .run.fin{display:none}#t{font:12px system-ui;display:block;margin:0 0 8px;cursor:pointer}
#log div{white-space:pre-wrap;overflow-wrap:anywhere;opacity:.85}</style></head><body>
<h1>Progress</h1><div id="s">Connecting…</div><label id="t"><input type="checkbox" id="hf" checked> Hide finished runs <span id="fc"></span></label><div id="runs"></div><div id="log"></div>
<script>
const runs=new Map(),R=document.getElementById("runs"),L=document.getElementById("log"),S=document.getElementById("s");let n=0;
function draw(svg,e){while(svg.firstChild)svg.firstChild.remove();if(!Array.isArray(e)||!e.length)return;const NS="http://www.w3.org/2000/svg";let mx=1;
 for(const q of e){if(!Array.isArray(q))return;mx=Math.max(mx,+q[0]||0,+q[1]||0)}const W=600,p=14,u=(W-2*p)/mx,y=150;
 for(const q of e){const a=Math.min(+q[0],+q[1]),b=Math.max(+q[0],+q[1]);if(!(b>a))continue;const r=(b-a)*u/2,h=Math.min(140,r*.9);const t=document.createElementNS(NS,"path");
  t.setAttribute("d","M"+(p+a*u)+","+y+" A"+r+","+h+" 0 0 1 "+(p+b*u)+","+y);t.setAttribute("fill","none");t.setAttribute("stroke",q[2]?"#d00000":"currentColor");t.setAttribute("stroke-width",q[2]?"2.2":"1.2");t.setAttribute("opacity",q[2]?"1":".7");svg.append(t)}
 const l=document.createElementNS(NS,"line");l.setAttribute("x1",p);l.setAttribute("x2",W-p);l.setAttribute("y1",y);l.setAttribute("y2",y);l.setAttribute("stroke","currentColor");l.setAttribute("opacity",".4");svg.append(l)}
function add(d){n++;let r=runs.get(d.run);if(!r){const b=document.createElement("div");b.className="run";const a=document.createElement("div");a.className="name";a.textContent=d.run;
 const c=document.createElement("div");c.className="now";const g=document.createElement("div");g.className="bar";const f=document.createElement("div");g.append(f);g.hidden=true;
 const v=document.createElementNS("http://www.w3.org/2000/svg","svg");v.setAttribute("viewBox","0 0 600 160");v.style.display="none";
 const e=document.createElement("div");e.className="age";const k=document.createElement("div");k.className="lg";b.append(a,c,g,k,v,e);R.prepend(b);r={b,c,e,g,f,v,k,t:0,cum:null};runs.set(d.run,r)}
 let text=d.text,j=null;if(text[0]=="{"){try{j=JSON.parse(text)}catch{}}
 if(j&&typeof j=="object"){text=String(j.msg??"");const dn=+j.done,tt=+j.total;if(tt>0&&dn>=0){r.g.hidden=false;const pc=Math.min(100,100*dn/tt);if(Array.isArray(j.cum)){const C=["#1f7a4d","#3b82c4","#c0392b","#c98a00"],sm=x=>x.reduce((p,q)=>p+(+q||0),0);r.f.style.width="0";
   if(!r.cum||sm(j.cum)<sm(r.cum)||r.tt!==tt){while(r.g.children.length>1)r.g.lastChild.remove();r.cum=j.cum.map(()=>0);r.tt=tt}
   j.cum.forEach((x,i)=>{const dl=(+x||0)-(r.cum[i]||0);if(dl>0){const la=r.g.lastChild;if(la!==r.f&&la.dataset.i==i){la.style.width=(parseFloat(la.style.width)+100*dl/tt)+"%"}else{const z=document.createElement("div");z.dataset.i=i;z.style.background=C[i%4];z.style.width=(100*dl/tt)+"%";r.g.append(z)}}});r.cum=j.cum.slice();
   if(Array.isArray(j.legend)&&!r.k.firstChild)j.legend.slice(0,4).forEach((t,i)=>{const q=document.createElement("i");q.style.background=C[i];r.k.append(q,document.createTextNode(String(t)))})}
  else if(!r.cum)r.f.style.width=pc+"%";text=(text?text+"  ":"")+dn+" of "+tt+" ("+pc.toFixed(pc<10?1:0)+"%)"}
  if(j.edges){r.v.style.display="block";draw(r.v,j.edges)}
  const E={built:["Built (complete)","#1f7a4d"],done:["Check complete","#1f7a4d"],cap:["Stopped at the time cap, not decided","#c98a00"],stranded:["Exhausted: no build exists","#c0392b"],ended:["Run ended","#888"]}[j.end];
  if(!r.cum)r.f.style.background=E?E[1]:"#3b82c4";if(E)text=E[0]+(text?".  "+text:"")}
 else if(text=="finished")text="Run ended";
 r.end=!!(j&&j.end)||text=="Run ended";r.keep=!!(j&&j.keep)&&!r.end;r.c.textContent=text;r.t=d.t;const x=document.createElement("div");x.textContent=new Date(d.t).toLocaleTimeString()+"  "+d.run+"  "+text;L.prepend(x);while(L.children.length>300)L.lastChild.remove()}
function tick(){let fc=0;for(const r of runs.values()){const s=Math.round((Date.now()-r.t)/1000);const fin=r.end||(!r.keep&&s>1800);r.b.classList.toggle("fin",fin);if(fin)fc++;r.e.textContent=s<3?"updating now":s<120?s+" s ago":Math.round(s/60)+" min ago"}document.getElementById("fc").textContent=fc?"("+fc+" hidden or finished)":""}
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
      if (!same(auth, "Bearer " + W)) return nf();
      const now = Date.now();
      if (now - windowStart > 10000) { windowStart = now; windowCount = 0; }
      if (++windowCount > MAX_PER_10S) return new Response("Slow down", { status: 429, headers: base });
      const raw = (await req.text()).slice(0, 8000);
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
