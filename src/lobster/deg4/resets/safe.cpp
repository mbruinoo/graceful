// Safe places with a little lookahead.   ./safe R.bin L K PLACES [list]
// A state is (p, t): the spine is so far labelled up to place p, and t is the next K letters.
// (p,t) stays if EVERY word w of L letters beginning with t has a stretch m = its first j letters (1 <= j <= L-K) with a block
// from p to a place q such that (q, the next K letters after m) stays.  Greatest such set.  Then from a kept state every
// word can be cut into such stretches, for ever.  R.bin from ./reset (masks for entry places 0..5 only, so PLACES <= 6).
#include <bits/stdc++.h>
#include <thread>
using namespace std; static const char *LT = "0123456789abcde";
int main(int c, char **v) { int L = atoi(v[2]), K = atoi(v[3]), P = atoi(v[4]); vector<long> pw(10, 1); for (int i = 1; i < 10; i++) pw[i] = pw[i-1] * 15;
  FILE *f = fopen(v[1], "r"); vector<vector<uint32_t>> R(L + 1); for (int d = 1; d <= L; d++) { R[d].assign(pw[d] * 6, 0); if (d <= L - K && fread(R[d].data(), 4, R[d].size(), f) != R[d].size()) return fprintf(stderr, "short R.bin\n"), 1; }
  long NT = pw[K]; vector<uint32_t> safe(NT, (1u << P) - 1); long S = pw[L - K];
  for (int round = 1;; round++) { vector<uint32_t> nx(safe); vector<thread> th; for (int th_ = 0; th_ < 4; th_++) th.emplace_back([&, th_] {
      for (long t = th_; t < NT; t += 4) for (long e = 0; e < S && nx[t]; e++) { long w = t * S + e; uint32_t ok = 0;
          for (int j = 1; j <= L - K && (ok & nx[t]) != nx[t]; j++) { long m = w / pw[L - j]; long nxt = K ? (w / pw[L - j - K]) % NT : 0; uint32_t s = safe[nxt]; if (!s) continue;
            for (int p = 0; p < P; p++) if (R[j][m * 6 + p] & s) ok |= 1u << p; }
          nx[t] &= ok; } });
    for (auto &x : th) x.join(); long n = 0, none = 0; for (long t = 0; t < NT; t++) n += __builtin_popcount(nx[t]), none += !nx[t];
    fprintf(stderr, "round %d: states %ld, windows with no safe place %ld of %ld\n", round, n, none, NT); if (nx == safe) break; safe.swap(nx); }
  long n = 0, none = 0; vector<long> per(P, 0); for (long t = 0; t < NT; t++) { n += __builtin_popcount(safe[t]); none += !safe[t]; for (int p = 0; p < P; p++) per[p] += safe[t] >> p & 1; }
  printf("L %d K %d places<%d: kept %ld states, %ld of %ld windows have none; per place:", L, K, P, n, none, NT); for (int p = 0; p < P; p++) printf(" %ld", per[p]); puts("");
  if (c > 5) { FILE *o = fopen(v[5], "w"); for (long t = 0; t < NT; t++) if (!safe[t]) { string s; for (int i = K - 1; i >= 0; i--) s += LT[t / pw[i] % 15]; fprintf(o, "%s\n", s.c_str()); } } }
