// Second, independent program for DEG4.md: lobsters with at most 4 edges per node and no alpha-labelling.  No code and no table shared with blocks.cpp, tree.cpp, whole.cpp.
//   ./second N1 N2 [OUT]      every such lobster with N1..N2 nodes: one random search after another; what is left gets the complete search
//                             (over 21 nodes not the trees with the parity property: DEG4.md section 2 shows by hand that they have none).  OUT: the trees with none.
//   ./second tree "SHAPE"...  complete search for single trees, no random part.
// SHAPE: delete all leaves twice; what is left is a path (the core).  One group for each core node, joined by '-': the numbers of leaves on its branches (0 = a leaf itself),
//   e.g. 1.1.1 = the spider with three legs of 2 nodes.  Core ends need a branch with a leaf on it (two if the core is one node), so every tree has one shape up to reading it backwards:
//   the list needs no comparison of trees.  An empty core (star, two joined stars) is written *a and *a+b.
// SEARCH: colours X (k nodes) and Y (l nodes), numbers 0..k-1 and 0..l-1; m = k+l-1 edges, sums 0..m-1 once each (Y counted from the far side gives the alpha-labelling).
//   Sums are settled in the fixed order 0, m-1, 1, m-2, 2, ...: from both corners inwards.  State = who sits on each number, as arrays, copied on the way down.
//   Two choices that look the same from the numbers already given (64-bit hash of both halves of the tree at that edge) are tried once (complete search only).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <string>
#include <vector>
#include <algorithm>
#include <thread>
#include <atomic>
#include <mutex>
#include <fstream>
#include <sstream>
#include <iostream>
typedef uint64_t H; enum { MX = 40 };
static H mix(H x) { x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ull; x ^= x >> 27; x *= 0x94d049bb133111ebull; return x ^ (x >> 31); }
struct Tree { int n = 0, par[MX], side[MX], deg[MX], nb[MX][4]; int add(int p) { int v = n++; par[v] = p; deg[v] = 0; side[v] = p < 0 ? 0 : 1 - side[p]; if (p >= 0) nb[p][deg[p]++] = v, nb[v][deg[v]++] = p; return v; } };
typedef std::vector<std::vector<int>> Shape;
static Tree grow(const Shape &s, int star = -1, int star2 = -1) { Tree t; if (star >= 0) { int c = t.add(-1); for (int i = 0; i < star; i++) t.add(c); if (star2 >= 0) { int d = t.add(c); for (int i = 0; i < star2; i++) t.add(d); } return t; } int p = -1; for (auto &g : s) { p = t.add(p); for (int j : g) { int b = t.add(p); for (int i = 0; i < j; i++) t.add(b); } } return t; }   // parents come first
struct Rng { H s; uint32_t operator()() { s += 0x9e3779b97f4a7c15ull; return mix(s) >> 32; } };
struct St { signed char num[MX], at[2][MX]; };
struct Search { const Tree &t; int cnt[2] = {0,0}, m; int order[MX]; long steps = 0, cap; bool rnd; Rng r; St sol;
  Search(const Tree &T, long c, bool R, H seed) : t(T), m(T.n - 1), cap(c), rnd(R), r{seed} { for (int v = 0; v < t.n; v++) cnt[t.side[v]]++; for (int i = 0; i < m; i++) order[i] = i % 2 ? m - 1 - i / 2 : i / 2; }
  // number v with x: every edge to a numbered neighbour must have a sum that is still open
  bool fits(const St &s, uint64_t open, int v, int x, uint64_t &used) const { used = 0; for (int i = 0; i < t.deg[v]; i++) { int y = s.num[t.nb[v][i]]; if (y >= 0) { uint64_t b = 1ull << (x + y); if (!(open & b) || (used & b)) return false; used |= b; } } return true; }
  struct Mv { int a, x, b, y; H key; };
  bool go(const St &s, uint64_t open, int i) { while (i < m && !(open >> order[i] & 1)) i++; if (i == m) { sol = s; return true; } if (++steps > cap) return false; int q = order[i];
    H dn[MX], up[MX]; bool hashed = false; auto hash = [&] { hashed = true; H me[MX]; for (int v = 0; v < t.n; v++) me[v] = mix(77 + 2 * (s.num[v] + 1) + 1000 * t.side[v]), dn[v] = 0; for (int v = t.n - 1; v >= 0; v--) { dn[v] = mix(dn[v] + me[v]); if (t.par[v] >= 0) dn[t.par[v]] += mix(dn[v] ^ 0x5555); }
        for (int v = 0; v < t.n; v++) if (t.par[v] >= 0) { int p = t.par[v]; H z = me[p]; for (int j = 0; j < t.deg[p]; j++) { int u = t.nb[p][j]; if (u != v) z += mix((u == t.par[p] ? up[p] : dn[u]) ^ 0x5555); } up[v] = mix(z); } };
    std::vector<Mv> M; M.reserve(32); for (int x = std::max(0, q - cnt[1] + 1); x < cnt[0] && x <= q; x++) { int y = q - x, a = s.at[0][x], b = s.at[1][y]; uint64_t u; if (a >= 0 && b >= 0) continue;
      auto put = [&](int c, int cx, int d, int dy) { if (rnd) { M.push_back({c, cx, d, dy, 0}); return; } if (!hashed) hash(); H k = t.par[d] == c ? mix(dn[d]) + 3 * mix(up[d]) : mix(up[c]) + 3 * mix(dn[c]); k = mix(k + 64 * cx + dy); for (auto &z : M) if (z.key == k) return; M.push_back({c, cx, d, dy, k}); };    // half of the tree at d, half at c
      if (a >= 0) { for (int j = 0; j < t.deg[a]; j++) { int d = t.nb[a][j]; if (s.num[d] < 0 && fits(s, open, d, y, u)) put(a, x, d, y); } }
      else if (b >= 0) { for (int j = 0; j < t.deg[b]; j++) { int c = t.nb[b][j]; if (s.num[c] < 0 && fits(s, open, c, x, u)) put(c, x, b, y); } }
      else for (int c = 0; c < t.n; c++) if (!t.side[c] && s.num[c] < 0 && fits(s, open, c, x, u)) for (int j = 0; j < t.deg[c]; j++) { int d = t.nb[c][j]; uint64_t w; if (s.num[d] < 0 && fits(s, open, d, y, w) && !(u & w) && !((u | w) >> q & 1)) put(c, x, d, y); } }
    if (rnd) for (size_t j = M.size(); j > 1; j--) std::swap(M[j-1], M[r() % j]);
    for (auto &z : M) { St o = s; uint64_t op = open, u; if (o.num[z.a] < 0) { fits(o, op, z.a, z.x, u); op &= ~u; o.num[z.a] = z.x; o.at[0][z.x] = z.a; } if (o.num[z.b] < 0) { if (!fits(o, op, z.b, z.y, u)) continue; op &= ~u; o.num[z.b] = z.y; o.at[1][z.y] = z.b; } if (go(o, op, i + 1)) return true; if (steps > cap) return false; } return false; }
  int run() { St s; memset(&s, -1, sizeof s); return go(s, (1ull << m) - 1, 0) ? 1 : steps > cap ? -1 : 0; }
  bool good() const { int k = cnt[0]; std::vector<int> f(t.n), a(t.n), d(t.n); for (int v = 0; v < t.n; v++) { int x = sol.num[v]; if (x < 0) return false; f[v] = t.side[v] ? k + x : k - 1 - x; if (f[v] < 0 || f[v] >= t.n || a[f[v]]++ || (f[v] < k) != !t.side[v]) return false; } for (int v = 1; v < t.n; v++) { int e = abs(f[v] - f[t.par[v]]); if (!e || d[e]++) return false; } return true; } };   // labels 0..n-1 once, lengths 1..n-1 once, one colour below the other
