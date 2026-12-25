// Reader B, Statement A'. Shared core, written from the definitions (no code of the worker or of referee A was opened).
// A word is a string of steps, step i (from 0) on side i%2; bit i = 1: the step has a leaf (on the other side). Key = (1<<L)|bits.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t u64; typedef unsigned __int128 u128;
struct W { int L; u64 b; bool at(int i) const { return b >> i & 1; }
  int n() const { return L + __builtin_popcountll(b); }
  W sub(int i, int j) const { return {j - i, (b >> i) & ((1ull << (j - i)) - 1)}; }
  W rev() const { u64 r = 0; for (int i = 0; i < L; i++) if (at(i)) r |= 1ull << (L - 1 - i); return {L, r}; }
  void sides(int s[2]) const { s[0] = s[1] = 0; for (int i = 0; i < L; i++) { s[i & 1]++; if (at(i)) s[!(i & 1)]++; } }
  string str() const { string t; for (int i = 0; i < L; i++) t += at(i) ? '1' : '0'; return t; } };
inline W parse(const string& s) { W w{(int)s.size(), 0}; for (int i = 0; i < w.L; i++) if (s[i] == '1') w.b |= 1ull << i; return w; }
inline bool ok000(W w) { u64 z = ~w.b & ((1ull << w.L) - 1); return !(z & z >> 1 & z >> 2); }
// all words without 000 with n nodes
inline void gen(int n, vector<W>& out) { function<void(W, int)> go = [&](W w, int m) { if (m == n) { out.push_back(w); return; }
    W a{w.L + 1, w.b}; if (ok000(a)) go(a, m + 1); if (m + 2 <= n) go({w.L + 1, w.b | 1ull << w.L}, m + 2); }; go({0, 0}, 0); }
// The parity rule: excluded iff every two-node has a known place parity and D is odd.
inline bool excluded(W w, int p, int q) { int S[2]; w.sides(S); int L = w.L, F = S[0], G = S[(L - 1) & 1]; int D = (S[0] - 1) * (S[1] - 1);
  if (w.at(0)) D += p; if (w.at(L - 1)) D += q;
  for (int i = 1; i < L - 1; i++) if (!w.at(i)) { bool known = false; int last = S[i & 1] - 1;
      if (i == 1 && !w.at(0) && (p == 0 || p == F - 1)) { known = true; D += p == 0 ? 0 : last; }
      else if (i == L - 2 && !w.at(L - 1) && (q == 0 || q == G - 1)) { known = true; D += q == 0 ? 0 : last; }
      if (!known) return false; }
  return D & 1; }
// labelling: place of step i in s[i], of its leaf in l[i]
struct Lab { vector<int> s, l; };
inline bool verify(W w, const Lab& a, int p, int q) { int S[2]; w.sides(S); set<pair<int,int>> P; set<int> sums; int L = w.L;
  if ((int)a.s.size() != L || a.s[0] != p || a.s[L - 1] != q) return false;
  auto put = [&](int side, int x) { return x >= 0 && x < S[side] && P.insert({side, x}).second; };
  for (int i = 0; i < L; i++) { if (!put(i & 1, a.s[i])) return false; if (w.at(i)) { if (!put(!(i & 1), a.l[i])) return false; sums.insert(a.s[i] + a.l[i]); }
    if (i) sums.insert(a.s[i] + a.s[i - 1]); }
  return (int)sums.size() == w.n() - 1 && *sums.begin() == 0 && *sums.rbegin() == w.n() - 2; }
