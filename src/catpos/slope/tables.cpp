// tables N limit tries FILE: builds the tables (N = 0: loads FILE) and tests them against complete search at 2 to 14 nodes.
// "wrong" = in the table but impossible (must be 0); "missing" = possible but not found (harmless: a missing entry is never used).
#include "tab.h"
int main(int, char** v) { Tables T; if (atoi(v[1])) { T.build(atoi(v[1]), atol(v[2]), atoi(v[3])); T.save(v[4]); } else if (!T.load(v[4])) return 1; long d = 0, k = 0, lack = 0;
  for (int n = 2; n <= min(T.N, 14); n++) for (W w : T.ws[n]) { if (w.L < 2) continue; int S[2]; w.sides(S); Srch s; for (int p = 0; p < S[0]; p++) for (int q = 0; q < S[(w.L - 1) & 1]; q++) { if (w.L % 2 && p == q) { d += T.has(w, p, q); continue; } k++; bool f = s.run(w, p, q, 1L << 40) == 1, h = T.has(w, p, q); d += h && !f; if (f && !h) lack++, printf("missing %s %d %d\n", w.str().c_str(), p, q); } }
  printf("self-test: %ld pairs, %ld wrong, %ld missing\n", k, d, lack); }
