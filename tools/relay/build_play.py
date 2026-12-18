#!/usr/bin/env python3
"""Wrap tools/relay/play.html into tools/relay/play.ts, a one-file Railway Function that serves it (service "playground",
separate from the relay so that changing the playground never restarts the relay and clears the progress cards).
Edit play.html, run this, then redeploy play.ts.  play.html must not contain a backslash, a backtick or "${"."""
import os
d = os.path.dirname(os.path.abspath(__file__))
h = open(os.path.join(d, "play.html")).read().strip()
assert "\\" not in h and "`" not in h and "${" not in h
open(os.path.join(d, "play.ts"), "w").write('''// Playground: one static page, no data, no secrets. Source: play.html (wrapped by build_play.py).
const PLAY = `''' + h + '''`;
const H = { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer", "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'" };
Bun.serve({ port: Number(Bun.env.PORT ?? 3000), fetch(req) { return new URL(req.url).pathname === "/" && req.method === "GET" ? new Response(PLAY, { headers: H }) : new Response("Not found", { status: 404 }); } });
''')
