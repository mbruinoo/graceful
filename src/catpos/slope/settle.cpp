// settle TABLES FILE [part parts]: labels every demand "LEFT word p q" and tests each labelling from the definition.
#include "solve.h"
int main(int c, char** v) { Tables T; if (!T.load(v[1])) return 1; ifstream f(v[2]); long part = c > 3 ? atoi(v[3]) : 0, parts = c > 4 ? atoi(v[4]) : 1, k = 0; struct D { W w; int p, q; }; vector<D> z; string l; while (getline(f, l)) { if (l.rfind("LEFT ", 0)) continue; if (k++ % parts != part) continue; istringstream i(l.substr(5)); string a; int p, q; i >> a >> p >> q; z.push_back({parse(a), p, q}); }
  long open = 0, h[4] = {0, 0, 0, 0}; double t0 = omp_get_wtime();
  #pragma omp parallel reduction(+:open,h[:4])
  { Solver s(T); Lab a;
    #pragma omp for schedule(dynamic, 16)
    for (size_t i = 0; i < z.size(); i++) if (!s.demand(z[i].w, z[i].p, z[i].q, a, envi("HARD", 3))) { open++;
        #pragma omp critical
        printf("OPEN %s %d %d\n", z[i].w.str().c_str(), z[i].p, z[i].q); }
    for (int i = 0; i < 4; i++) h[i] += s.how[i]; }
  printf("%s: demands %zu labelled and tested %ld (chain %ld, chain backwards %ld, nested %ld, search %ld) open %ld (%.1fs)\n", v[2], z.size(), z.size() - open, h[0], h[1], h[2], h[3], open, omp_get_wtime() - t0); }
