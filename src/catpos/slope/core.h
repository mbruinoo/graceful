// A' with a smaller slope: shared core. Words have up to 120 letters (128 bits), places and sums are 128-bit sets.
// Step i (from 0) is on side i%2; letter 1 = the step has a leaf, on the other side. Key of a short word = (1<<L)|bits.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32; typedef unsigned __int128 M;
inline int ctz(M x) { u64 l = x; return l ? __builtin_ctzll(l) : 64 + __builtin_ctzll((u64)(x >> 64)); }
inline int top(M x) { u64 h = x >> 64; return h ? 127 - __builtin_clzll(h) : 63 - __builtin_clzll((u64)x); }
inline int pop(M x) { return __builtin_popcountll((u64)x) + __builtin_popcountll((u64)(x >> 64)); }
inline M low(int k) { return k <= 0 ? M(0) : k >= 128 ? ~M(0) : (M(1) << k) - 1; }
inline M rng_(int a, int b) { return low(b) & ~low(a); } // a..b-1
inline u64 rev64(u64 x) { x = (x >> 1 & 0x5555555555555555ull) | (x & 0x5555555555555555ull) << 1; x = (x >> 2 & 0x3333333333333333ull) | (x & 0x3333333333333333ull) << 2; x = (x >> 4 & 0x0f0f0f0f0f0f0f0full) | (x & 0x0f0f0f0f0f0f0f0full) << 4; return __builtin_bswap64(x); }
inline M rv(M x, int k) { if (k <= 0) return 0; M r = (M(rev64((u64)x)) << 64) | rev64((u64)(x >> 64)); return r >> (128 - k); } // bit i -> bit k-1-i
struct W { int L = 0; M b = 0; bool at(int i) const { return b >> i & 1; } int n() const { return L + pop(b); }
  W sub(int i, int j) const { return {j - i, (b >> i) & low(j - i)}; } W rev() const { return {L, rv(b, L)}; }
  W add(int l) const { return {L + 1, b | M(l) << L}; } W cat(W r) const { return {L + r.L, b | r.b << L}; }
  void sides(int s[2]) const { s[0] = s[1] = 0; for (int i = 0; i < L; i++) { s[i & 1]++; if (at(i)) s[!(i & 1)]++; } }
  bool operator<(const W& o) const { return L != o.L ? L < o.L : b < o.b; }
  string str() const { string t; for (int i = 0; i < L; i++) t += at(i) ? '1' : '0'; return t; } };
inline W parse(const string& s) { W w{(int)s.size(), 0}; for (int i = 0; i < w.L; i++) if (s[i] == '1') w.b |= M(1) << i; return w; }
inline bool ok000(W w) { M z = ~w.b & low(w.L); return !(z & z >> 1 & z >> 2); }
inline void gen(int n, vector<W>& out) { function<void(W, int)> go = [&](W w, int m) { if (m == n) { out.push_back(w); return; } W a = w.add(0); if (ok000(a)) go(a, m + 1); if (m + 2 <= n) go(w.add(1), m + 2); }; go({0, 0}, 0); }
// free = has an inner bare step that is not beside a bare end step. Then the parity rule never excludes a demand.
inline bool isFree(W x) { for (int i = 1; i < x.L - 1; i++) if (!x.at(i)) { if (i == 1 && !x.at(0)) continue; if (i == x.L - 2 && !x.at(x.L - 1)) continue; return true; } return false; }
// the parity rule: excluded iff every two-node has a known place and D is odd
inline bool excluded(W w, int p, int q) { int S[2]; w.sides(S); int L = w.L, F = S[0], G = S[(L - 1) & 1]; int D = (S[0] - 1) * (S[1] - 1);
  if (w.at(0)) D += p; if (w.at(L - 1)) D += q;
  for (int i = 1; i < L - 1; i++) if (!w.at(i)) { bool known = false; int last = S[i & 1] - 1;
      if (i == 1 && !w.at(0) && (p == 0 || p == F - 1)) { known = true; D += p == 0 ? 0 : last; }
      else if (i == L - 2 && !w.at(L - 1) && (q == 0 || q == G - 1)) { known = true; D += q == 0 ? 0 : last; }
      if (!known) return false; }
  return D & 1; }
