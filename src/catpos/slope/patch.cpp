// patch TABLES N0 N1 PM Q0 OUT: longer search for the entries p < PM, q >= Q0 that the tables lack at N0..N1 nodes; found labellings (tested) are added, also inside out and backwards.
#include "solve.h"
int main(int, char** v) { Tables T; if (!T.load(v[1])) return 1; int n0 = atoi(v[2]), n1 = atoi(v[3]), PM = atoi(v[4]), Q0 = atoi(v[5]); bool dry = getenv("DRY"); struct D { W w; int p, q; }; double t0 = omp_get_wtime();
  auto set = [&](W w, int p, int q) { int S[2]; w.sides(S); int F = S[0], G = S[(w.L - 1) & 1], n = w.n(); auto put = [&](W x, int a, int b) { u32* r = const_cast<u32*>(T.row(x, n)); r[a] |= 1u << b; }; put(w, p, q); put(w, F - 1 - p, G - 1 - q); put(w.rev(), q, p); put(w.rev(), G - 1 - q, F - 1 - p); };
  for (int n = n0; n <= n1; n++) { long back = 0, jn = 0; // first the joins again, with the improved smaller tables
    #pragma omp parallel for schedule(dynamic, 8) reduction(+:jn)
    for (size_t i = 0; i < T.ws[n].size(); i++) { W w = T.ws[n][i]; if (w.L < 2) continue; int S[2]; w.sides(S); u32* r = const_cast<u32*>(T.row(w, n)); long b = 0, e = 0; for (int p = 0; p < S[0]; p++) b += __builtin_popcount(r[p]); T.joins(w, r); for (int p = 0; p < S[0]; p++) e += __builtin_popcount(r[p]); jn += e - b; }
    for (W w : T.ws[n]) { int S[2]; w.sides(S); auto r = T.row(w, n); W z = w.rev(); for (int p = 0; p < S[0]; p++) for (u32 m = r[p]; m; m &= m - 1) { int q = __builtin_ctz(m); if (!T.has(z, q, p)) back++, set(w, p, q); } } // a labelling of w is one of w read backwards
    vector<D> z; for (W w : T.ws[n]) { int S[2]; w.sides(S); int G = S[(w.L - 1) & 1]; for (int p = 0; p < min(PM, S[0]); p++) for (int q = Q0; q < G; q++) if (!T.has(w, p, q) && !(w.L % 2 && p == q) && !excluded(w, p, q)) z.push_back({w, p, q}); }
    vector<char> ok(z.size(), 0); if (!dry) {
      #pragma omp parallel
      { Solver s(T); Lab a;
        #pragma omp for schedule(dynamic, 4)
        for (size_t i = 0; i < z.size(); i++) { ok[i] = s.search(z[i].w, z[i].p, z[i].q, 5000, 20, 1, a) || (z[i].p < 2 && (s.search(z[i].w, z[i].p, z[i].q, 100000, 60, 101, a) || (z[i].q > 3 && s.search(z[i].w, z[i].p, z[i].q, 3000000, 200, 1001, a)))); if (ok[i] && !verify(z[i].w, a, z[i].p, z[i].q)) { puts("WRONG"); exit(1); } } }
      for (size_t i = 0; i < z.size(); i++) if (ok[i]) set(z[i].w, z[i].p, z[i].q); else if (z[i].p < 2 && z[i].q > 3) printf("OPEN %s %d %d\n", z[i].w.str().c_str(), z[i].p, z[i].q); }
    long f = 0, A = 0, Af = 0; for (size_t i = 0; i < z.size(); i++) { f += ok[i]; if (z[i].p < 2 && z[i].q > 3) A++, Af += ok[i]; } printf("n %d: added by joins %ld, from reading backwards %ld; lacking %zu, found %ld; of these p < 2 and q > 3: %ld, found %ld (%.1fs)\n", n, jn, back, z.size(), f, A, Af, omp_get_wtime() - t0); fflush(stdout); T.save(v[6]); } }
