// All graceful labellings of trees on slots 0..N (N = n-1), v = the node on slot 0. State: p[k] = left end of the edge of length k.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef unsigned char u8;
struct P { u8 p[16]; };
struct Space {
  int n, N, cap, minv;                       // cap: most edges at any node; minv: fewest edges at v
  vector<u64> code;                          // sorted, 4 bits per length, longest first = enumeration order
  void dec(u64 c, P& q) const { for (int k = 1; k <= N; k++) { q.p[k] = c & 15; c >>= 4; } }
  u64 enc(const P& q) const { u64 c = 0; for (int k = N; k >= 1; k--) c = c << 4 | q.p[k]; return c; }
  bool okdeg(const P& q) const { int d[17] = {0}; for (int k = 1; k <= N; k++) { d[q.p[k]]++; d[q.p[k] + k]++; }
    if (d[0] < minv) return false; for (int i = 0; i < n; i++) if (d[i] > cap) return false; return true; }
  void rec(int k, P& q, array<u8,16> c) {    // longest first, joining two components each time (Kotzig's Theorem 5: never stuck)
    if (!k) { if (okdeg(q)) code.push_back(enc(q)); return; }
    for (int i = 0; i + k <= N; i++) if (c[i] != c[i + k]) { auto d = c; u8 a = c[i], b = c[i + k]; for (int j = 0; j < n; j++) if (d[j] == b) d[j] = a; q.p[k] = i; rec(k - 1, q, d); }
  }
  void build(int n_, int cap_ = 99, int minv_ = 1) { n = n_; N = n - 1; cap = cap_; minv = minv_; P q; memset(&q, 0, sizeof q); array<u8,16> c; for (int i = 0; i < 16; i++) c[i] = i; rec(N, q, c); assert(is_sorted(code.begin(), code.end())); mkidx(); }
  vector<u32> idx; int sh;                   // bucket index on the top bits
  void mkidx() { sh = 0; int bits = 4 * N; int want = 20; sh = max(0, bits - want - 4); u64 top = (code.empty() ? 0 : code.back() >> sh) + 2; idx.assign(top + 1, 0); for (u64 c : code) idx[(c >> sh) + 1]++; for (size_t i = 1; i < idx.size(); i++) idx[i] += idx[i - 1]; }
  int find(u64 c) const { u64 b = c >> sh; if (b + 1 >= idx.size()) return -1; auto a = code.begin() + idx[b], z = code.begin() + idx[b + 1]; auto it = lower_bound(a, z, c); return it != z && *it == c ? int(it - code.begin()) : -1; }
  // f(k, i, code of neighbour): every jump; neighbours outside the space (degree limits) are passed too
  template<class F> void jumps(u64 c, F f) const {
    P q; dec(c, q); int ad[16] = {0}; for (int k = 1; k <= N; k++) { ad[q.p[k]] |= 1 << (q.p[k] + k); ad[q.p[k] + k] |= 1 << q.p[k]; }
    for (int k = 1; k < N; k++) { int a = q.p[k], b = a + k; int S = 1 << a, fr = S; ad[a] ^= 1 << b; 
      while (fr) { int g = 0; while (fr) { int x = __builtin_ctz(fr); fr &= fr - 1; g |= ad[x]; } fr = g & ~S; S |= g; }
      ad[a] ^= 1 << b; int m = (S ^ (S >> k)) & ((1 << (n - k)) - 1) & ~(1 << a);
      while (m) { int i = __builtin_ctz(m); m &= m - 1; f(k, i, (c & ~(15ull << (4 * (k - 1)))) | (u64)i << (4 * (k - 1))); } }
  }
};
// bracket code of the tree rooted at slot r, children sorted; the same number = the same rooted tree
struct Shape { int n, ad[16];
  Shape(const Space& s, u64 c) { n = s.n; memset(ad, 0, sizeof ad); P q; s.dec(c, q); for (int k = 1; k <= s.N; k++) { ad[q.p[k]] |= 1 << (q.p[k] + k); ad[q.p[k] + k] |= 1 << q.p[k]; } }
  pair<u64,int> f(int x, int p) const { pair<u64,int> ch[16]; int m = 0, a = ad[x]; if (p >= 0) a &= ~(1 << p); while (a) { int y = __builtin_ctz(a); a &= a - 1; ch[m++] = f(y, x); }
    sort(ch, ch + m, [](auto& u, auto& v) { return u.second != v.second ? u.second > v.second : u.first > v.first; }); u64 c = 1; int l = 1; for (int i = 0; i < m; i++) { c = c << ch[i].second | ch[i].first; l += ch[i].second; } return {c << 1, l + 1}; }
  u64 rooted(int r = 0) const { return f(r, -1).first; }
  u64 free() const { u64 b = 0; for (int r = 0; r < n; r++) b = max(b, rooted(r)); return b; }
  int deg(int x) const { return __builtin_popcount(ad[x]); } };
inline string name(u64 c) { string s; int b = 63 - __builtin_clzll(c); for (int i = b; i >= 0; i--) s += (c >> i & 1) ? '(' : ')'; return s; }
inline string arcs(const Space& s, u64 c) { P q; s.dec(c, q); string r; for (int k = s.N; k >= 1; k--) r += to_string(q.p[k]) + "-" + to_string(q.p[k] + k) + (k > 1 ? " " : ""); return r; }
