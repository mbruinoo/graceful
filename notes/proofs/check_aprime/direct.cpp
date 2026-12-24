#include "ap.h"
int main(int c, char** v) { int n = atoi(v[1]); long lim = atol(v[2]); vector<W> ws; gen(n, ws); long f = 0, z = 0, o = 0, ex = 0, cnt = 0, bad = 0;
#pragma omp parallel for schedule(dynamic,16) reduction(+:f,z,o,ex,cnt,bad)
  for (size_t i = 0; i < ws.size(); i++) { W w = ws[i]; int S[2]; w.sides(S); Srch s; int G = S[(w.L - 1) & 1];
    for (int p = 0; p < 2; p++) for (int q = 4; q < G; q++) { if (excluded(w, p, q)) { ex++; continue; } int r = s.run(w, p, q, lim); cnt += s.cnt; if (r == 1) { f++; if (!verify(w, s.a, p, q)) bad++; } else if (r == 0) z++, printf("none %s %d %d\n", w.str().c_str(), p, q); else o++; } }
  printf("n %d words %zu found %ld excluded %ld none %ld open %ld bad %ld avgnodes %.0f\n", n, ws.size(), f, ex, z, o, bad, double(cnt) / (f + z + o)); }
