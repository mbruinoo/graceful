// Scratch store: workers save their scratch paper (chains, dead lines, killed rules) as rows in Postgres and query it later.
//   POST /db/save   {run, rows:[{kind, tree?, n?, data}]}   -> {saved}
//   POST /db/query  {sql, params?}  one read-only SELECT or WITH statement -> {rows}
// Both need "Authorization: Bearer <scratch token>"; tokens are known here only by their SHA-256.
//   POST /db/enroll  with X-Admin: <scratch token> enrolls the bearer token as a second key (used for a key the network proxy adds). Every other path answers 404.
// DATABASE_URL is a service variable (a reference to the Postgres service). Counters, trees and lines only; nothing personal.
import { SQL } from "bun";
const S3 = "9d6263d673a3a5ec731ea8e2a65e49b592be5b6f0afaaac9749bc59a7683bf4f";
const db = Bun.env.DATABASE_URL ? new SQL(Bun.env.DATABASE_URL) : null;
let dbReady = false;
const MAX_DB_BYTES = 3_000_000_000, MAX_SAVE = 6_000_000, MAX_ROWS = 20000, MAX_OUT = 4_000_000;
const base = { "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "X-Content-Type-Options": "nosniff" };
const nf = () => new Response("Not found", { status: 404, headers: base });
const js = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...base, "Content-Type": "application/json" } });
function same(a: string, b: string) {
  if (!a || !b || a.length !== b.length) return false;
  let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
async function dbInit() {
  if (dbReady || !db) return;
  await db`create table if not exists scratch (id bigserial primary key, t timestamptz not null default now(), kind text not null, run text not null default '', tree text, n int, data jsonb not null)`;
  await db`create index if not exists scratch_kind_n on scratch (kind, n)`;
  await db`create index if not exists scratch_run on scratch (run)`;
  await db`create index if not exists scratch_tree on scratch (tree)`;
  await db`create table if not exists scratch_auth (h text primary key)`;
  dbReady = true;
}
const sha = (x: string) => new Bun.CryptoHasher("sha256").update(x).digest("hex");
const extra = new Set<string>(); let extraAt = 0;
async function enrolled(h: string) {
  if (extra.has(h)) return true;
  if (Date.now() - extraAt < 10000) return false;
  extraAt = Date.now();
  try { await dbInit(); for (const r of await db!`select h from scratch_auth`) extra.add(r.h); } catch {}
  return extra.has(h);
}
Bun.serve({
  port: Number(Bun.env.PORT ?? 3000),
  async fetch(req) {
    const path = new URL(req.url).pathname;
    if (req.method !== "POST" || (path !== "/db/save" && path !== "/db/query" && path !== "/db/enroll")) return nf();
    const auth = req.headers.get("authorization") ?? "";
    if (!auth.startsWith("Bearer ") || !db) return nf();
    const h = sha(auth.slice(7));
    if (path === "/db/enroll") {
      // The holder of the scratch token (sent as X-Admin) enrolls the token in Authorization as a second key.
      if (!same(sha(req.headers.get("x-admin") ?? ""), S3)) return nf();
      try { await dbInit(); await db`insert into scratch_auth (h) values (${h}) on conflict do nothing`; extra.add(h); return js({ enrolled: true }); }
      catch (e) { return js({ error: String((e as Error)?.message ?? e).slice(0, 400) }, 400); }
    }
    if (!same(h, S3) && !(await enrolled(h))) return nf();
    try {
      await dbInit();
      const raw = await req.text();
      if (raw.length > MAX_SAVE) return js({ error: "too large; send smaller batches" }, 413);
      const j = JSON.parse(raw);
      if (path === "/db/save") {
        const rows = Array.isArray(j.rows) ? j.rows : [];
        if (!rows.length || rows.length > MAX_ROWS) return js({ error: "rows: 1 to " + MAX_ROWS }, 400);
        const size = await db`select pg_database_size(current_database())::float8 as b`;
        if (size[0].b > MAX_DB_BYTES) return js({ error: "store is full" }, 507);
        const run = String(j.run ?? "").slice(0, 120);
        const clean = rows.map((r: any) => ({ kind: String(r.kind ?? "note").slice(0, 60), tree: r.tree == null ? null : String(r.tree).slice(0, 4000), n: r.n != null && Number.isFinite(+r.n) ? Math.trunc(+r.n) : null, data: r.data ?? {} }));
        await db.unsafe("insert into scratch (kind, run, tree, n, data) select x.kind, $2, x.tree, x.n, coalesce(x.data, '{}'::jsonb) from jsonb_to_recordset(($1::text)::jsonb) as x(kind text, tree text, n int, data jsonb)", [JSON.stringify(clean), run]);
        return js({ saved: clean.length });
      }
      const q = String(j.sql ?? "").trim();
      if (!/^(select|with)\s/i.test(q) || q.includes(";")) return js({ error: "one SELECT or WITH statement, no semicolon" }, 400);
      const params = Array.isArray(j.params) ? j.params : [];
      const out = await db.begin(async (tx: any) => {
        await tx.unsafe("set transaction read only");
        await tx.unsafe("set local statement_timeout = 30000");
        return await tx.unsafe(q, params);
      });
      const body = JSON.stringify({ rows: Array.from(out) });
      if (body.length > MAX_OUT) return js({ error: "result too large; add a limit or aggregate" }, 413);
      return new Response(body, { headers: { ...base, "Content-Type": "application/json" } });
    } catch (e) { return js({ error: String((e as Error)?.message ?? e).slice(0, 400) }, 400); }
  },
});
