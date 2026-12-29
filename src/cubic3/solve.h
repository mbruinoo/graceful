// Trees of the class as words, and the search for a sum labelling (= alpha-labelling).
// A word is read along the spine after the first end leaf (the cap).  Letters: e nothing; else one branch, whose root has
// children with 0 (L), 1 (P) or 2 (F) leaves:  a -, b L, c LL, d P, f F, g LP, h LF, i PP, j PF, k FF.
// Node order: for each letter the spine node, the branch root, then each child followed by its leaves.
#pragma once
#include <bits/stdc++.h>
#include <atomic>
#include <mutex>
#include <thread>
using namespace std; typedef unsigned __int128 U;
static const int NL = 11; static const char *LT = "eabcdfghijk";
static const int WT[NL] = {1,2,3,4,4,5,5,6,6,7,8};
static const vector<int> CH[NL] = {{},{},{0},{0,0},{1},{2},{0,1},{0,2},{1,1},{1,2},{2,2}};
static int lid(char c) { const char *p = strchr(LT, c); assert(p && c); return p - LT; }
static int nodes(const string &w) { int n = 0; for (char c : w) n += WT[lid(c)]; return n; }
static int hi_(U x) { unsigned long long h = x >> 64; return h ? 127 - __builtin_clzll(h) : 63 - __builtin_clzll((unsigned long long)x); }
static int lo_(U x) { unsigned long long l = (unsigned long long)x; return l ? __builtin_ctzll(l) : 64 + __builtin_ctzll((unsigned long long)(x >> 64)); }
struct Tree {
  vector<vector<int>> a; vector<int> col, par, hs; int n = 0, N[2] = {0,0}, first = -1, last = -1;
  int nw(int u) { a.push_back({}); int c = u < 0 ? 0 : 1 - col[u]; par.push_back(u); if (u >= 0) a[u].push_back(n), a[n].push_back(u); col.push_back(c); N[c]++; return n++; }
  // cap = true: the first end leaf stands before the word
  Tree(const string &w, bool cap) { int prev = cap ? nw(-1) : -1; for (char ch : w) { int l = lid(ch); int s = nw(prev); if (first < 0) first = s; prev = last = s; if (l) { int r = nw(s); for (int k : CH[l]) { int x = nw(r); while (k--) nw(x); } } } if (last < 0) first = last = 0; shapes(); }
  void shapes() { static map<vector<int>,int> id; static mutex mu; hs.assign(n, 0); for (int v = n - 1; v >= 0; v--) { vector<int> k; for (int u : a[v]) if (u != par[v]) k.push_back(hs[u]); sort(k.begin(), k.end()); lock_guard<mutex> g(mu); auto it = id.find(k); if (it == id.end()) it = id.emplace(k, id.size() + 1).first; hs[v] = it->second; } }
};
struct Search {
  const Tree &t; vector<int> f, cnt, at[2]; U left = 0; long nd = 0, lim = 0; mt19937 r{1}; bool rnd = false; int fix1 = -1, fix2 = -1;
  Search(const Tree &t) : t(t) {}
  void mark(int v, int d) { for (; v >= 0; v = t.par[v]) cnt[v] += d; }
  bool set(int v, int x) { if (at[t.col[v]][x] >= 0) return false; U m = 0; for (int u : t.a[v]) if (f[u] >= 0) { if (f[u] + x > 126) return false; U b = (U)1 << (f[u] + x); if (!(left & b) || (m & b)) return false; m |= b; } f[v] = x; at[t.col[v]][x] = v; left &= ~m; mark(v, 1); return true; }
  void un(int v, U o) { at[t.col[v]][f[v]] = -1; f[v] = -1; left = o; mark(v, -1); }
  struct Mv { int v, x, w, y; };
  bool fits(int v, int x) { U m = 0; for (int u : t.a[v]) if (f[u] >= 0) { int z = f[u] + x; if (z > 126) return false; U b = (U)1 << z; if (!(left & b) || (m & b)) return false; m |= b; } return true; }
  void from(int w, int z, vector<Mv> &o, int pv, int px) { int seen[8]; int ns = 0; for (int v : t.a[w]) if (f[v] < 0) {
      if (t.par[v] == w && !cnt[v] && v != fix1 && v != fix2) { bool d = false; for (int i = 0; i < ns; i++) if (seen[i] == t.hs[v]) d = true; if (d) continue; if (!fits(v, z)) continue; seen[ns++] = t.hs[v]; }
      else if (!fits(v, z)) continue;
      if (pv < 0) o.push_back({v, z, -1, 0}); else o.push_back({pv, px, v, z}); } }
  void moves(int s, vector<Mv> &o, size_t cut) { o.clear(); int lo = max(0, s - t.N[1] + 1), hi = min(t.N[0] - 1, s); for (int x = lo; x <= hi; x++) { int y = s - x, p = at[0][x], q = at[1][y]; if (p >= 0 && q >= 0) continue; if (p >= 0) from(p, y, o, -1, 0); else if (q >= 0) from(q, x, o, -1, 0); else for (int w = 0; w < t.n; w++) if (f[w] < 0 && !t.col[w] && fits(w, x)) { from(w, y, o, w, x); if (o.size() > cut) return; } if (o.size() > cut) return; } }
  bool rec() { if (!left) return true; if (++nd > lim) return false; int h = hi_(left), l = lo_(left); vector<Mv> A, B; moves(h, A, 1000); if (A.empty()) return false; if (l != h) { moves(l, B, A.size()); if (B.empty()) return false; if (B.size() < A.size()) A.swap(B); }
    if (rnd) shuffle(A.begin(), A.end(), r); for (auto &m : A) { U o = left; if (set(m.v, m.x)) { if (m.w < 0) { if (rec()) return true; } else { U o2 = left; if (set(m.w, m.y)) { if (rec()) return true; un(m.w, o2); } } un(m.v, o); } if (nd > lim) return false; } return false; }
  // p >= 0: the first spine node has number p;  q >= 0: the last spine node is q below the top of its colour.  1 found, 0 none, -1 undecided
  int run(int p, int q, long L, int tries, int seed = 0) { int z = q < 0 ? -1 : t.N[t.col[t.last]] - 1 - q; if (p >= 0 && p >= t.N[t.col[t.first]]) return 0; if (q >= 0 && z < 0) return 0; if (t.first == t.last && p >= 0 && q >= 0 && z != p) return 0;
    fix1 = p >= 0 ? t.first : -1; fix2 = q >= 0 ? t.last : -1;
    for (int k = seed; k < seed + tries; k++) { rnd = k > 0; r.seed(k); lim = L; nd = 0; f.assign(t.n, -1); cnt.assign(t.n, 0); at[0].assign(t.N[0], -1); at[1].assign(t.N[1], -1); left = t.n > 1 ? ((U)1 << (t.n - 1)) - 1 : 0;
      if (p >= 0 && !set(t.first, p)) return 0; if (q >= 0 && f[t.last] < 0 && !set(t.last, z)) return 0;
      if (!left) { for (int v = 0; v < t.n; v++) if (f[v] < 0) for (int x = 0; x < t.N[t.col[v]]; x++) if (at[t.col[v]][x] < 0) { set(v, x); break; } return 1; }
      if (rec()) return 1; if (nd <= lim) return 0; }
    return -1; }
};
// is f a sum labelling of t?
static bool valid(const Tree &t, const vector<int> &f) { vector<int> s; for (int c = 0; c < 2; c++) { vector<int> x; for (int v = 0; v < t.n; v++) if (t.col[v] == c) x.push_back(f[v]); sort(x.begin(), x.end()); for (size_t i = 0; i < x.size(); i++) if (x[i] != (int)i) return false; }
  for (int v = 1; v < t.n; v++) s.push_back(f[v] + f[t.par[v]]); sort(s.begin(), s.end()); for (size_t i = 0; i < s.size(); i++) if (s[i] != (int)i) return false; return true; }
static string canon(const Tree &t) { vector<int> deg(t.n); vector<int> layer; for (int v = 0; v < t.n; v++) { deg[v] = t.a[v].size(); if (deg[v] <= 1) layer.push_back(v); } int left = t.n;
  while (left > 2) { left -= layer.size(); vector<int> nx; for (int v : layer) for (int u : t.a[v]) if (--deg[u] == 1) nx.push_back(u); layer = nx; }
  function<string(int,int)> enc = [&](int v, int p) { vector<string> k; for (int u : t.a[v]) if (u != p) k.push_back(enc(u, v)); sort(k.begin(), k.end()); string s = "("; for (auto &x : k) s += x; return s + ")"; };
  string best; for (int c : layer) { string s = enc(c, -1); if (best.empty() || s < best) best = s; } return best; }
static bool parityword(const string &w) { // w = v e, the closing e included
  int k = w.size() - 1; if (k % 4 != 3) return false; for (int i = 0; i < k; i++) if (w[i] != ((i & 1) ? 'b' : 'e')) return false; return w[k] == 'e'; }
