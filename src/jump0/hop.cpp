// hop FAMILY n count seed [seconds per tree] [slack] [width] [search nodes per try] [restart unit in seconds] [-v|-r]
// Builds a graceful labelling with v on slot 0 by walking at fixed size from the star at v. A step: some leaf of v goes to a true place (any place
// whose node is already in the tree), then a SHORT repair found from the labelling at hand: at most `width` further nodes are taken off, loose nodes
// go where an edge gets a missing length, evicting whoever sits there; evicted edges in all at most `slack`. No repair found: another labelling
// of the same tree is made the same way ("reshuffle") and the step is tried again. Every labelling is checked from the definition.
// -r: rates only (repairs found per million search nodes for each slack and width, at the last quarter of the walk).
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; static mt19937_64 rng;
static inline int rnd(int k) { return (rng() >> 33) % k; }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
double TL = 30; int SL = 8, WD = 3; long AB = 3000; double U = 1; long runs = 0; bool verb = false, rate = false, after = false;
// tree families: parent arrays with node 0 = v
static vector<V> family(const string& f, int n) { vector<pair<int,int>> E; int root = 0;
  if (f == "rand" || f == "deg1") { V pr(n - 2), d(n, 1); for (int& x : pr) x = rnd(n), d[x]++; set<int> lf; for (int i = 0; i < n; i++) if (d[i] == 1) lf.insert(i); for (int x : pr) { int l = *lf.begin(); lf.erase(lf.begin()); E.push_back({l, x}); if (--d[x] == 1) lf.insert(x); } E.push_back({*lf.begin(), *next(lf.begin())}); V dg(n); for (auto& e : E) dg[e.first]++, dg[e.second]++; if (f == "rand") root = max_element(dg.begin(), dg.end()) - dg.begin(); else { do root = rnd(n); while (dg[root] != 1); } }
  else if (f == "cub") { V d(n); for (int i = 1; i < n; i++) { int p; do p = rnd(i); while (d[p] >= 3); E.push_back({p, i}); d[p]++; d[i]++; } while (d[root] != 3) root = rnd(n); }
  else if (f == "bin") { for (int i = 1; i < n; i++) E.push_back({i <= 3 ? 0 : (i - 4) / 2 + 1, i}); }
  else if (f == "spi") { int k = 3 + rnd(4); V tip(k, 0); for (int i = 1; i < n; i++) { int l = i <= k ? i - 1 : rnd(k); E.push_back({tip[l], i}); tip[l] = i; } }
  else if (f == "path") { for (int i = 1; i < n; i++) E.push_back({i - 1, i}); root = 1 + rnd(n - 2); }
  else if (f == "cat" || f == "lob") { int m = f == "cat" ? n / 2 : n / 3; for (int i = 1; i < m; i++) E.push_back({i - 1, i}); V dep(n); for (int i = m; i < n; i++) { int p; do p = rnd(i); while (dep[p] >= (f == "cat" ? 1 : 2)); E.push_back({p, i}); dep[i] = dep[p] + 1; } V dg(n); for (auto& e : E) dg[e.first]++, dg[e.second]++; do root = rnd(m); while (dg[root] < 3); }
  else { int a, b; char c; string l; getline(cin, l); stringstream ss(l); while (ss >> a >> c >> b) E.push_back({a, b}); }
  n = E.size() + 1; vector<V> g(n); for (auto& e : E) g[e.first].push_back(e.second), g[e.second].push_back(e.first); V o = {root}, id(n, -1); id[root] = 0; for (size_t i = 0; i < o.size(); i++) for (int y : g[o[i]]) if (id[y] < 0) id[y] = o.size(), o.push_back(y); vector<V> ad(n); for (int i = 0; i < n; i++) for (int y : g[o[i]]) ad[i].push_back(id[y]); return ad; }
