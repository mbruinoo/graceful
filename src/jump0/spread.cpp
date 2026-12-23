// spread FAMILY n count seed [seconds per tree] [slack] [width] [search nodes per try] [H] [tries before H applies] [restart unit in seconds] [-v]
// Builds a graceful labelling of T with v on slot 0 by walking at fixed size from a RANDOM graceful labelling (longest edge first, each edge joining two pieces;
// Kotzig 1984, Theorem 5: never stuck). The part of T already present around slot 0 is kept ("matched"). A step takes a leaf of the unmatched rest, hangs it
// where T still needs a node, and repairs the labelling by a short search from the labelling at hand (as in hop.cpp). Each step matches at least one more node,
// so there are at most n - 1 such steps. When that is hard, in H per cent of the tries another leaf of T is moved to the place needed instead: the hole
// moves to where that leaf was (a detour). Every labelling is checked from the definition, the last one also against T.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; static mt19937_64 rng;
static inline int rnd(int k) { return (rng() >> 33) % k; }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
double TL = 30; int SL = 8, WD = 3; long AB = 3000; bool verb = false; int HM = 50, TR = 30; double U = 1; long runs = 0; long det = 0;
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
  if (string(a[c - 1]) == "-v") verb = true, c--; string f = a[1]; int n0 = atoi(a[2]), C = atoi(a[3]), sd = atoi(a[4]); if (c > 5) TL = atof(a[5]); if (c > 6) SL = atoi(a[6]); if (c > 7) WD = atoi(a[7]); if (c > 8) AB = atol(a[8]); if (c > 9) HM = atoi(a[9]); if (c > 10) TR = atoi(a[10]); if (c > 11) U = atof(a[11]);
  int good = 0; V fails; vector<double> ts; map<int,long> H; long steps = 0, shuf = 0; double nodes = 0, tt = 0; map<int,pair<double,int>> by, wk;
  for (int c0 = 0; c0 < C; c0++) { rng.seed(sd * 1000003ull + c0); auto T = family(f, n0); int n = T.size(); V par(n, -1), sz(n, 1); for (int x = 1; x < n; x++) for (int y : T[x]) if (y < x) par[x] = y; for (int x = n - 1; x; x--) sz[par[x]] += sz[x];
    double t0 = now(); S s; int left = n; bool ok = false; V tof, cof; int bl = n; for (int run = 1; !ok && now() - t0 < TL; run++) { double t1 = now(), cap = U * (run & -run); runs++; s = S(); s.init(n); { V co(n); iota(co.begin(), co.end(), 0); vector<V> mem(n); for (int i = 0; i < n; i++) mem[i] = {i}; for (int k = n - 1; k; k--) { V can; for (int i = 0; i + k < n; i++) if (co[i] != co[i + k]) can.push_back(i); int i = can[rnd(can.size())], x = co[i], y = co[i + k]; if (mem[x].size() < mem[y].size()) swap(x, y); for (int z : mem[y]) co[z] = x, mem[x].push_back(z); mem[y].clear(); s.ad[i].push_back(i + k); s.ad[i + k].push_back(i); } }
    iota(s.pos.begin(), s.pos.end(), 0); s.at = s.pos; if (!s.graceful()) { puts("BAD START"); return 1; } tof.assign(n, -1); cof.assign(n, -1); tof[0] = cof[0] = 0; left = n - 1; ok = true; int st = 0; double cur = 0;
    while (true) { // match greedily: big branches of T to big unmatched branches
      V q; for (int t = 0; t < n; t++) if (cof[t] >= 0) q.push_back(t); for (size_t i = 0; i < q.size(); i++) { int t = q[i], u = cof[t]; vector<pair<int,int>> A, B; for (int y : T[t]) if (par[y] == t && cof[y] < 0) A.push_back({-sz[y], y}); for (int w : s.ad[u]) if (tof[w] < 0) { int z = 0; V B2 = {w}; set<int> seen = {u, w}; for (size_t j = 0; j < B2.size(); j++) { z++; for (int e : s.ad[B2[j]]) if (seen.insert(e).second) B2.push_back(e); } B.push_back({-z, w}); }
        sort(A.begin(), A.end()); sort(B.begin(), B.end()); for (size_t j = 0; j < A.size() && j < B.size(); j++) { cof[A[j].second] = B[j].second; tof[B[j].second] = A[j].second; q.push_back(A[j].second); left--; } }
      if (!left) break; V need, spare; for (int t = 1; t < n; t++) if (cof[t] < 0 && cof[par[t]] >= 0) need.push_back(t); for (int u = 1; u < n; u++) if (tof[u] < 0 && s.ad[u].size() == 1) spare.push_back(u); V be = s.ends(); bool done = false, sh = false; double w0 = nodes, bud = 0; int t, x, hole = -1, tr = 0;
      while (!done) { t = need[rnd(need.size())]; x = spare[rnd(spare.size())]; hole = -1; if (HM && (tr++ > TR) && rnd(100) < HM) { int y = -1; for (int i = 0; i < 60; i++) { int q = 1 + rnd(n - 1); if (tof[q] >= 0 && T[tof[q]].size() == 1 && s.ad[q].size() == 1 && par[tof[q]] != par[t]) { y = q; break; } } if (y >= 0) x = y, hole = tof[y]; } int p = cof[par[t]], o = s.ad[x][0], px = s.pos[x], d = abs(px - s.pos[o]); auto& v = s.ad[o]; v.erase(find(v.begin(), v.end(), x)); s.ad[x] = {p}; s.ad[p].push_back(x); s.at[px] = -1; s.pos[x] = -1; s.ms[d] = 1; s.miss[0] = d; s.mi = 1; s.loose[0] = x; s.lo = 1;
        done = s.attempt(rnd(WD + 1), SL, AB); nodes += s.cnt; bud += s.cnt; if (done) break; s.ad[p].pop_back(); s.ad[x] = {o}; s.ad[o].push_back(x); s.at[px] = x; s.pos[x] = px; s.ms[d] = 0; s.mi = s.lo = 0; if (now() - t0 > TL || now() - t1 > cap) break;
        if (bud > 3e3 * n * max(1., n / 50.)) { sh = true; bud = 0; for (int r = 0; r < 10; r++) for (int i = 0; i < 200; i++) { bool k = s.attempt(1 + rnd(3), SL, 2000, true); nodes += s.cnt; if (k) break; } } }
      if (!done) { ok = false; break; } if (!s.graceful()) { puts("BAD LABELLING"); return 1; } if (hole >= 0) cof[hole] = -1, left++, det++; cof[t] = x; tof[x] = t; left--; steps++; st++; V af = s.ends(); int k = 0; for (int i = 1; i < n; i++) k += be[i] != af[i]; int q10 = 10 * (n - 1 - left) / n; if (sh) shuf++; else H[k]++, by[q10].first += k, by[q10].second++; wk[q10].first += nodes - w0; wk[q10].second++; if (verb) printf("step %d, %d nodes still unmatched, changed %d%s t %.2f\n", st, left, k, sh ? " (reshuffled)" : "", now() - t0); (void)cur; }
    bl = min(bl, left); }
    left = bl;
    double tm = now() - t0; tt += tm; if (ok) { bool same = s.graceful(); for (int t = 0; t < n; t++) { V u, w = T[t]; for (int y : s.ad[cof[t]]) u.push_back(tof[y]); sort(u.begin(), u.end()); sort(w.begin(), w.end()); same &= u == w; } if (!same || s.pos[cof[0]]) { puts("WRONG TREE"); return 1; } good++; ts.push_back(tm); if (verb) { printf("slots of the nodes of T:"); for (int t = 0; t < n; t++) printf(" %d", s.pos[cof[t]]); puts(""); } } else fails.push_back(left); }
  sort(ts.begin(), ts.end()); long hs = 0, hk = 0; for (auto& h : H) hs += h.second, hk += h.first * h.second; printf("%s n %d: built %d of %d, median time %.2f s, longest %.1f, walks per tree %.1f, steps per tree %.0f, of them detours %.0f, reshuffled %.1f%%, edges changed mean %.2f most %d, by tenth:", f.c_str(), n0, good, C, ts.size() ? ts[ts.size() / 2] : -1, ts.size() ? ts.back() : -1, runs / (double)C, steps / (double)C, det / (double)C, 100. * shuf / max(1l, steps), hk / (double)max(1l, hs), H.empty() ? 0 : H.rbegin()->first); for (auto& b : by) printf(" %.1f", b.second.first / b.second.second); printf(" | work per step (thousand search nodes):"); for (auto& b : wk) printf(" %.0f", b.second.first / b.second.second / 1000); if (fails.size()) { printf(" | unmatched when stopped:"); for (int x : fails) printf(" %d", x); } puts("");
}
