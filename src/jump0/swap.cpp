// One move at a time: is there a labelling 0..n-1 of U with every length 1..n-1 used and e, f equally long? Longest length first, complete unless the step limit is hit.
// swap random n count seed limit | swap hubs m n seed limit stride (every disjoint move on m nodes, n-m leaves on one or two of its nodes, all splits)
#include "core.h"
struct U { int n; vector<array<int,2>> E; };  // E[0] = e, E[1] = f
struct Solver { int n, N; U u; vector<vector<int>> ad; vector<int> lab, at, len; vector<int> ln; long steps, lim; mt19937 rg; int par[64]; bool rnd; vector<int> cls;
  Solver(const U& u_, unsigned seed) : u(u_), rg(seed) { n = u.n; N = n - 1; ad.resize(n); for (int i = 0; i < (int)u.E.size(); i++) ad[u.E[i][0]].push_back(i), ad[u.E[i][1]].push_back(i); cls.assign(n, -1);
    for (int x = 0; x < n; x++) if (ad[x].size() == 1) cls[x] = u.E[ad[x][0]][0] ^ u.E[ad[x][0]][1] ^ x; } // leaves at one node are alike
  int oth(int i, int x) { return u.E[i][0] ^ u.E[i][1] ^ x; }
  bool put(int x, int p, vector<int>& done) { lab[x] = p; at[p] = x; for (int i : ad[x]) { int y = oth(i, x); if (lab[y] < 0) continue; int k = abs(lab[y] - p); if (i < 2) { int o = 1 - i; if (ln[o]) { if (ln[o] != k) return false; ln[i] = k; done.push_back(i); continue; } }
      if (len[k]) return false; len[k] = 1; ln[i] = k; done.push_back(i); } return true; }
  void undo(int x, int p, vector<int>& done) { for (int i : done) { int o = i < 2 ? 1 - i : -1; if (o >= 0 && ln[o]) { ln[i] = 0; } else { len[ln[i]] = 0; ln[i] = 0; } } lab[x] = -1; at[p] = -1; }
  int go() { if (++steps > lim) return -1; int only = -1, k; if (ln[0] && !ln[1]) only = 1, k = ln[0]; else if (ln[1] && !ln[0]) only = 0, k = ln[1]; else { k = N; while (k && len[k]) k--; if (!k) return 1; }
    vector<array<int,4>> mv; auto addu = [&](int x, int p, int y, int q) { mv.push_back({x, p, y, q}); };
    set<int> seen; for (int i = 0; i < (int)u.E.size(); i++) if (!ln[i] && (only < 0 || only == i)) { int a = u.E[i][0], b = u.E[i][1]; if (lab[a] < 0 && lab[b] >= 0) swap(a, b);
        if (lab[a] >= 0) { if (cls[b] >= 0) { int key = a; if (seen.count(key)) continue; seen.insert(key); } for (int q : {lab[a] - k, lab[a] + k}) if (q >= 0 && q <= N && at[q] < 0) addu(b, q, -1, 0); }
        else { int lf = cls[a] >= 0 ? a : cls[b] >= 0 ? b : -1; if (lf >= 0) { int key = 1000 + (a ^ b ^ lf); if (seen.count(key)) continue; seen.insert(key); }
          for (int p = 0; p + k <= N; p++) if (at[p] < 0 && at[p + k] < 0) addu(a, p, b, p + k), addu(b, p, a, p + k); } }
    if (rnd) { shuffle(mv.begin(), mv.end(), rg); stable_sort(mv.begin(), mv.end(), [&](auto& x, auto& y) { return (x[2] < 0) > (y[2] < 0); }); }
    int r = 0; for (auto& m : mv) { vector<int> d1, d2; bool ok = put(m[0], m[1], d1); if (ok && m[2] >= 0) { ok = put(m[2], m[3], d2); if (ok) r = go(); if (r == 1) return 1; undo(m[2], m[3], d2); } else if (ok) { r = go(); if (r == 1) return 1; } undo(m[0], m[1], d1); if (r < 0) return -1; } return 0; }
  // 1 found, 0 none exists, -1 gave up
  int run(long limit, int tries) { for (int t = 0; t < tries; t++) { lab.assign(n, -1); at.assign(n, -1); len.assign(n, 0); ln.assign(u.E.size(), 0); steps = 0; rnd = true; lim = t + 1 < tries ? min(limit, 2000L << (t / 8)) : limit; int r = go(); if (r >= 0) { if (r) verify(); return r; } } return -1; }
  void verify() { vector<int> s(n), l(n); for (int x : lab) { assert(x >= 0 && x < n && !s[x]); s[x] = 1; } for (size_t i = 1; i < u.E.size(); i++) { int k = abs(lab[u.E[i][0]] - lab[u.E[i][1]]); assert(k && !l[k]); l[k] = 1; } assert(abs(lab[u.E[0][0]] - lab[u.E[0][1]]) == abs(lab[u.E[1][0]] - lab[u.E[1][1]])); }
  string str() { string r = "e " + to_string(u.E[0][0]) + "-" + to_string(u.E[0][1]) + " f " + to_string(u.E[1][0]) + "-" + to_string(u.E[1][1]) + " rest"; for (size_t i = 2; i < u.E.size(); i++) r += " " + to_string(u.E[i][0]) + "-" + to_string(u.E[i][1]); return r; } };