struct S {
  int n, N; vector<V> ad; V pos, at; vector<char> ms, lock; int miss[64], mi = 0, loose[64], lo = 0; long cnt = 0, lim = 0; int bn = -1, bs = -1; // bn may not go back to slot bs
  void init(int n_) { n = n_; N = n - 1; ad.assign(n, {}); pos.assign(n, -1); at.assign(n, -1); ms.assign(n, 0); lock.assign(n, 0); lock[0] = 1; }
  int pd(int z) { int e = 0; for (int w : ad[z]) e += pos[w] >= 0; return e; }
  // missing lengths: ms[d] = 1; the list miss[] is a stack with holes checked against ms
  void off(int z) { int p = pos[z]; for (int w : ad[z]) if (pos[w] >= 0) { int d = abs(pos[w] - p); ms[d] = 1; miss[mi++] = d; } at[p] = -1; pos[z] = -1; loose[lo++] = z; }
  // slack: how many placed edges may still be evicted
  bool dfs(int sl) { if (!lo) return true; if (++cnt > lim) return false; int ui = 0, bd = -1; for (int i = 0; i < lo; i++) { int d = pd(loose[i]); if (d > bd) bd = d, ui = i; } int u = loose[ui]; if (!bd) return false;
    int w0 = -1; for (int w : ad[u]) if (pos[w] >= 0) { w0 = w; break; } int c[128], k = 0, p0 = pos[w0]; for (int i = 0; i < mi; i++) { int m = miss[i]; if (p0 - m >= 1) c[k++] = p0 - m; if (p0 + m <= N) c[k++] = p0 + m; }
    for (int i = k; i > 1; i--) swap(c[i - 1], c[rnd(i)]);
    int sm[64], slo[64], m0 = mi, l0 = lo; memcpy(sm, miss, sizeof(int) * mi); memcpy(slo, loose, sizeof(int) * lo);
    for (int pass = 0; pass < 2; pass++) for (int j = 0; j < k; j++) { int s = c[j], z = at[s]; if ((z >= 0) != pass || (u == bn && s == bs)) continue; int lost = 0; if (z >= 0) { if (lock[z] || !sl) continue; lost = pd(z); if (lost > sl || mi + lost > 60) continue; }
      loose[ui] = loose[--lo]; if (z >= 0) off(z); int got[16], g = 0; bool ok = true; for (int w : ad[u]) if (pos[w] >= 0) { int d = abs(pos[w] - s); if (!ms[d]) { ok = false; break; } ms[d] = 0; got[g++] = d; }
      if (ok) { int o = 0; for (int i = 0; i < mi; i++) if (ms[miss[i]]) miss[o++] = miss[i]; mi = o; pos[u] = s; at[s] = u; lock[u] = 1; if (dfs(sl - lost)) return true; lock[u] = 0; pos[u] = -1; at[s] = -1; }
      for (int i = 0; i < g; i++) ms[got[i]] = 1; if (z >= 0) { pos[z] = s; at[s] = z; for (int w : ad[z]) if (pos[w] >= 0) ms[abs(pos[w] - s)] = 0; } mi = m0; lo = l0; memcpy(miss, sm, sizeof(int) * mi); memcpy(loose, slo, sizeof(int) * lo); if (cnt > lim) return false; }
    return false; }
  // take off `wd` random nodes (few edges) besides what is loose already, then repair; restores everything on failure
  bool attempt(int wd, int sl, long budget, bool ban = false) { bn = -1; V sp = pos, sa = at; int m0 = mi, l0 = lo, sm[64], slo[64]; memcpy(sm, miss, sizeof sm); memcpy(slo, loose, sizeof slo);
    for (int e = 0; e < wd; e++) { int z; do z = 1 + rnd(n - 1); while (pos[z] < 0 || ad[z].size() > 3); if (ban && !e) bn = z, bs = pos[z]; off(z); } cnt = 0; lim = budget; if (dfs(sl)) { for (int x = 1; x < n; x++) lock[x] = 0; mi = 0; return true; }
    for (int i = 0; i < 64 && i < mi; i++) ms[miss[i]] = 0; for (int i = 0; i < m0; i++) ms[sm[i]] = 1; pos.swap(sp); at.swap(sa); mi = m0; lo = l0; memcpy(miss, sm, sizeof sm); memcpy(loose, slo, sizeof slo); return false; }
  bool graceful() { V p = pos, L(N + 1); sort(p.begin(), p.end()); for (int i = 0; i < n; i++) if (p[i] != i) return false; if (pos[0]) return false; int e = 0; for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) { int d = abs(pos[x] - pos[y]); if (L[d]++) return false; e++; }
    if (e != N) return false; V q = {0}; vector<char> s(n); s[0] = 1; for (size_t i = 0; i < q.size(); i++) for (int y : ad[q[i]]) if (!s[y]) s[y] = 1, q.push_back(y); return (int)q.size() == n; }
  V ends() { V r(N + 1); for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) r[abs(pos[x] - pos[y])] = min(pos[x], pos[y]); return r; }
  // leaf x of v goes to p, x taking the part of waiting leaf y (all waiting leaves are alike); x is left loose
  void hang(int x, int y, int p) { swap(pos[x], pos[y]); at[pos[x]] = x; at[pos[y]] = y; int d = pos[x]; auto& v = ad[0]; v.erase(find(v.begin(), v.end(), x)); ad[x] = {p}; ad[p].push_back(x); at[d] = -1; pos[x] = -1; ms[d] = 1; miss[0] = d; mi = 1; loose[0] = x; lo = 1; }
  void unhang(int x, int p, int d) { ad[p].pop_back(); ad[x] = {0}; ad[0].push_back(x); at[d] = x; pos[x] = d; ms[d] = 0; mi = lo = 0; }
};
int main(int c, char** a) {
  if (string(a[c - 1]) == "-v") verb = true, c--; if (string(a[c - 1]) == "-r") rate = true, c--; if (string(a[c - 1]) == "-s") after = true, c--; vector<double> sc; int sf = 0; string f = a[1]; int n0 = atoi(a[2]), C = atoi(a[3]), sd = atoi(a[4]); if (c > 5) TL = atof(a[5]); if (c > 6) SL = atoi(a[6]); if (c > 7) WD = atoi(a[7]); if (c > 8) AB = atol(a[8]); if (c > 9) U = atof(a[9]);
  int good = 0; vector<double> ts; V fails; map<int, pair<double,int>> by; map<int,long> H; long shuf = 0, steps = 0, nodes = 0; double tt = 0; map<pair<int,int>, pair<long,long>> R;
  for (int c0 = 0; c0 < C; c0++) { rng.seed(sd * 1000003ull + c0); auto T = family(f, n0); int n = T.size(); V par(n, -1); for (int x = 1; x < n; x++) for (int y : T[x]) if (y < x) par[x] = y;
    S s; double t0 = now(); bool ok = false; int todo = 0, leftbest = n; for (int run = 1; !ok && now() - t0 < TL; run++) { int lu = run & -run; double t1 = now(), cap = U * lu; runs++;
    s = S(); s.init(n); for (int x = 1; x < n; x++) s.ad[0].push_back(x), s.ad[x].push_back(0); iota(s.pos.begin(), s.pos.end(), 0); s.at = s.pos; vector<char> in(n); in[0] = 1; todo = 0; for (int x = 1; x < n; x++) if (!par[x]) in[x] = 1; else todo++; int tot = todo; ok = true;
    while (todo) { V be = s.ends(), wait, can; for (int x = 1; x < n; x++) if (!in[x]) { wait.push_back(x); if (in[par[x]]) can.push_back(x); }
      if (rate && 4 * todo < tot) { for (int w = 0; w <= 3; w++) for (int sl = 1; sl <= 9; sl += 2) { auto& r = R[{sl, w}]; long lim = 60000, used = 0; while (used < lim) { int x = can[rnd(can.size())], y = wait[rnd(wait.size())], p = par[x]; V sp = s.pos, sa = s.at; auto ad = s.ad; s.hang(x, y, p); bool k = s.attempt(w, sl, 3000); used += s.cnt; r.first += s.cnt; r.second += k; if (k) for (int q = 0; q < n; q++) s.ms[q] = 0; s.ad = ad; s.pos = sp; s.at = sa; s.mi = s.lo = 0; for (int q = 0; q < n; q++) s.ms[q] = 0; } } }
      bool done = false; int fail = 0; long budget = 0; bool sh = false; while (!done) { int x = can[rnd(can.size())], y = wait[rnd(wait.size())], p = par[x], d = s.pos[y]; s.hang(x, y, p); int e = min(SL, 1 + fail / 40); done = s.attempt(e < 2 ? 0 : rnd(WD + 1), e, AB); nodes += s.cnt; budget += s.cnt; if (done) { in[x] = 1; todo--; break; } { int dd = s.miss[0]; s.unhang(x, p, dd); } fail++; if (now() - t0 > TL || now() - t1 > cap) break;
        if (budget > 400000) { sh = true; budget = 0; for (int r = 0; r < 12; r++) for (int t = 0; t < 200; t++) { bool k = s.attempt(1 + rnd(3), SL, 2000, true); nodes += s.cnt; if (k) break; } } }
      if (!done) { ok = false; if (verb) { printf("stuck; left %d; pos/parent/true parent/deg:", todo); for (int x = 0; x < n; x++) printf(" %d:%d/%d%s", s.pos[x], x ? s.pos[in[x] ? par[x] : 0] : -1, (int)s.ad[x].size(), x && !in[x] ? (in[par[x]] ? "*" : "w") : ""); puts(""); printf("places wanted (slot of node):"); for (int x : can) printf(" %d", s.pos[par[x]]); puts(""); } break; } if (!s.graceful()) { puts("BAD LABELLING"); return 1; } V af = s.ends(); int k = 0; for (int j = 1; j < n; j++) k += af[j] != be[j]; steps++; if (sh) shuf++; else { H[k]++; auto& b = by[min(9, 10 * (tot - todo) / (tot + 1))]; b.first += k; b.second++; } if (verb) printf("step %d/%d changed %d%s t %.2f\n", tot - todo, tot, k, sh ? " (reshuffled)" : "", now() - t0); }
    leftbest = min(leftbest, todo); }
    todo = leftbest;
    double t = now() - t0; tt += t; if (ok) { if (!s.graceful()) { puts("BAD LABELLING"); return 1; } for (int x = 0; x < n; x++) { V u = s.ad[x], v = T[x]; sort(u.begin(), u.end()); sort(v.begin(), v.end()); if (u != v) { puts("WRONG TREE"); return 1; } } good++; ts.push_back(t); if (after) { V lv; for (int x = 1; x < n; x++) if (s.ad[x].size() == 1) lv.push_back(x); for (int q = 0; q < 12; q++) { S w = s; int x = lv[rnd(lv.size())], o = w.ad[x][0], p; do p = rnd(n); while (p == x || p == o); auto& v = w.ad[o]; v.erase(find(v.begin(), v.end(), x)); int d = abs(w.pos[x] - w.pos[o]); w.at[w.pos[x]] = -1; w.pos[x] = -1; w.ad[x] = {p}; w.ad[p].push_back(x); w.ms[d] = 1; w.miss[0] = d; w.mi = 1; w.loose[0] = x; w.lo = 1; double nn = 0, t2 = now(); bool k = false; while (!k && now() - t2 < 1) { k = w.attempt(rnd(4), 8, 3000); nn += w.cnt; } if (k) sc.push_back(nn); else sf++; } } if (verb) { for (int x : s.pos) printf("%d ", x); puts(""); } } else fails.push_back(todo); }
  sort(ts.begin(), ts.end()); long hs = 0, hk = 0; for (auto& h : H) hs += h.second, hk += h.first * h.second; printf("%s n %d slack %d width %d: built %d of %d, median time %.2f s, longest %.1f, walks per tree %.1f, %.1fM nodes/s | steps %ld, reshuffled %.1f%%, mean repair of the others %.2f, most %d, by tenth:", f.c_str(), n0, SL, WD, good, C, ts.size() ? ts[ts.size() / 2] : -1, ts.size() ? ts.back() : -1, runs / (double)C, nodes / tt / 1e6, steps, 100. * shuf / max(1l, steps), hk / (double)max(1l, hs), H.empty() ? 0 : H.rbegin()->first); for (auto& b : by) printf(" %.1f", b.second.first / b.second.second); if (fails.size()) { printf(" | leaves left:"); for (int x : fails) printf(" %d", x); } puts("");
  if (after) { sort(sc.begin(), sc.end()); if (sc.size()) printf("  random leaf re-hung from the labellings found: repaired %zu, not within 1 s %d; search nodes median %.0f, 90%% %.0f\n", sc.size(), sf, sc[sc.size() / 2], sc[sc.size() * 9 / 10]); }
  if (rate) for (int w = 0; w <= 3; w++) { printf("  width %d, repairs per million nodes at slack 1 3 5 7 9:", w); for (int sl = 1; sl <= 9; sl += 2) { auto r = R[{sl, w}]; printf(" %8.1f", 1e6 * r.second / max(1l, r.first)); } puts(""); }
}
