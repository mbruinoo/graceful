// Own lead: every word with n0..n1 nodes, every place q of the last step, the first step free: met? (0 1^k with q odd is excluded.)
#include "solve.h"
int main(int c, char** v) { Tables T; if (!T.load(v[1])) return 1; for (int n = atoi(v[2]); n <= atoi(v[3]); n++) { vector<W> ws; gen(n, ws); long tot = 0, ex = 0, hard = 0, open = 0;
    #pragma omp parallel reduction(+:tot,ex,hard,open)
    { Solver s(T); Lab l;
      #pragma omp for schedule(dynamic,32)
      for (size_t i = 0; i < ws.size(); i++) { W w = ws[i]; int S[2]; w.sides(S); int L = w.L, G = S[(L - 1) & 1]; bool z = !w.at(0) && __builtin_popcountll(w.b) == L - 1; uint32_t got = 0; if (n <= T.N) for (int p = 0; p < S[0]; p++) got |= T.row(w)[p];
        for (int q = 0; q < G; q++) { if (z && q % 2) { ex++; if (got >> q & 1) puts("CONTRADICTION"); continue; } tot++; if (got >> q & 1) continue; hard++; bool f = false;
          for (int lim : {2000, 100000}) for (int p = 0; p < S[0] && !f; p++) { if ((L % 2 && p == q) || excluded(w, p, q)) continue; if (n > T.N) { s.budget = 5; s.dead.clear(); f = s.solve(w, p, q, l); } f = f || s.tries(w, p, q, lim, 3, 1, l); if (f && !verify(w, l, p, q)) { puts("WRONG"); exit(1); } }
          if (!f) { open++;
            #pragma omp critical
            printf("OPEN %s last on %d of %d\n", w.str().c_str(), q, G); } } } }
    printf("n %d words %zu places %ld excluded %ld not in the tables %ld open %ld\n", n, ws.size(), tot, ex, hard, open); } }
