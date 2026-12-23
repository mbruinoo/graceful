// walk FAMILY n count seed [Kmax] [nodes per try] [seconds per tree] [-v]
// Builds a graceful labelling with v on slot 0 by walking at fixed size from the star at v: one leaf of v at a time goes to its true place,
// then a chain of displaced nodes repairs the labelling. Every labelling on the way is checked from the definition.
// FAMILY: rand (uniform labelled tree, v = node of largest degree), cub (random, at most 3 edges per node, v has 3), bin (balanced binary, v has 3),
//         spi (spider, 3-6 random legs), cat (caterpillar), path (path, v inside), lob (lobster), deg1 (random tree, v a leaf), file (edges from stdin, v = 0)
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; static mt19937_64 rng;
static int rnd(int k) { return rng() % k; }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
struct W {
  int n, N, W_ = 7; vector<V> ad; V pos, at; vector<char> lock, left; V miss, loose; long cnt, lim; double tend;
  void unplace(int z) { for (int w : ad[z]) if (pos[w] >= 0) miss.push_back(abs(pos[w] - pos[z])); at[pos[z]] = -1; pos[z] = -1; loose.push_back(z); }
  bool dfs(int K) {
    if (loose.empty()) return true; if ((int)miss.size() > K || ++cnt > lim) return false;
    int u = -1, bd = 0; size_t ui = 0; for (size_t i = 0; i < loose.size(); i++) { int d = 0; for (int w : ad[loose[i]]) d += pos[w] >= 0; if (d > bd) bd = d, u = loose[i], ui = i; }
    V cand; if (u < 0) { u = loose[0]; ui = 0; for (int s = 1; s <= N; s++) if (at[s] < 0) cand.push_back(s); }
    else { int w0 = -1; for (int w : ad[u]) if (pos[w] >= 0) { w0 = w; break; } for (int m : miss) { if (pos[w0] - m >= 1) cand.push_back(pos[w0] - m); if (pos[w0] + m <= N) cand.push_back(pos[w0] + m); } }
    for (size_t i = cand.size(); i > 1; i--) swap(cand[i - 1], cand[rnd(i)]);
    stable_sort(cand.begin(), cand.end(), [&](int a, int b) { return (at[a] < 0) > (at[b] < 0); });
    for (int s : cand) { int z = at[s]; if (z >= 0 && (lock[z] || (int)ad[z].size() > W_)) continue; if (z >= 0 && (int)miss.size() + (int)ad[z].size() > K) { int e = 0; for (int w : ad[z]) e += pos[w] >= 0; if ((int)miss.size() + e > K) continue; }
      V sm = miss, sl = loose; loose.erase(loose.begin() + ui); if (z >= 0) unplace(z); int zs = s; bool ok = true; int e = 0; for (int w : ad[u]) if (pos[w] >= 0) { int d = abs(pos[w] - s); auto it = find(miss.begin(), miss.end(), d); if (it == miss.end()) { ok = false; break; } miss.erase(it); e++; }
      if (ok) { pos[u] = s; at[s] = u; lock[u] = 1; if (dfs(K - e)) return true; lock[u] = 0; pos[u] = -1; at[s] = -1; }
      miss = sm; loose = sl; if (z >= 0) { pos[z] = zs; at[zs] = z; } if (cnt > lim) return false; }
    return false; }
  bool graceful() { V p = pos, L(N + 1); sort(p.begin(), p.end()); for (int i = 0; i < n; i++) if (p[i] != i) return false; if (pos[0]) return false; int e = 0; for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) { int d = abs(pos[x] - pos[y]); if (L[d]++) return false; e++; }
    if (e != N) return false; V q = {0}; vector<char> s(n); s[0] = 1; for (size_t i = 0; i < q.size(); i++) for (int y : ad[q[i]]) if (!s[y]) s[y] = 1, q.push_back(y); return (int)q.size() == n; }
  V ends() { V r(N + 1); for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) r[abs(pos[x] - pos[y])] = min(pos[x], pos[y]); return r; }
  // the nodes in L0 are loose; try with up to two more nodes taken off
  bool attempt(const V& first, int K, long budget) { V sp = pos, sa = at; cnt = 0; lim = budget; bool ok; 
    auto reset = [&] { pos = sp; at = sa; miss.clear(); loose.clear(); fill(lock.begin(), lock.end(), 0); lock[0] = 1; for (int z : first) if (pos[z] >= 0) unplace(z); };
    reset(); fixm(); ok = dfs(K); if (ok) return true; reset(); return false; }
  int xnode = -1, xold = -1; void fixm() {}
};
struct Step { int k; bool sh; };
int KM = 14; long NB = 2000000; double TL = 60; bool verb = false;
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
int main(int c, char** a) {
  if (string(a[c - 1]) == "-v") verb = true, c--; string f = a[1]; int n0 = atoi(a[2]), C = atoi(a[3]); int sd = atoi(a[4]); if (c > 5) KM = atoi(a[5]); if (c > 6) NB = atol(a[6]); if (c > 7) TL = atof(a[7]); int good = 0; map<int,int> H; double tt = 0; long shuf = 0, steps = 0; V fails; vector<double> ts; map<int, pair<double,int>> byq;
  for (int c0 = 0; c0 < C; c0++) { rng.seed(sd * 1000003ull + c0); auto T = family(f, n0); int n = T.size(); V par(n, -1); for (int x = 1; x < n; x++) for (int y : T[x]) if (y < x) par[x] = y; // nearest to v first
    W w; w.n = n; w.N = n - 1; w.ad.assign(n, {}); for (int x = 1; x < n; x++) w.ad[0].push_back(x), w.ad[x].push_back(0); w.pos.resize(n); iota(w.pos.begin(), w.pos.end(), 0); w.at = w.pos; w.lock.assign(n, 0); 
    double t0 = now(); bool okall = true; int done = 0; V todo; for (int x = 1; x < n; x++) if (par[x]) todo.push_back(x);
    for (int x : todo) { int p = par[x]; V before = w.ends(); auto rm = [&](int u, int z) { auto& v = w.ad[u]; v.erase(find(v.begin(), v.end(), z)); };
      bool ok = false; int tries = 0; 
      while (!ok) { // leaves of v that are still waiting are alike: any may play x
        V lv; for (int y = x; y < n; y++) if (w.ad[y].size() == 1 && w.ad[y][0] == 0 && par[y] != 0) lv.push_back(y); // y >= x still waiting
        int K0 = tries ? min(KM, 6 + tries) : 1; 
        for (int K = K0; K <= KM && !ok && now() - t0 < TL; K++) { // width 1..3
          for (int wd = 0; wd < 3 && !ok; wd++) { int reps = wd == 0 ? lv.size() : wd == 1 ? min(400, 2 * n) : min(600, 4 * n); if (K < 2 && wd) break; long b = NB / (reps * 20) + 50;
            for (int r = 0; r < reps && !ok; r++) { int y = wd ? lv[rnd(lv.size())] : lv[r]; swap(w.pos[x], w.pos[y]); w.at[w.pos[x]] = x; w.at[w.pos[y]] = y; int d = w.pos[x];
              V sp = w.pos, sa = w.at; rm(x, 0); rm(0, x); w.miss = {d}; w.loose.clear(); fill(w.lock.begin(), w.lock.end(), 0); w.lock[0] = 1; w.at[d] = -1; w.pos[x] = -1; w.loose = {x}; w.ad[x].push_back(p); w.ad[p].push_back(x);
              for (int e = 0; e < wd; e++) { int z; do z = 1 + rnd(n - 1); while (w.pos[z] < 0 || w.ad[z].size() > 3); w.unplace(z); if (w.loose.size() + 1 >= w.pos.size()) break; }
              w.cnt = 0; w.lim = b; if (w.dfs(K)) ok = true; else { w.pos = sp; w.at = sa; w.ad[x].pop_back(); w.ad[p].pop_back(); w.ad[x].push_back(0); w.ad[0].push_back(x); } } } }
        if (ok || now() - t0 >= TL) break; tries++; shuf++;
        // another labelling of the same tree: take three to five nodes off and refill, a few times
        for (int r = 0; r < 30 * tries; r++) { V sp = w.pos, sa = w.at; fill(w.lock.begin(), w.lock.end(), 0); w.lock[0] = 1; w.miss.clear(); w.loose.clear(); int k = 2 + rnd(3); for (int e = 0; e < k; e++) { int z; do z = 1 + rnd(n - 1); while (w.pos[z] < 0 || w.ad[z].size() > 3); w.unplace(z); } w.cnt = 0; w.lim = 3000; if (!w.dfs(12)) w.pos = sp, w.at = sa; } }
      if (!ok) { okall = false; break; } if (!w.graceful()) { puts("BAD LABELLING"); return 1; } V af = w.ends(); int k = 0; for (int i = 1; i < n; i++) k += af[i] != before[i]; if (tries) k = 99; H[k]++; steps++; done++; int q = 10 * done / max<int>(1, todo.size()); if (!tries) byq[q].first += k, byq[q].second++; if (verb) printf("step %d k %d t %.2f\n", done, k, now() - t0); }
    double t = now() - t0; tt += t; if (okall) { for (int x = 1; x < n; x++) { V u = w.ad[x], v = T[x]; sort(u.begin(), u.end()); sort(v.begin(), v.end()); if (u != v) { puts("WRONG TREE"); return 1; } } good++; ts.push_back(t); if (verb) { for (int x : w.pos) printf("%d ", x); puts(""); } } else fails.push_back(todo.size() - done); }
  sort(ts.begin(), ts.end()); long tot = 0, kk = 0; for (auto& h : H) if (h.first < 99) tot += h.second, kk += (long)h.first * h.second; printf("%s n %d: built %d of %d, median time %.2f s, mean repair %.2f, steps %ld, steps needing a reshuffle %d |", f.c_str(), n0, good, C, ts.size() ? ts[ts.size() / 2] : -1, kk / (double)max(1l, tot), steps, H.count(99) ? H[99] : 0); for (auto& h : H) if (h.first < 99) printf(" %d:%.1f%%", h.first, 100. * h.second / steps); printf(" | by tenth of the way:"); for (auto& b : byq) printf(" %.1f", b.second.first / b.second.second); if (fails.size()) { printf(" | leaves left when stopped:"); for (int x : fails) printf(" %d", x); } puts(""); }
