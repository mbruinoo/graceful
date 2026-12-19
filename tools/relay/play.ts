// Playground: one static page, no data, no secrets.
// The page is tools/relay/play.html in the public repository; this function fetches it (at most once a minute)
// and serves it, so a push to the branch is a deploy. If GitHub cannot be reached, the last good copy is served.
// A second page, the explainer, is served the same way at /explain from tools/relay/explain.html.
const RAW = "https://raw.githubusercontent.com/mbruinoo/graceful/claude/youthful-keller-1aenwz/tools/relay/";
const FILES: Record<string, string> = { "/": "play.html", "/explain": "explain.html" };
const H = { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer", "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'" };
const cache: Record<string, { page: string; at: number }> = {};
async function load(file: string): Promise<string> {
  const c = cache[file] ?? (cache[file] = { page: "", at: 0 });
  if (c.page && Date.now() - c.at < 60000) return c.page;
  try {
    const r = await fetch(RAW + file, { headers: { "Cache-Control": "no-cache" } });
    if (r.ok) {
      const t = await r.text();
      if (t.startsWith("<!doctype html>") && t.length < 200000) { c.page = t; c.at = Date.now(); }
    }
  } catch (e) {}
  return c.page;
}
Bun.serve({
  port: Number(Bun.env.PORT ?? 3000),
  async fetch(req) {
    const file = FILES[new URL(req.url).pathname.replace(/(.)\/$/, "$1")];
    if (!file || req.method !== "GET") return new Response("Not found", { status: 404 });
    const p = await load(file);
    return p ? new Response(p, { headers: H }) : new Response("The page is not available right now.", { status: 503 });
  },
});
