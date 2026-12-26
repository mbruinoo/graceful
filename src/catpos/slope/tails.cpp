// tails TABLES M0: Tail Lemma. Words with M0+1..M0+5 nodes, and with M0+6..M0+8 nodes if all steps from step 5 to step L-2 are leafed.
// Every place t of the last step, every parity pi: if allowed, some 1 <= d <= 6, d = pi mod 2, not extreme, is met with first step on d. Tables and joins, then search, tested from the definition.
#include "tab.h"
#include "ext.h"
int main(int, char** v) { Tables T; if (!T.load(v[1])) return 1; int M0 = atoi(v[2]); long all = 0, bad = 0;
  for (int n = M0 + 1; n <= M0 + 8; n++) { vector<W> ws; if (n <= T.N) ws = T.ws[n]; else gen(n, ws); if (n > M0 + 5) { vector<W> k; for (W w : ws) { bool g = true; for (int i = 4; i < w.L - 2; i++) g &= w.at(i); if (g) k.push_back(w); } ws = k; } long tot = 0, ex = 0, hard = 0, open = 0; double t0 = omp_get_wtime();
    #pragma omp parallel reduction(+:tot,ex,hard,open)
    { Ext x; Lab l;
      #pragma omp for schedule(dynamic, 16)
      for (size_t i = 0; i < ws.size(); i++) { W w = ws[i]; int S[2]; w.sides(S); int L = w.L, gs = (L - 1) & 1, F = S[0], G = S[gs], tp = min(6, F - 2); M need[2] = {0, 0};
        for (int pi = 0; pi < 2; pi++) for (int t = 0; t < G; t++) if (excluded(w, pi ? 1 : 2, t)) ex++; else need[pi] |= M(1) << t, tot++;
        if (n <= T.N) for (int d = 1; d <= tp; d++) need[d & 1] &= ~M(T.row(w, n)[d]);
        else { int A[2] = {0, 0}; for (int k = 1; k < L && (need[0] | need[1]); k++) { A[(k - 1) & 1]++; if (w.at(k - 1)) A[k & 1]++; int nx = A[0] + A[1]; if (nx > T.N || n - nx > T.N) continue; int P = A[(k - 1) & 1], Q = S[k & 1] - A[k & 1], Fy = F - A[0]; auto X = T.row(w.sub(0, k), nx), Y = T.row(w.sub(k, L), n - nx);
          for (int d = 1; d <= tp; d++) { M g = 0; if (d < A[0]) for (u32 m = X[d]; m; m &= m - 1) { int e = P - 1 - __builtin_ctz(m); if (e < Q) g |= M(Y[e]) << A[gs]; } if (d >= Fy && d - Fy < A[0]) for (u32 m = X[d - Fy]; m; m &= m - 1) { int e = __builtin_ctz(m); if (e < Q) g |= Y[Q - 1 - e]; } need[d & 1] &= ~g; } } }
        for (int pi = 0; pi < 2; pi++) for (M m = need[pi]; m; m &= m - 1) { int t = ctz(m); hard++; bool f = false; x.init(w); x.r = i * 7919 + 12345; long lim = 200; for (int r = 0; r < 3000 && !f; r++) { for (int d = pi ? 1 : 2; d <= tp && !f; d += 2) if (!(d == t && L % 2) && x.run(d, t, lim) == 1) { f = true; x.get(l); if (!verify(w, l, d, t)) { puts("WRONG"); exit(1); } } if (r % 40 == 39) lim *= 2; }
            if (!f) { open++;
              #pragma omp critical
              printf("OPEN %s parity %d last on %d (G=%d)\n", w.str().c_str(), pi, t, G); } } } }
    printf("n %d words %zu demands %ld excluded %ld searched %ld open %ld (%.1fs)\n", n, ws.size(), tot, ex, hard, open, omp_get_wtime() - t0); fflush(stdout); all += tot; bad += open; } printf("Tail Lemma M0 %d: demands %ld open %ld\n", M0, all, bad); }
