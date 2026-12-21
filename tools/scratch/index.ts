// Scratch store: workers save their scratch paper (chains, dead lines, killed rules) as rows in Postgres and query it later.
//   POST /db/save   {run, rows:[{kind, tree?, n?, data}]}   -> {saved}
//   POST /db/query  {sql, params?}  one read-only SELECT or WITH statement -> {rows}
// Both need "Authorization: Bearer <scratch token>"; tokens are known here only by their SHA-256.
//   POST /db/enroll  with X-Admin: <scratch token> enrolls the bearer token as a second key (used for a key the network proxy adds). Every other path answers 404.
// Bulk files (compressed raw runs) go to a storage bucket, in parts, with one row per part in table scratch_blob:
//   POST /blob/put?name=NAME&part=N&run=RUN   body = the bytes of that part (at most 64 MB)  -> {saved}
//   POST /blob/get?name=NAME&part=N           -> the bytes
// The bucket is reached through S3_* service variables (references to the bucket).
// DATABASE_URL is a service variable (a reference to the Postgres service). Counters, trees and lines only; nothing personal.
import { SQL, s3 } from "bun";
const S3 = "9d6263d673a3a5ec731ea8e2a65e49b592be5b6f0afaaac9749bc59a7683bf4f";
const db = Bun.env.DATABASE_URL ? new SQL(Bun.env.DATABASE_URL) : null;
let dbReady = false;
const MAX_BLOB_TOTAL = 150_000_000_000, MAX_PART = 64_000_000;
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
  await db`create table if not exists scratch_blob (name text not null, part int not null, bytes bigint not null, t timestamptz not null default now(), run text not null default '', primary key (name, part))`;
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
    if (req.method !== "POST" || (path !== "/db/save" && path !== "/db/query" && path !== "/db/enroll" && path !== "/blob/put" && path !== "/blob/get")) return nf();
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
    if (path.startsWith("/blob/")) {
      try {
        await dbInit();
        const u = new URL(req.url), name = u.searchParams.get("name") ?? "", part = Math.trunc(+(u.searchParams.get("part") ?? "0"));
        if (!/^[A-Za-z0-9._\/-]{1,200}$/.test(name) || name.includes("..") || !(part >= 0 && part < 100000)) return js({ error: "bad name or part" }, 400);
        const key = name + ".part" + String(part).padStart(5, "0");
        if (path === "/blob/get") {
          const f = s3.file(key);
          if (!(await f.exists())) return nf();
          return new Response(f.stream(), { headers: { ...base, "Content-Type": "application/octet-stream" } });
        }
        const buf = await req.arrayBuffer();
        if (!buf.byteLength || buf.byteLength > MAX_PART) return js({ error: "part: 1 byte to 64 MB" }, 413);
        const tot = await db`select coalesce(sum(bytes), 0)::float8 as b from scratch_blob`;
        if (tot[0].b + buf.byteLength > MAX_BLOB_TOTAL) return js({ error: "bulk store is full" }, 507);
        await s3.write(key, buf);
        const run = (u.searchParams.get("run") ?? "").slice(0, 120);
        await db`insert into scratch_blob (name, part, bytes, run) values (${name}, ${part}, ${buf.byteLength}, ${run}) on conflict (name, part) do update set bytes = excluded.bytes, run = excluded.run, t = now()`;
        return js({ saved: buf.byteLength });
      } catch (e) { return js({ error: String((e as Error)?.message ?? e).slice(0, 400) }, 400); }
    }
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
