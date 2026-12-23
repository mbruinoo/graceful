// scale n count seed [seconds each] [slack] [width] [search nodes per try] [any]
// A random graceful labelling (longest edge first, each joining two pieces, position uniform among the possible ones: Kotzig's Theorem 5 says this never
// sticks), then one random leaf (not on slot 0) is hung on a random other node. How much work until a repair is found, and how many edges does it change?
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; static mt19937_64 rng;
static inline int rnd(int k) { return (rng() >> 33) % k; }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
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

int main(int c, char** a) { int n = atoi(a[1]), C = atoi(a[2]); rng.seed(atoi(a[3]) * 7919 + n); double tl = c > 4 ? atof(a[4]) : 5; int SL = c > 5 ? atoi(a[5]) : 8, WD = c > 6 ? atoi(a[6]) : 3; long ab = c > 7 ? atol(a[7]) : 3000; V ks, best; vector<double> nd; int fail = 0; double lf = 0, md = 0; map<int,int> H;
  for (int t = 0; t < C; t++) { S s; s.init(n); V co(n); iota(co.begin(), co.end(), 0); vector<V> mem(n); for (int i = 0; i < n; i++) mem[i] = {i}; for (int k = n - 1; k; k--) { V can; for (int i = 0; i + k < n; i++) if (co[i] != co[i + k]) can.push_back(i); int i = can[rnd(can.size())], x = co[i], y = co[i + k]; if (mem[x].size() < mem[y].size()) swap(x, y); for (int z : mem[y]) co[z] = x, mem[x].push_back(z); mem[y].clear(); s.ad[i].push_back(i + k); s.ad[i + k].push_back(i); }
    iota(s.pos.begin(), s.pos.end(), 0); s.at = s.pos; if (!s.graceful()) { puts("BAD START"); return 1; } int m = 0; V L; for (int x = 0; x < n; x++) { m = max<int>(m, s.ad[x].size()); if (x && s.ad[x].size() == 1) L.push_back(x); } lf += L.size() / (double)n; md += m; if (L.empty()) { t--; continue; }
    int x = L[rnd(L.size())], q = s.ad[x][0], p; do p = rnd(n); while (p == x || p == q); V be = s.ends(); auto& v = s.ad[q]; v.erase(find(v.begin(), v.end(), x)); int d = abs(s.pos[x] - s.pos[q]); s.at[s.pos[x]] = -1; s.pos[x] = -1; s.ad[x] = {p}; s.ad[p].push_back(x); s.ms[d] = 1; s.miss[0] = d; s.mi = 1; s.loose[0] = x; s.lo = 1;
    double t0 = now(), nodes = 0; bool ok = false; for (int tr = 0; !ok && now() - t0 < tl; tr++) { ok = s.attempt(rnd(WD + 1), SL, ab); nodes += s.cnt; } if (!ok) { fail++; continue; } if (!s.graceful()) { puts("BAD LABELLING"); return 1; } V af = s.ends(); int k = 0; for (int i = 1; i < n; i++) k += be[i] != af[i]; ks.push_back(k); nd.push_back(nodes); }
  sort(ks.begin(), ks.end()); sort(nd.begin(), nd.end()); auto Q = [&](auto& v, double f) { return v.empty() ? -1.0 : (double)v[min(v.size() - 1, size_t(f * v.size()))]; }; double sum = 0; for (int k : ks) sum += k; printf("n %d: %d labellings, leaves %.2f of the nodes, largest degree %.1f; repaired %zu, not within %.0f s %d; edges changed mean %.2f median %.0f 90%% %.0f most %.0f; search nodes median %.0f 90%% %.0f\n", n, C, lf / C, md / C, ks.size(), tl, fail, sum / max<size_t>(1, ks.size()), Q(ks, .5), Q(ks, .9), Q(ks, 1), Q(nd, .5), Q(nd, .9)); }
