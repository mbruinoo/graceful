// Progress relay: a running search POSTs short progress lines here; one private page shows them live.
// Nothing is stored on disk. Two secrets, both set as service variables, never in the code:
//   WRITE_TOKEN  required (as "Authorization: Bearer ...") to post a line
//   VIEW_TOKEN   part of the viewing address; anyone without it gets 404
// Every other path answers 404. Lines are text only, capped in size and number.
const W = Bun.env.WRITE_TOKEN ?? "", V = Bun.env.VIEW_TOKEN ?? "";
const MAX_LINES = 400, MAX_LEN = 600, MAX_VIEWERS = 6, MAX_PER_10S = 200;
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
#log{margin-top:14px;max-height:50vh;overflow:auto;border-top:1px solid color-mix(in srgb,CanvasText 25%,transparent);padding-top:8px}
#log div{white-space:pre-wrap;overflow-wrap:anywhere;opacity:.85}</style></head><body>
<h1>Progress</h1><div id="s">Connecting…</div><div id="runs"></div><div id="log"></div>
<script>
const runs=new Map(),R=document.getElementById("runs"),L=document.getElementById("log"),S=document.getElementById("s");let n=0;
function add(d){n++;let r=runs.get(d.run);if(!r){const b=document.createElement("div");b.className="run";const a=document.createElement("div");a.className="name";a.textContent=d.run;
 const c=document.createElement("div");c.className="now";const e=document.createElement("div");e.className="age";b.append(a,c,e);R.prepend(b);r={c,e,t:0};runs.set(d.run,r)}
 r.c.textContent=d.text;r.t=d.t;const x=document.createElement("div");x.textContent=new Date(d.t).toLocaleTimeString()+"  "+d.run+"  "+d.text;L.prepend(x);while(L.children.length>300)L.lastChild.remove()}
function tick(){for(const r of runs.values()){const s=Math.round((Date.now()-r.t)/1000);r.e.textContent=s<3?"updating now":s<120?s+" s ago":Math.round(s/60)+" min ago"}}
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
      const raw = (await req.text()).slice(0, 4000);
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
