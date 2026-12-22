// pd.h: graceful lines as arrays, the PD test, hashing of rooted trees. A line on m slots is a[1..m-1]: the bracket of length d is (a[d], a[d]+d). v is on slot 0.
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32;
static inline u64 mix(u64 x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }
struct Line { int m; int a[33]; };
static inline u64 key(const Line& L) { u64 k = 0; for (int d = 1; d < L.m; d++) k |= (u64)L.a[d] << (4 * (d - 1)); return k; }
static inline Line unkey(u64 k, int m) { Line L; L.m = m; for (int d = 1; d < m; d++) L.a[d] = k >> (4 * (d - 1)) & 15; return L; }
// everything about one line: parents, degrees, leaves, orbits under symmetries fixing slot 0
struct Info { int m, par[33], deg[33], pd[33], ord[33], nl, lf[33]; u64 h[33], orb[33]; u32 adj[33];
  void build(const Line& L) { m = L.m; for (int i = 0; i < m; i++) adj[i] = 0, deg[i] = 0; for (int d = 1; d < m; d++) { int x = L.a[d], y = x + d; adj[x] |= 1u << y; adj[y] |= 1u << x; deg[x]++; deg[y]++; } int q = 0; ord[q++] = 0; par[0] = -1; pd[0] = 0; for (int i = 0; i < q; i++) { int x = ord[i]; for (u32 r = adj[x]; r; r &= r - 1) { int y = __builtin_ctz(r); if (y != par[x]) par[y] = x, pd[y] = abs(y - x), ord[q++] = y; } }
    u64 s[33] = {0}; for (int i = m - 1; i >= 0; i--) { int x = ord[i]; h[x] = mix(s[x] + 77); if (x) s[par[x]] += mix(h[x] * 3 + 1); } orb[0] = 1; nl = 0; for (int i = 1; i < m; i++) { int x = ord[i]; orb[x] = mix(orb[par[x]] * 5 + h[x]); if (deg[x] == 1) lf[nl++] = x; } }
  bool maxroot() const { for (int i = 1; i < m; i++) if (deg[i] > deg[0]) return false; return true; }
  string str(int x = 0) const { vector<string> k; for (u32 r = adj[x]; r; r &= r - 1) { int y = __builtin_ctz(r); if (y != par[x]) k.push_back(str(y)); } sort(k.begin(), k.end(), [](const string& a, const string& b) { return a.size() != b.size() ? a.size() < b.size() : a < b; }); string s = "("; for (auto& q : k) s += q; return s + ")"; } };
// remove a set D of leaves and close up; true iff the rest is graceful, R = the rest
static inline bool take(const Line& L, const Info& I, u32 D, Line& R) { int c = __builtin_popcount(D); R.m = L.m - c; u32 u = 0; for (int d = 1; d < L.m; d++) { int x = L.a[d], y = x + d; if ((D >> x & 1) || (D >> y & 1)) continue; int nx = x - __builtin_popcount(D & ((1u << x) - 1)), ny = y - __builtin_popcount(D & ((1u << y) - 1)), e = ny - nx; if (u >> e & 1) return false; u |= 1u << e; R.a[e] = nx; } return true; }
// clean set (README 29): every bracket passes over exactly as many dots of D as it has shorter D-brackets
static inline bool clean(const Line& L, const Info& I, u32 D) { int r = 0; for (int d = 1; d < L.m; d++) { int x = L.a[d], y = x + d; u32 in = D & (((1u << y) - 1) & ~((2u << x) - 1)); if (__builtin_popcount(in) != r) return false; if ((D >> x & 1) || (D >> y & 1)) r++; } return true; }
// peels: singles one[], true pairs; PD = every leaf orbit served
struct Peel { u32 one = 0; vector<pair<int, int>> pr; bool pd = false; int miss = 0; };
static inline void peel(const Line& L, const Info& I, Peel& P, bool all = false) { P.one = 0; P.pr.clear(); Line R; for (int i = 0; i < I.nl; i++) if (take(L, I, 1u << I.lf[i], R)) P.one |= 1u << I.lf[i];
  u32 g = P.one; auto miss = [&] { int c = 0; for (int i = 0; i < I.nl; i++) { bool ok = false; for (int j = 0; j < I.nl; j++) if (I.orb[I.lf[j]] == I.orb[I.lf[i]] && (g >> I.lf[j] & 1)) { ok = true; break; } if (!ok) c++; } return c; };
  if (all || miss()) for (int i = 0; i < I.nl; i++) for (int j = 0; j < i; j++) { int y = I.lf[i], z = I.lf[j]; if ((P.one >> y & 1) || (P.one >> z & 1)) continue; if (take(L, I, 1u << y | 1u << z, R)) { P.pr.push_back({y, z}); g |= 1u << y | 1u << z; } } P.miss = miss(); P.pd = !P.miss; }
// remove nodes one after the other: a leaf goes with its bracket, a node of degree 2 (not v) is smoothed (its neighbours are joined). At most 2 nodes. False if the rest is not graceful
static inline bool cut(const Line& L, const Info& I, int x, int y, Line& R) { int E[33][2], e = 0; bool dead[33] = {0}; int dg[33]; for (int i = 0; i < L.m; i++) dg[i] = I.deg[i]; for (int d = 1; d < L.m; d++) E[e][0] = L.a[d], E[e++][1] = L.a[d] + d; u32 D = 0; for (int z : {x, y}) { if (z < 0) continue; int f = -1, g = -1; for (int i = 0; i < e; i++) if (!dead[i] && (E[i][0] == z || E[i][1] == z)) (f < 0 ? f : g) = i; if (f < 0) return false; int o = E[f][0] == z ? E[f][1] : E[f][0]; if (g < 0) dead[f] = true, dg[o]--; else { int q = E[g][0] == z ? E[g][1] : E[g][0]; dead[g] = true; E[f][0] = min(o, q); E[f][1] = max(o, q); } D |= 1u << z; }
  R.m = L.m - __builtin_popcount(D); u32 u = 0; for (int i = 0; i < e; i++) if (!dead[i]) { int a = E[i][0], b = E[i][1]; a -= __builtin_popcount(D & ((1u << a) - 1)); b -= __builtin_popcount(D & ((1u << b) - 1)); int l = b - a; if (u >> l & 1) return false; u |= 1u << l; R.a[l] = a; } return true; }
