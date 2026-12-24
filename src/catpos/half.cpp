// half N1 N2 STEP k WORDS DEMANDS LIMIT [runmax] : scan of the claim with a proportional margin.
// Random caterpillars (at most one leaf per spine node, runs of bare nodes <= runmax, end letters included) of N nodes, no condition on the sides.
// Demand: v on place t; first and last spine node each with a parity and "not on the last M" or "not on the first M" places, M = floor(side/2) + k.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t U;
struct W { int L, n; int s[2]; bool o[64]; bool one(int i) const { return o[i]; } bool isnode(int v) const { return v < L || o[v - L]; } int side(int v) const { return v < L ? (v & 1) : !((v - L) & 1); } };
#include "../../notes/proofs/check_sameside/search.h"
int main(int c, char** a) { int N1 = atoi(a[1]), N2 = atoi(a[2]), ST = atoi(a[3]), k = atoi(a[4]), NW = atoi(a[5]), ND = atoi(a[6]); long LIM = atol(a[7]); int RM = c > 8 ? atoi(a[8]) : 2;
  for (int n = N1; n <= N2; n += ST) { long ok = 0, open = 0, imp = 0, ex = 0; map<string, int> sh;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : ok, open, imp, ex)
    for (int q = 0; q < NW; q++) { mt19937 r(q * 7919 + n * 13 + 5); W w; string str; while (1) { int kind = r() % 5; int p0 = kind == 0 ? 10 + r() % 40 : r() % 100, p1 = kind == 0 ? p0 : r() % 100; bool two = kind >= 3; int cutp = 5 + r() % 25; w.L = 0; w.n = 0; int run = 0; while (w.n < n && w.L < 60) { int i = w.L; int p = ((i & 1) ^ (two && i > cutp)) ? p1 : p0; bool z = (int)(r() % 100) < p && run < RM; if (w.n == n - 1) z = true; if (z && run >= RM) { w.n = 99; break; } w.o[i] = !z; run = z ? run + 1 : 0; w.L++; w.n += z ? 1 : 2; } if (w.n != n) continue; w.s[0] = w.s[1] = 0; for (int v = 0; v < 2 * w.L; v++) if (w.isnode(v)) w.s[w.side(v)]++; int iz = 0; for (int i = 1; i + 1 < w.L; i++) iz += !w.o[i] && (i < 2 || w.o[i - 1]); if (iz < 3) continue; break; } for (int i = 0; i < w.L; i++) str += w.o[i] ? '1' : '0';
      Mrv S; S.init(w); S.rng.seed(q); for (int d = 0; d < ND; d++) { int v; do v = r() % (2 * w.L); while (!w.isnode(v)); int st = v % w.L; int side = w.side(v), t = r() % 4 == 0 ? (r() % 2 ? 0 : w.s[side] - 1) : r() % w.s[side]; int cl[2]; U m[2]; for (int e = 0; e < 2; e++) { cl[e] = r() % 4; int Q = w.s[e ? (w.L - 1) & 1 : 0], M = Q / 2 + k; m[e] = 0; for (int p = 0; p < Q; p++) if ((cl[e] < 2 ? p >= M : p < Q - M) && (p & 1) == (cl[e] & 1)) m[e] |= 1ull << p; if (st == (e ? w.L - 1 : 0)) m[e] = ~0ull; }
        int out[128]; int g = 0; bool full = false; for (long lim = 300; !g && !full && lim <= LIM; lim *= 4) for (int z = 0; z < 5 && !g; z++) { g = S.run(v, t, m[0], m[1], lim, out); if (!g && S.nodes <= lim) { full = true; break; } }
        if (g) ok++; else { full ? imp++ : open++;
#pragma omp critical
          if (sh.size() < 14) sh[(full ? "IMPOSSIBLE " : "open ") + str + " step " + to_string(st + 1) + (v < w.L ? " node" : " leaf") + " t=" + to_string(t) + "/" + to_string(w.s[side]) + " sides " + to_string(w.s[0]) + "," + to_string(w.s[1]) + " wishes " + to_string(cl[0]) + to_string(cl[1])] = 1; } } }
    printf("n=%d k=%d: met %ld, impossible %ld, open %ld\n", n, k, ok, imp, open); for (auto& x : sh) printf("    %s\n", x.first.c_str()); fflush(stdout); } }
