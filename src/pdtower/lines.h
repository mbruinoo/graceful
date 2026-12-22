// lines.h: every graceful line on 3..N slots, size by size, with a 16-bit word per line that may depend on the words of the lines its peels leave (peel = one leaf, or a true pair).
// The user writes  u16 word(Info&)  and gets counts per rooted tree. Used by rule.cpp and port.cpp. (tower.cpp is the older self-contained version of the same walk.)
#pragma once
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; typedef unsigned long long u64; typedef unsigned u32; typedef unsigned char u8; typedef unsigned short u16;
static inline u64 mix(u64 x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }
struct St { vector<u64> bm; vector<u32> rk; vector<u16> w; }; static St S[20]; static u64 W[20][20];
static inline u64 idx(const int* a, int m) { u64 r = 0; for (int d = 1; d < m; d++) r += a[d] * W[m][d]; return r; }
static inline u32 slot(int m, u64 i) { const St& s = S[m]; return s.rk[i >> 6] + __builtin_popcountll(s.bm[i >> 6] & ((1ULL << (i & 63)) - 1)); }
static inline bool take(const int* a, int m, u32 D, int* b) { int c = __builtin_popcount(D), r = m - c; u32 u = 0; for (int d = 1; d < m; d++) { int x = a[d], y = x + d; if ((D >> x | D >> y) & 1) continue; int nx = x - __builtin_popcount(D & ((1u << x) - 1)), l = y - __builtin_popcount(D & ((1u << y) - 1)) - nx; if (u >> l & 1) return false; u |= 1u << l; b[l] = nx; } return true; }
static string str(const int* a, int m) { vector<vector<int>> g(m); for (int d = 1; d < m; d++) g[a[d]].push_back(a[d] + d), g[a[d] + d].push_back(a[d]); function<string(int, int)> f = [&](int x, int p) { vector<string> k; for (int y : g[x]) if (y != p) k.push_back(f(y, x)); sort(k.begin(), k.end()); string s = "("; for (auto& t : k) s += t; return s + ")"; }; return f(0, -1); }
struct Peel { int c1, c2, r; u32 D; u16 w; }; // classes of the leaves taken off, how many, which slots, word of the rest
struct Info { int m, d0, nl, nc, np; int a[20], ord[20], par[20], dep[20], sz[20], dg[20], lf[20], cl[20], cx[20]; u32 adj[20]; u64 h[20], orb[20], co[20]; Peel p[200]; bool star; // cx[c] = one leaf of class c
  void tree() { memset(adj, 0, sizeof adj); for (int d = 1; d < m; d++) adj[a[d]] |= 1u << (a[d] + d), adj[a[d] + d] |= 1u << a[d]; int q = 1; ord[0] = 0; par[0] = -1; dep[0] = 0; for (int i = 0; i < q; i++) { int x = ord[i]; dg[x] = __builtin_popcount(adj[x]); for (u32 r = adj[x]; r; r &= r - 1) { int y = __builtin_ctz(r); if (y != par[x]) par[y] = x, dep[y] = dep[x] + 1, ord[q++] = y; } }
    u64 s[20] = {0}; for (int i = 0; i < m; i++) sz[i] = 1; for (int i = m - 1; i >= 0; i--) { int x = ord[i]; h[x] = mix(s[x] + 77); if (x) s[par[x]] += mix(h[x] * 3 + 1), sz[par[x]] += sz[x]; }
    d0 = dg[0]; star = d0 == m - 1; nl = nc = 0; orb[0] = 1; for (int i = 1; i < m; i++) { int x = ord[i]; orb[x] = mix(orb[par[x]] * 5 + h[x]); if (dg[x] == 1) { int c = 0; while (c < nc && co[c] != orb[x]) c++; if (c == nc) cx[nc] = x, co[nc++] = orb[x]; cl[nl] = c; lf[nl++] = x; } } }
  void peels() { np = 0; u32 one = 0; int b[20]; auto add = [&](int i, int j) { u32 D = 1u << lf[i] | 1u << lf[j]; if (!take(a, m, D, b)) return false; int r = m - (i == j ? 1 : 2); p[np++] = {cl[i], cl[j], m - r, D, r < 2 ? (u16)0xffff : S[r].w[slot(r, idx(b, r))]}; return true; };
    for (int i = 0; i < nl; i++) if (add(i, i)) one |= 1u << i; for (int i = 0; i < nl; i++) if (!(one >> i & 1)) for (int j = 0; j < i; j++) if (!(one >> j & 1)) add(i, j); } };
