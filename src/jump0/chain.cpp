// chain MODE FAMILY n count seed [seconds per tree] [noise per mille] [Q = most lengths missing at once in a walk] [-v]     MODE: walk | direct
// Builds a graceful labelling of a tree with v on slot 0 by a random chain: a loose node goes where one of its edges gets a missing length;
// whoever sits there, and whoever else has a length it needs, becomes loose.  walk: from the star at v, one leaf of v at a time to its true
// place, a chain after each step (n never changes; every labelling between chains is checked from the definition).  direct: only the target tree, from an empty line.
// FAMILY as in walk.cpp.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; static mt19937_64 rng;
static inline int rnd(int k) { return (rng() >> 33) % k; }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
double TL = 30; int noise = 20, Q = 4; bool verb = false;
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
  int n, N; vector<V> ad; V pos, at, li, ml; vector<array<int,2>> used; V loose, miss; vector<long> tabu; long moves = 0; long tch = 0;
  void init(int n_) { n = n_; N = n - 1; ad.assign(n, {}); pos.assign(n, -1); at.assign(n, -1); li.assign(n, -1); ml.assign(n, -1); used.assign(n, {-1, -1}); tabu.assign(n, 0); }
  void addm(int d) { ml[d] = miss.size(); miss.push_back(d); } void delm(int d) { int i = ml[d]; miss[i] = miss.back(); ml[miss[i]] = i; miss.pop_back(); ml[d] = -1; }
  void addl(int x) { li[x] = loose.size(); loose.push_back(x); } void dell(int x) { int i = li[x]; loose[i] = loose.back(); li[loose[i]] = i; loose.pop_back(); li[x] = -1; }
  void off(int z) { for (int w : ad[z]) if (pos[w] >= 0) { int d = abs(pos[w] - pos[z]); used[d] = {-1, -1}; addm(d); } at[pos[z]] = -1; pos[z] = -1; addl(z); }
  int pd(int z) { int e = 0; for (int w : ad[z]) e += pos[w] >= 0; return e; }
  // cost of putting u on s: edges lost minus edges won; -1000 = not allowed. Victims are collected in vic.
  int cost(int u, int s, V& vic) { vic.clear(); int z = at[s]; if (z == 0) return 1000; if (z > 0) vic.push_back(z); int won = 0; static V seen; seen.clear();
    for (int w : ad[u]) if (pos[w] >= 0 && w != z) { int d = abs(pos[w] - s); for (int q : seen) if (q == d) return 1000; seen.push_back(d); won++; auto e = used[d]; if (e[0] >= 0) { int x = e[0], y = e[1]; if (find(vic.begin(), vic.end(), x) != vic.end() || find(vic.begin(), vic.end(), y) != vic.end()) continue; // edge x-y holds this length: one end goes
          int g = x == 0 ? y : y == 0 ? x : ad[x].size() < ad[y].size() ? x : ad[y].size() < ad[x].size() ? y : rnd(2) ? x : y; if (g == w) g = (g == x ? y : x); if (g == 0 || g == w) return 1000; bool nb = find(ad[u].begin(), ad[u].end(), g) != ad[u].end(); if (nb) return 1000; vic.push_back(g); } }
    int lost = 0; for (size_t i = 0; i < vic.size(); i++) { for (int w : ad[vic[i]]) if (pos[w] >= 0) { bool dup = false; for (size_t j = 0; j < i; j++) dup |= vic[j] == w; lost += !dup; } } return lost - won; }
  void put(int u, int s, const V& vic) { for (int g : vic) off(g); dell(u); pos[u] = s; at[s] = u; for (int w : ad[u]) if (pos[w] >= 0) { int d = abs(pos[w] - s); used[d] = {u, w}; delm(d); } }
  bool run(double tend, long maxm) { int QQ = max(Q, (int)miss.size());  V vic, bv; int stuck = 0; long lim = moves + maxm; while (!loose.empty()) { if (++moves > lim || ((moves & 1023) == 0 && now() > tend)) return false;
      int u = -1; for (int t = 0; t < 6; t++) { int x = loose[rnd(loose.size())]; if (pd(x)) { u = x; break; } } if (u < 0) { for (int x : loose) if (pd(x)) { u = x; break; } } if (u < 0) return false; // cannot happen: v is always placed
      if ((int)miss.size() < QQ && rnd(100) < 8) { int z = 1 + rnd(n - 1); if (pos[z] >= 0 && (int)miss.size() + pd(z) <= QQ) off(z); } if (!pd(u)) continue; int best = 999, bs = -1, tie = 0; bool wild = rnd(1000) < noise; for (int w : ad[u]) if (pos[w] >= 0) { int k = miss.size(), st = rnd(k), lm = min(k, 24); for (int i = 0; i < lm; i++) { int m = miss[(st + i) % k]; for (int sg = -1; sg <= 1; sg += 2) { int s = pos[w] + sg * m; if (s < 1 || s > N) continue; int z = at[s]; if (z >= 0 && tabu[z] > moves && !wild) continue; int co = cost(u, s, vic); if (co >= 1000 || (int)miss.size() + co > QQ) continue; if (wild) co = rnd(3); 
              if (co < best) best = co, bs = s, bv = vic, tie = 1; else if (co == best && rnd(++tie) == 0) bs = s, bv = vic; } } if (rnd(2)) break; }
      if (bs < 0) { // no seat: loosen a random neighbour in the line, so that the chain can go on
        int z = 1 + rnd(n - 1); if (pos[z] >= 0 && (int)miss.size() + pd(z) <= QQ) { off(z); continue; } int x = loose[rnd(loose.size())]; tabu[x] = 0; for (int w : ad[x]) tabu[w] = 0; if (++stuck > 20) { stuck = 0; QQ++; } else if (QQ > Q && rnd(4) == 0) QQ--; continue; }
      put(u, bs, bv); tabu[u] = moves + 3 + rnd(6 + (int)loose.size()); } return true; }
  bool graceful() { V p = pos, L(N + 1); sort(p.begin(), p.end()); for (int i = 0; i < n; i++) if (p[i] != i) return false; if (pos[0]) return false; int e = 0; for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) { int d = abs(pos[x] - pos[y]); if (L[d]++) return false; e++; }
    if (e != N) return false; V q = {0}; vector<char> s(n); s[0] = 1; for (size_t i = 0; i < q.size(); i++) for (int y : ad[q[i]]) if (!s[y]) s[y] = 1, q.push_back(y); return (int)q.size() == n; }
  V ends() { V r(N + 1); for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) r[abs(pos[x] - pos[y])] = min(pos[x], pos[y]); return r; }
};
int main(int c, char** a) {
  if (string(a[c - 1]) == "-v") verb = true, c--; bool walk = string(a[1]) == "walk"; string f = a[2]; int n0 = atoi(a[3]), C = atoi(a[4]), sd = atoi(a[5]); if (c > 6) TL = atof(a[6]); if (c > 7) noise = atoi(a[7]); if (c > 8) Q = atoi(a[8]);
  int good = 0; vector<double> ts, ch; V fails; long mv = 0; map<int, pair<double,int>> by; double tt = 0;
  for (int c0 = 0; c0 < C; c0++) { rng.seed(sd * 1000003ull + c0); auto T = family(f, n0); int n = T.size(); V par(n, -1); for (int x = 1; x < n; x++) for (int y : T[x]) if (y < x) par[x] = y;
    S s; s.init(n); double t0 = now(); bool ok = true; int left = 0;
    if (!walk) { s.ad = T; s.pos[0] = 0; s.at[0] = 0; for (int d = 1; d < n; d++) s.addm(d); for (int x = 1; x < n; x++) s.addl(x); ok = s.run(t0 + TL, 1l << 60); left = s.miss.size(); }
    else { for (int x = 1; x < n; x++) s.ad[0].push_back(x), s.ad[x].push_back(0), s.used[x] = {x, 0}; iota(s.pos.begin(), s.pos.end(), 0); s.at = s.pos; V todo; for (int x = 1; x < n; x++) if (par[x]) todo.push_back(x); size_t i = 0;
      for (; i < todo.size(); i++) { int x = todo[i], p = par[x]; V be = s.ends(); // waiting leaves of v are alike: take the one whose slot fits at once if there is one, else a random one
        int y = x; { V lv, now_; for (int q = x; q < n; q++) if (s.ad[q].size() == 1 && s.ad[q][0] == 0 && par[q]) { lv.push_back(q); if (s.pos[p] == 2 * s.pos[q]) now_.push_back(q); } y = now_.size() ? now_[0] : lv[rnd(lv.size())]; }
        swap(s.pos[x], s.pos[y]); s.at[s.pos[x]] = x; s.at[s.pos[y]] = y; s.used[s.pos[x]] = {x, 0}; s.used[s.pos[y]] = {y, 0};
        int d = s.pos[x]; s.used[d] = {-1, -1}; s.addm(d); auto& v = s.ad[0]; v.erase(find(v.begin(), v.end(), x)); s.ad[x] = {p}; s.ad[p].push_back(x);
        if (s.pos[p] == 2 * d) { int e = abs(d - s.pos[p]); s.used[e] = {x, p}; s.delm(e); } else { s.at[d] = -1; s.pos[x] = -1; s.addl(x); if (!s.run(t0 + TL, 1l << 60)) { ok = false; break; } }
        if (!s.graceful()) { puts("BAD LABELLING"); return 1; } V af = s.ends(); int k = 0; for (int j = 1; j < n; j++) k += af[j] != be[j]; auto& b = by[10 * i / todo.size()]; b.first += k; b.second++; if (verb) printf("step %zu/%zu changed %d t %.2f\n", i + 1, todo.size(), k, now() - t0); }
      left = todo.size() - i; }
    double t = now() - t0; tt += t; mv += s.moves; if (ok) { if (!s.graceful()) { puts("BAD LABELLING"); return 1; } for (int x = 0; x < n; x++) { V u = s.ad[x], v = T[x]; sort(u.begin(), u.end()); sort(v.begin(), v.end()); if (u != v) { puts("WRONG TREE"); return 1; } } good++; ts.push_back(t); } else fails.push_back(left); }
  sort(ts.begin(), ts.end()); printf("%s %s n %d Q %d: built %d of %d, median time %.2f s, moves/s %.0fk", a[1], f.c_str(), n0, Q, good, C, ts.size() ? ts[ts.size() / 2] : -1, mv / tt / 1000); if (walk) { printf(" | edges changed per step, by tenth:"); for (auto& b : by) printf(" %.1f", b.second.first / b.second.second); } if (fails.size()) { printf(walk ? " | leaves left:" : " | lengths missing:"); for (int x : fails) printf(" %d", x); } puts(""); }