// a labelling: place of step i in s[i], of its leaf in l[i]. verify works from the definition with sets.
struct Lab { vector<int> s, l; };
inline bool verify(W w, const Lab& a, int p, int q) { int S[2]; w.sides(S); set<pair<int,int>> P; set<int> sums; int L = w.L;
  if ((int)a.s.size() != L || a.s[0] != p || a.s[L - 1] != q) return false;
  auto put = [&](int side, int x) { return x >= 0 && x < S[side] && P.insert({side, x}).second; };
  for (int i = 0; i < L; i++) { if (!put(i & 1, a.s[i])) return false; if (w.at(i)) { if (!put(!(i & 1), a.l[i])) return false; sums.insert(a.s[i] + a.l[i]); } if (i) sums.insert(a.s[i] + a.s[i - 1]); }
  return (int)sums.size() == w.n() - 1 && *sums.begin() == 0 && *sums.rbegin() == w.n() - 2; }
inline int envi(const char* k, int d) { const char* e = getenv(k); return e ? atoi(e) : d; }
// threshold: floor(CA n / CB) - CC, never below LO; LO up to FLAT nodes (more than the statement needs, but it makes the larger sizes easier)
inline int mu(int n) { static const int CA = envi("CA", 26), CB = envi("CB", 100), CC = envi("CC", 3), LO = envi("LO", 4), FL = envi("FLAT", 0); return n <= FL ? LO : max(LO, CA * n / CB - CC); }
// search along the spine for one demand: 1 found, 0 none, -1 limit
struct Srch { W w; int S[2], L, q; long lim, cnt; M use[2], sm, full; Lab a; mt19937 rng{1}; bool rnd = false;
  bool go(int i) { if (i == L) return true; if (++cnt > lim) return false; int sd = i & 1, prev = i ? a.s[i - 1] : 0, e = (L - 1) & 1;
    M fr = ~use[sd] & low(S[sd]); if (i == L - 1) fr &= M(1) << q; else if (sd == e) fr &= ~(M(1) << q); if (i == 0) fr = M(1) << a.s[0]; if (i) fr &= ~(sm >> prev);
    int c1[128], k = 0; while (fr) { c1[k++] = ctz(fr); fr &= fr - 1; } if (rnd) shuffle(c1, c1 + k, rng);
    for (int c = 0; c < k; c++) { int x = c1[c]; a.s[i] = x; use[sd] |= M(1) << x; M ad = i ? M(1) << (x + prev) : M(0); sm |= ad;
      if (!w.at(i)) { if (feas(i) && go(i + 1)) return true; }
      else { int o = !sd; M f2 = ~use[o] & low(S[o]) & ~(sm >> x); if (o == e && i < L - 1) f2 &= ~(M(1) << q); int c2[128], k2 = 0; while (f2) { c2[k2++] = ctz(f2); f2 &= f2 - 1; } if (rnd) shuffle(c2, c2 + k2, rng);
        for (int z = 0; z < k2; z++) { int y = c2[z]; a.l[i] = y; use[o] |= M(1) << y; sm |= M(1) << (x + y); if (feas(i) && go(i + 1)) return true; use[o] &= ~(M(1) << y); sm &= ~(M(1) << (x + y)); if (cnt > lim) break; } }
      use[sd] &= ~(M(1) << x); sm &= ~ad; if (cnt > lim) return false; }
    return false; }
  // the two lowest and the two highest missing sums must still be makeable from open places (unused, or the current step)
  bool feas(int i) { if (i >= L - 1) return true; M o0 = ~use[0] & low(S[0]), o1 = ~use[1] & low(S[1]); if (i & 1) o1 |= M(1) << a.s[i]; else o0 |= M(1) << a.s[i]; M m = full & ~sm; if (!m) return true;
    int lo = ctz(m), hi = top(m); if (ctz(o0) + ctz(o1) > lo || top(o0) + top(o1) < hi) return false;
    for (int t = 0; t < 2 && m; t++) { int s = ctz(m); m &= m - 1; if (!hit(o0, o1, s)) return false; } for (int t = 0; t < 2 && m; t++) { int s = top(m); m &= ~(M(1) << s); if (!hit(o0, o1, s)) return false; } return true; }
  static bool hit(M a, M b, int s) { return (a & rv(b, s + 1) & low(s + 1)) != 0; }
  int run(W w_, int p, int q_, long limit, bool rand = false, int seed = 1) { w = w_; w.sides(S); L = w.L; q = q_; lim = limit; cnt = 0; rnd = rand; rng.seed(seed); if (L == 1) return -1; if (w.n() > 120) { puts("too long"); exit(1); }
    use[0] = use[1] = sm = 0; full = low(w.n() - 1); a.s.assign(L, 0); a.l.assign(L, -1); a.s[0] = p; if (go(0)) return 1; return cnt > lim ? -1 : 0; } };