// THREE/slope: the threshold is a parameter. 4 up to MM nodes, then floor(CA*n/CB) - 3 (never below 4).
inline int envi(const char* k, int d) { const char* e = getenv(k); return e ? atoi(e) : d; }
inline int mu(int n) { static const int MM = envi("MM", 27), CA = envi("CA", 8), CB = envi("CB", 25); return n <= MM ? 4 : max(4, CA * n / CB - 3); }
// Search along the spine for one demand. 1 found, 0 none, -1 limit.
struct Srch { W w; int S[2], L, q; long lim, cnt; u64 use[2], sm, full; Lab a; mt19937 rng{1}; bool rnd = false; int gap[64];
  // the lowest and the highest missing sum must still be makeable by two unused or open places
  bool go(int i) { if (i == L) return true; if (++cnt > lim) return false; int sd = i & 1; int prev = i ? a.s[i - 1] : 0;
    u64 fr = ~use[sd] & ((1ull << S[sd]) - 1); if (i == L - 1) fr &= 1ull << q; else if (sd == ((L - 1) & 1)) fr &= ~(1ull << q);
    if (i == 0) fr = 1ull << a.s[0];
    if (i) fr &= ~(sm >> prev);
    int cand[64], k = 0; while (fr) { cand[k++] = __builtin_ctzll(fr); fr &= fr - 1; }
    if (rnd) shuffle(cand, cand + k, rng);
    for (int c = 0; c < k; c++) { int x = cand[c]; a.s[i] = x; use[sd] |= 1ull << x; u64 ad = i ? 1ull << (x + prev) : 0; sm |= ad;
      if (!w.at(i)) { if (feas(i) && go(i + 1)) return true; }
      else { int o = !sd; u64 f2 = ~use[o] & ((1ull << S[o]) - 1) & ~(sm >> x); if (o == ((L - 1) & 1) && i < L - 1) f2 &= ~(1ull << q);
        int c2[64], k2 = 0; while (f2) { c2[k2++] = __builtin_ctzll(f2); f2 &= f2 - 1; } if (rnd) shuffle(c2, c2 + k2, rng);
        for (int e = 0; e < k2; e++) { int y = c2[e]; a.l[i] = y; use[o] |= 1ull << y; sm |= 1ull << (x + y);
          bool r = feas(i) && go(i + 1); if (r) return true; use[o] &= ~(1ull << y); sm &= ~(1ull << (x + y)); if (cnt > lim) break; } }
      use[sd] &= ~(1ull << x); sm &= ~ad; if (cnt > lim) return false; }
    return false; }
  // every missing sum s needs a pair (x, s-x) of open places: open = unused, or the current spine node
  bool feas(int i) { if (i >= L - 1) return true; u64 o0 = ~use[0] & ((1ull << S[0]) - 1), o1 = ~use[1] & ((1ull << S[1]) - 1);
    if (i & 1) o1 |= 1ull << a.s[i]; else o0 |= 1ull << a.s[i];
    u64 m = full & ~sm; int lo = __builtin_ctzll(m), hi = 63 - __builtin_clzll(m);
    if (__builtin_ctzll(o0) + __builtin_ctzll(o1) > lo || (63 - __builtin_clzll(o0)) + (63 - __builtin_clzll(o1)) < hi) return false;
    // reversed o1 for a few extreme sums
    for (int t = 0; t < 2 && m; t++) { int s = __builtin_ctzll(m); m &= m - 1; if (!hit(o0, o1, s)) return false; }
    for (int t = 0; t < 2 && m; t++) { int s = 63 - __builtin_clzll(m); m &= ~(1ull << s); if (!hit(o0, o1, s)) return false; }
    return true; }
  static bool hit(u64 a, u64 b, int s) { while (a) { int x = __builtin_ctzll(a); if (x > s) return false; if (s - x < 64 && (b >> (s - x) & 1)) return true; a &= a - 1; } return false; }
  int run(W w_, int p, int q_, long limit, bool rand = false, int seed = 1) { w = w_; w.sides(S); L = w.L; q = q_; lim = limit; cnt = 0; rnd = rand; rng.seed(seed);
    if (L == 1) return -1; use[0] = use[1] = sm = 0; full = (1ull << (w.n() - 1)) - 1; a.s.assign(L, 0); a.l.assign(L, -1); a.s[0] = p;
    if (go(0)) return 1; return cnt > lim ? -1 : 0; } };
