// region TABLES N OUT [cap]: Gen for T.N+1..N nodes. Prints the A' demands (by type) that one cut does not settle for every free word.
#include "gen.h"
int main(int c, char** v) { Know K; if (!K.T.load(v[1])) return 1; int N = atoi(v[2]); long cap = c > 4 ? atol(v[4]) : 20000; int full = envi("FULL", 64); K.small(); K.nonfree(N); double t0 = omp_get_wtime();
  for (int n = K.T.N + 1; n <= N; n++) { struct D { Ty t; int p, q; bool A, ok; }; vector<D> ds; int m = mu(n);
    for (int s = 0; s <= n; s++) if (Know::feasible(n, s)) for (int k = 0; k < 8; k++) { Ty t{n, s, k & 1, k >> 1 & 1, k >> 2}; for (int p = 0; p < t.F(); p++) for (int q = 0; q < t.G(); q++) { if (!t.par && p == q) continue; array<int,2> me{p, q}, io{t.F() - 1 - p, t.G() - 1 - q}; if (io < me) continue; // inside out; above FULL nodes only the A' demands are tried
            bool A = (p < 2 && q >= m) || (q < 2 && p >= m) || (io[0] < 2 && io[1] >= m) || (io[1] < 2 && io[0] >= m); if (A || n <= full) ds.push_back({t, p, q, A, false}); } }
    long un = 0, unA = 0, nA = 0;
    #pragma omp parallel reduction(+:un,unA,nA)
    { Walk w(K);
      #pragma omp for schedule(dynamic, 16)
      for (size_t i = 0; i < ds.size(); i++) { auto& d = ds[i]; long cp = d.A ? 20000000 : cap; for (int xn : {14, 20, K.T.N}) { w.XN = xn; long c2 = xn < K.T.N ? 20000 : cp; if ((d.ok = w.run(d.t, d.p, d.q, c2) || w.run(d.t.rev(), d.q, d.p, c2))) break; } nA += d.A; if (!d.ok) { un++; unA += d.A; } } }
    for (int s = 0; s <= n; s++) if (Know::feasible(n, s)) for (int k = 0; k < 8; k++) K.slot({n, s, k & 1, k >> 1 & 1, k >> 2});
    for (auto& d : ds) { if (d.ok || d.A) { M* r = K.slot(d.t); r[d.p] |= M(1) << d.q; r[d.t.F() - 1 - d.p] |= M(1) << (d.t.G() - 1 - d.q); }
      if (d.A && !d.ok) { int p = d.p, q = d.q, F = d.t.F(), G = d.t.G(); Ty t = d.t; if (!(p < 2 && q >= m) && !(q < 2 && p >= m)) p = F - 1 - p, q = G - 1 - q; if (!(p < 2 && q >= m)) swap(p, q), t = t.rev(); printf("TYPE %d %d %d %d %d %d %d\n", t.n, t.s, t.par, t.a, t.b, p, q); } }
    printf("n %d mu %d pairs %zu not settled %ld ; A' demands %ld not settled %ld (%.1fs)\n", n, m, ds.size(), un, nA, unA, omp_get_wtime() - t0); fflush(stdout); }
  K.save(v[3]); puts("complete"); }