// all disjoint moves on m nodes, up to likeness (from the labelled trees themselves)
static u64 mixx(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ull; x ^= x >> 27; x *= 0x81dadef4bc2dd44dull; return x ^ x >> 33; }
u64 ukey(const U& u) { int n = u.n; vector<u64> c(n, 1); for (int j = 0; j < 2; j++) for (int x : u.E[j]) c[x] += 100; for (int r = 0; r < n; r++) { vector<u64> d(n, 0); for (size_t i = 0; i < u.E.size(); i++) { u64 w = i < 2 ? 5 : 1; d[u.E[i][0]] += mixx(c[u.E[i][1]] * 7 + w); d[u.E[i][1]] += mixx(c[u.E[i][0]] * 7 + w); } for (int x = 0; x < n; x++) c[x] = mixx(c[x] * 3 + d[x]); } u64 s = 0; for (u64 x : c) s += mixx(x + 9); return s; }
vector<U> moves(int m) { Space s; s.build(m); map<u64,u64> rep; for (u64 c : s.code) rep.emplace(Shape(s, c).free(), c); vector<U> out; set<u64> seen; for (auto& r : rep) { P q; s.dec(r.second, q); for (int k = 1; k < m; k++) { int a = q.p[k], b = a + k; vector<int> c(m); iota(c.begin(), c.end(), 0); for (int j = 1; j < m; j++) if (j != k) { int x = c[q.p[j]], y = c[q.p[j] + j]; for (int& z : c) if (z == y) z = x; }
      for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) if (c[x] != c[y] && x != a && x != b && y != a && y != b) { U u; u.n = m; u.E = {{a, b}, {x, y}}; for (int j = 1; j < m; j++) if (j != k) u.E.push_back({q.p[j], q.p[j] + j}); if (seen.insert(ukey(u)).second) out.push_back(u); } } } return out; }
int main(int argc, char** argv) { string w = argv[1]; int found = 0, none = 0, gave = 0; auto t0 = chrono::steady_clock::now();
  if (w == "random") { int n = atoi(argv[2]), cnt = atoi(argv[3]); mt19937 rg(atoi(argv[4])); long lim = atol(argv[5]); double sec = argc > 6 ? atof(argv[6]) : 50; int done = 0;
    for (; done < cnt && chrono::duration<double>(chrono::steady_clock::now() - t0).count() < sec; done++) { U u; u.n = n; for (;;) { vector<int> pr(n - 2), dg(n, 1); for (int& x : pr) dg[x = rg() % n]++; vector<array<int,2>> E; set<int> L; for (int i = 0; i < n; i++) if (dg[i] == 1) L.insert(i); for (int x : pr) { int l = *L.begin(); L.erase(L.begin()); E.push_back({l, x}); if (--dg[x] == 1) L.insert(x); } E.push_back({*L.begin(), *L.rbegin()});
        int k = rg() % (n - 1); swap(E[0], E[k]); vector<int> c(n); iota(c.begin(), c.end(), 0); for (int j = 1; j < n - 1; j++) { int x = c[E[j][0]], y = c[E[j][1]]; for (int& z : c) if (z == y) z = x; } vector<array<int,2>> F; for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) if (c[x] != c[y] && x != E[0][0] && x != E[0][1] && y != E[0][0] && y != E[0][1]) F.push_back({x, y}); if (F.empty()) continue; u.E = E; u.E.insert(u.E.begin() + 1, F[rg() % F.size()]); break; }
      Solver S(u, rg()); int r = S.run(lim, 60); (r == 1 ? found : r == 0 ? none : gave)++; if (r == 0) printf("NONE n=%d %s\n", n, S.str().c_str()); if (getenv("DUMP")) { printf("L"); for (int x : S.lab) printf(" %d", x); printf(" E"); for (auto& e : u.E) printf(" %d-%d", e[0], e[1]); printf(" r=%d steps=%ld\n", r, S.steps); } }
    printf("random n=%d: tried %d, found %d, none exists %d, gave up %d, %.1f s\n", n, done, found, none, gave, chrono::duration<double>(chrono::steady_clock::now() - t0).count()); }
  else { int m = atoi(argv[2]), n = atoi(argv[3]); unsigned seed = atoi(argv[4]); long lim = atol(argv[5]); int st = argc > 6 ? atoi(argv[6]) : 1; auto V = moves(m); long id = 0; int a = n - m; set<u64> seen; vector<U> W; 
    for (auto& u : V) for (int x = 0; x < m; x++) for (int y = x; y < m; y++) for (int i = 0; i <= a; i++) { if (x == y && i) break; if (x != y && (i == 0 || i == a)) continue; if (id++ % st) continue; U t = u; t.n = n; for (int j = 0; j < a; j++) t.E.push_back({j < i ? x : y, m + j}); if (seen.insert(ukey(t)).second) W.push_back(t); }
    #pragma omp parallel for schedule(dynamic) reduction(+:found,none,gave)
    for (size_t i = 0; i < W.size(); i++) { Solver S(W[i], seed + i); int r = S.run(lim, 40); (r == 1 ? found : r == 0 ? none : gave)++; if (r != 1) { 
      #pragma omp critical
      printf("%s n=%d %s\n", r ? "GAVE UP" : "NONE", n, S.str().c_str()); } }
    printf("hubs core %d, n=%d: moves on core %zu, cases %zu, found %d, none exists %d, gave up %d, %.1f s\n", m, n, V.size(), W.size(), found, none, gave, chrono::duration<double>(chrono::steady_clock::now() - t0).count()); } }
