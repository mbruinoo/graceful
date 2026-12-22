// step.h: the steps down from a graceful line with v on slot 0. A line is the parent slot p[c] of every slot c = 1..n-1.
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
struct Line { int n; u8 p[64]; };
static inline bool star(const Line& L) { for (int c = 1; c < L.n; c++) if (L.p[c]) return false; return true; }
static inline u64 key(const Line& L) { u64 h = L.n * 0x9E3779B97F4A7C15ull; for (int c = 1; c < L.n; c++) h = (h ^ L.p[c]) * 0x9E3779B97F4A7C15ull, h ^= h >> 29; return h; }
// remove the leaves a and b (b = -1: only a); true if the rest is graceful
static inline bool rem(const Line& L, int a, int b, Line& R) { u64 us = 0; int s = b < 0 ? 1 : 2; R.n = L.n - s; for (int c = 1; c < L.n; c++) { if (c == a || c == b) continue; int q = L.p[c], x = c - (c > a) - (b >= 0 && c > b), y = q - (q > a) - (b >= 0 && q > b), d = abs(x - y); if (us >> d & 1) return false; us |= 1ull << d; R.p[x] = y; } return true; }
// f(cost, Line): cost 0 = leaf or pair, otherwise the length of the folded cycle (at most K). f returns true to stop.
template <class F> bool steps(const Line& L, int K, F f, bool pairs = true) { int n = L.n; bool in[64] = {0}; for (int c = 1; c < n; c++) in[L.p[c]] = true; int lf[64], k = 0; Line R; u64 one = 0; for (int c = n - 1; c >= 1; c--) if (!in[c]) lf[k++] = c;
  for (int i = 0; i < k; i++) if (rem(L, lf[i], -1, R)) { one |= 1ull << i; if (f(0, R, lf[i], -1)) return true; }
  if (pairs) for (int i = 0; i < k; i++) if (!(one >> i & 1)) for (int j = 0; j < i; j++) if (!(one >> j & 1)) if (rem(L, lf[i], lf[j], R)) if (f(0, R, lf[i], lf[j])) return true;
  if (K) for (int c = 1; c < n; c++) if (L.p[c]) { int x = c, z = 0; bool least = true; do { x = abs(x - L.p[x]); z++; if (x < c) least = false; } while (x != c && z <= K && least); if (x != c || !least) continue; R = L; do { int y = abs(x - L.p[x]); R.p[x] = 0; x = y; } while (x != c); if (f(z, R, c, -1)) return true; }
  return false; }
static inline int longest(const Line& L) { u64 seen = 0; int m = 0; for (int c = 1; c < L.n; c++) if (!(seen >> c & 1)) { int x = c, z = 0; do { seen |= 1ull << x; x = abs(x - L.p[x]); z++; } while (x != c); m = max(m, z); } return m; }
// val(L): the least K such that L comes down to a star, KM + 1 if more than KM is needed
struct Val { int KM; bool pairs = true; unordered_map<u64, u8> M;
  int val(const Line& L) { if (star(L)) return 0; u64 k = key(L); auto it = M.find(k); if (it != M.end()) return it->second; int b = KM + 1; steps(L, KM, [&](int z, const Line& R, int, int) { if (z < b) b = min(b, max(z, val(R))); return b == 0; }, pairs); M[k] = b; return b; } };