static bool parity(const Tree &t) { int o[2] = {0,0}, c[2] = {0,0}, m = t.n - 1; for (int v = 0; v < t.n; v++) c[t.side[v]]++, o[t.side[v]] += t.deg[v] & 1; int s = m * (m - 1) / 2; for (int i = 0; i < 2; i++) { if (o[i] && o[i] != c[i]) return false; if (o[i]) s += c[i] * (c[i] - 1) / 2; } return s & 1; }
static std::string name(const Shape &s) { std::string o; for (size_t i = 0; i < s.size(); i++) { if (i) o += "-"; for (size_t j = 0; j < s[i].size(); j++) o += (j ? "." : "") + std::to_string(s[i][j]); if (s[i].empty()) o += "o"; } return o; }
static std::vector<std::vector<int>> groups(int most, int need) { std::vector<std::vector<int>> R; std::vector<int> g; auto rec = [&](auto &&f, int lo) -> void { int c = 0; for (int x : g) c += x > 0; if (c >= need) R.push_back(g); if ((int)g.size() < most) for (int j = lo; j < 4; j++) { g.push_back(j); f(f, j); g.pop_back(); } }; rec(rec, 0); return R; }
static int size(const std::vector<int> &g) { int s = 1; for (int j : g) s += 1 + j; return s; }
struct Tally { std::atomic<long> trees{0}, hard{0}, par{0}, oth{0}; std::mutex mu; std::vector<std::string> left; };
static void one(const Tree &t, const std::string &nm, Tally &T) { T.trees++; for (int tr = 0; tr < 200; tr++) { Search z(t, 100 + 5 * tr, true, 1000 + tr); if (z.run() == 1) { if (!z.good()) { puts("BAD"); exit(1); } return; } } bool p = parity(t); if (p && t.n > 21) { T.par++; std::lock_guard<std::mutex> g(T.mu); T.left.push_back(std::to_string(t.n) + " parity " + nm); return; } T.hard++; Search z(t, 1l << 60, false, 0); if (z.run() == 1) { if (!z.good()) { puts("BAD"); exit(1); } return; } (p ? T.par : T.oth)++; std::lock_guard<std::mutex> g(T.mu); T.left.push_back(std::to_string(t.n) + (p ? " parity " : " other ") + nm); }
static void all(int N, Tally &T) { auto E = groups(3, 1), I = groups(2, 0), S = groups(4, 2); if (N >= 3) { if (N - 1 <= 4) one(grow({}, N - 1), "*" + std::to_string(N - 1), T); for (int a = 1; a <= 3; a++) { int b = N - 2 - a; if (b >= a && b <= 3) one(grow({}, a, b), "*" + std::to_string(a) + "+" + std::to_string(b), T); } } for (auto &g : S) if (size(g) == N) one(grow({g}), name({g}), T);
  struct Job { int e, i; }; std::vector<Job> J; for (int e = 0; e < (int)E.size(); e++) for (int i = -1; i < (int)I.size(); i++) J.push_back({e, i}); std::atomic<size_t> it{0}; std::vector<std::thread> th; for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t j; while ((j = it++) < J.size()) { Shape s{E[J[j].e]}; int n = size(s[0]);
      auto end = [&](int n) { for (auto &g : E) if (n + size(g) == N) { s.push_back(g); Shape r(s.rbegin(), s.rend()); if (!(r < s)) one(grow(s), name(s), T); s.pop_back(); } };      // of a shape and its reverse only the smaller is kept
      auto rec = [&](auto &&f, int n) -> void { end(n); for (auto &g : I) if (n + size(g) + 3 <= N) { s.push_back(g); f(f, n + size(g)); s.pop_back(); } };
      if (J[j].i < 0) end(n); else { s.push_back(I[J[j].i]); n += size(s[1]); if (n < N) rec(rec, n); } } }); for (auto &x : th) x.join(); }
