#include "tab.h"
int main(int c, char** v) { Tables T; T.build(atoi(v[1]), atol(v[2]), atoi(v[3]));
  if (c > 4) T.save(v[4]);
  // self-test of the joins against complete search on small sizes
  long d = 0, k = 0; for (int n = 2; n <= min(T.N, 14); n++) for (W w : T.ws[n]) { int S[2]; w.sides(S); Srch s; for (int p = 0; p < S[0]; p++) for (int q = 0; q < S[(w.L - 1) & 1]; q++) { if (w.L % 2 && p == q) { d += T.has(w, p, q) && w.L > 1; continue; } if (w.L < 2) continue; k++; d += (s.run(w, p, q, 1L << 40) == 1) != T.has(w, p, q); } }
  printf("self-test: %ld pairs, %ld differ\n", k, d); }
