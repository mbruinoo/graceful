// Playground: one static page, no data, no secrets.
// The page is tools/relay/play.html in the public repository; this function fetches it (at most once a minute)
// and serves it, so a push to the branch is a deploy. If GitHub cannot be reached, the last good copy is served.
const SRC = "https://raw.githubusercontent.com/mbruinoo/graceful/claude/youthful-keller-1aenwz/tools/relay/play.html";
const H = { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer", "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'" };
let page = "";
let at = 0;
async function load(): Promise<string> {
  if (page && Date.now() - at < 60000) return page;
  try {
    const r = await fetch(SRC, { headers: { "Cache-Control": "no-cache" } });
    if (r.ok) {
      const t = await r.text();
      if (t.startsWith("<!doctype html>") && t.length < 200000) { page = t; at = Date.now(); }
    }
  } catch (e) {}
  return page;
}
Bun.serve({
  port: Number(Bun.env.PORT ?? 3000),
  async fetch(req) {
    if (new URL(req.url).pathname !== "/" || req.method !== "GET") return new Response("Not found", { status: 404 });
    const p = await load();
    return p ? new Response(p, { headers: H }) : new Response("The page is not available right now.", { status: 503 });
  },
});
