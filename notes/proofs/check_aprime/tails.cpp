// Tail Lemma: every word y with n0..n1 nodes, every place t of its last step, every parity pi: if (first step on a place = pi, last on t) is not
// excluded, some d = pi mod 2 with 1 <= d <= D (d not the last place) is met. Fifth argument: only words whose steps are leafed from step 5 on, the last two aside. Joins of tables first, then search; all by search are tested from the definition.
#include "solve.h"
int main(int c, char** v) { Tables T; if (!T.load(v[1])) return 1; int D = atoi(v[4]);
  for (int n = atoi(v[2]); n <= atoi(v[3]); n++) { vector<W> ws; gen(n, ws); if (c > 5) { vector<W> k; for (W w : ws) { bool g = true; for (int i = 4; i < w.L - 2; i++) g &= w.at(i); if (g) k.push_back(w); } ws = k; } long tot = 0, ex = 0, hard = 0, open = 0;
    #pragma omp parallel reduction(+:tot,ex,hard,open)
    { Solver s(T); Lab l;
      #pragma omp for schedule(dynamic,64)
      for (size_t i = 0; i < ws.size(); i++) { W w = ws[i]; int S[2]; w.sides(S); int L = w.L, gs = (L - 1) & 1, F = S[0], G = S[gs]; int top = min(D, F - 2); uint32_t R[32] = {0}, need[2] = {0, 0};
        for (int pi = 0; pi < 2; pi++) for (int t = 0; t < G; t++) { if (excluded(w, pi ? 1 : 2, t)) ex++; else need[pi] |= 1u << t, tot++; }
        if (n <= T.N) { for (int d = 1; d <= top; d++) need[d & 1] &= ~T.row(w)[d]; }
        else for (int k = 1; k < L && (need[0] | need[1]); k++) { W x = w.sub(0, k), y = w.sub(k, L); if (x.n() > T.N || y.n() > T.N) continue; int A[2]; x.sides(A); int zs = (k - 1) & 1, P = A[zs], Q = S[!zs] - A[!zs], Fy = F - A[0]; auto X = T.row(x), Y = T.row(y);
          for (int d = 1; d <= top; d++) { uint32_t g = 0; if (d < A[0]) for (uint32_t m = X[d]; m; m &= m - 1) { int e = P - 1 - __builtin_ctz(m); if (e < Q) g |= Y[e] << A[gs]; }
            if (d >= Fy && d - Fy < A[0]) for (uint32_t m = X[d - Fy]; m; m &= m - 1) { int e = __builtin_ctz(m); if (e < Q) g |= Y[Q - 1 - e]; } need[d & 1] &= ~g; } }
        for (int pi = 0; pi < 2; pi++) for (uint32_t m = need[pi]; m; m &= m - 1) { int t = __builtin_ctz(m); hard++; bool f = false;
            for (int lim : {3000, 100000, 3000000}) for (int r = 0; r < 4 && !f; r++) for (int d = pi ? 1 : 2; d <= top && !f; d += 2) if (!(d == t && L % 2) && s.tries(w, d, t, lim, 2, r * 2 + 1, l)) { f = true; if (!verify(w, l, d, t)) { puts("WRONG"); exit(1); } }
            if (!f) { open++;
              #pragma omp critical
              printf("OPEN %s parity %d last on %d (G=%d)\n", w.str().c_str(), pi, t, G); } } } }
    printf("n %d words %zu D %d demands %ld excluded %ld not by joins %ld open %ld\n", n, ws.size(), D, tot, ex, hard, open); fflush(stdout); } }