struct Rec { long n = 0, c[16] = {0}; int dv = 0; int a[20]; int nc = 0; u64 co[20]; u16 fl[20]; u16& at(u64 k) { int i = 0; while (i < nc && co[i] != k) i++; if (i == nc) co[nc++] = k, fl[i] = 0; return fl[i]; } };
u16 word(Info& I, u16* cls); // cls[c]: 16 flags per leaf class, or-ed over all lines of the tree
struct Wk { int m, pass; Info I; int* a = I.a; unordered_map<u64, Rec> T;
  void line() { if (!pass) { u64 i = idx(a, m); __atomic_fetch_or(&S[m].bm[i >> 6], 1ULL << (i & 63), __ATOMIC_RELAXED); return; } I.m = m; I.tree(); I.peels(); u16 cf[20] = {0}; u16 w = word(I, cf); if (pass == 1) S[m].w[slot(m, idx(a, m))] = w;
    Rec& R = T[I.h[0]]; if (!R.n++) memcpy(R.a, a, sizeof R.a), R.dv = I.d0; for (int e = 0; e < 16; e++) R.c[e] += w >> e & 1; for (int c = 0; c < I.nc; c++) R.at(I.co[c]) |= cf[c]; }
  void rec(int d, const u32* c) { if (!d) { line(); return; } for (int x = 0; x + d < m; x++) { int y = x + d; if (c[x] >> y & 1) continue; u32 n[20], u = c[x] | c[y]; memcpy(n, c, 4 * m); for (u32 r = u; r; r &= r - 1) n[__builtin_ctz(r)] = u; a[d] = x; rec(d - 1, n); } }
  void start(const vector<int>& t) { u32 c[20]; for (int i = 0; i < m; i++) c[i] = 1u << i; int d = m - 1; for (int x : t) { int y = x + d; if (c[x] >> y & 1) return; u32 u = c[x] | c[y]; for (u32 r = u; r; r &= r - 1) c[__builtin_ctz(r)] = u; a[d--] = x; } rec(d, c); } };
static unordered_map<u64, Rec> size_(int m, bool keep) { if (!W[2][1]) for (int m = 2; m < 20; m++) { u64 w = 1; for (int d = m - 1; d >= 1; d--) W[m][d] = w, w *= m - d; W[m][0] = w; }
  vector<vector<int>> ts{{}}; for (int d = m - 1; d > max(0, m - 6); d--) { vector<vector<int>> t2; for (auto& t : ts) for (int x = 0; x + d < m; x++) { auto q = t; q.push_back(x); t2.push_back(q); } ts = t2; }
  vector<Wk> w(4); auto run = [&](int pass) { atomic<size_t> nx{0}; vector<thread> th; for (int k = 0; k < 4; k++) th.emplace_back([&, k] { w[k].a = w[k].I.a; w[k].m = m; w[k].pass = pass; size_t i; while ((i = nx++) < ts.size()) w[k].start(ts[i]); }); for (auto& t : th) t.join(); };
  if (m > 4) S[m - 3] = St(); if (keep) { S[m].bm.assign((W[m][0] >> 6) + 1, 0); run(0); S[m].rk.resize(S[m].bm.size()); u32 r = 0; for (size_t i = 0; i < S[m].bm.size(); i++) S[m].rk[i] = r, r += __builtin_popcountll(S[m].bm[i]); S[m].w.assign(r, 0); run(1); } else run(2);
  unordered_map<u64, Rec> T; for (auto& k : w) for (auto& p : k.T) { Rec &R = T[p.first], &Q = p.second; if (!R.n) memcpy(R.a, Q.a, sizeof R.a), R.dv = Q.dv; R.n += Q.n; for (int e = 0; e < 16; e++) R.c[e] += Q.c[e]; for (int e = 0; e < Q.nc; e++) R.at(Q.co[e]) |= Q.fl[e]; } return T; }