int main(int c, char **v) { if (c > 2 && !strcmp(v[1], "tree")) { std::vector<std::thread> th; for (int i = 2; i < c; i++) th.emplace_back([=] { Shape s; std::stringstream f(v[i]); std::string g; while (std::getline(f, g, '-')) { s.push_back({}); std::stringstream h(g); std::string x; if (g != "o") while (std::getline(h, x, '.')) s.back().push_back(atoi(x.c_str())); } Tree t = grow(s); Search z(t, 1l << 60, false, 0); int r = z.run(); printf("%d nodes %s: %s, %ld steps\n", t.n, v[i], r ? z.good() ? "alpha" : "BAD" : parity(t) ? "none (parity)" : "none", z.steps); fflush(stdout); }); for (auto &x : th) x.join(); return 0; }
  std::ofstream o; if (c > 3) o.open(v[3]); for (int n = atoi(v[1]); n <= atoi(v[2]); n++) { Tally T; all(n, T); std::sort(T.left.begin(), T.left.end()); for (auto &x : T.left) o << x << "\n"; o.flush(); printf("n=%d trees %ld, alpha %ld, none: parity %ld, other %ld (complete search needed for %ld)\n", n, (long)T.trees, (long)T.trees - T.par - T.oth, (long)T.par, (long)T.oth, (long)T.hard); fflush(stdout); } }
