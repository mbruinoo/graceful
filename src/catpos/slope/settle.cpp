// settle FILE [part parts]: labels every demand "LEFT word p q" (search of ext.h) and tests each labelling from the definition. SHOW=1 prints them (places of the steps | of their leaves).
#include "ext.h"
int main(int c, char** v) { ifstream f(v[1]); long part = c > 2 ? atoi(v[2]) : 0, parts = c > 3 ? atoi(v[3]) : 1, k = 0; struct D { W w; int p, q; }; vector<D> z; string l; while (getline(f, l)) { if (l.rfind("CAPPED", 0) == 0) { puts("list is not complete"); return 1; } if (l.rfind("LEFT ", 0)) continue; if (k++ % parts != part) continue; istringstream i(l.substr(5)); string a; int p, q; i >> a >> p >> q; z.push_back({parse(a), p, q}); }
  long open = 0, none = 0, lng = 0; double t0 = omp_get_wtime();
  #pragma omp parallel reduction(+:open,none,lng)
  { Ext e; static thread_local ExtL x; Lab a;
    #pragma omp for schedule(dynamic, 16)
    for (size_t i = 0; i < z.size(); i++) { auto [w, p, q] = z[i]; bool g = false; int r = -1;
      auto go = [&](auto& x) { x.init(w); x.r = i * 7919 + 12345; long lim = 200; for (int t = 0; t < 3000 && !g && r; t++) { r = x.run(p, q, lim); if (r == 1) x.get(a), g = true; if (t % 40 == 39) lim = min(2 * lim, 1000000L); } };
      if (w.n() <= 62) go(e); else lng++, go(x);
      if (g && !verify(w, a, p, q)) { printf("WRONG %s %d %d\n", w.str().c_str(), p, q); exit(1); }
      if (g && getenv("SHOW")) {
        #pragma omp critical
        { printf("LAB %s %d %d ", w.str().c_str(), p, q); for (int x : a.s) printf(" %d", x); printf(" |"); for (int x : a.l) printf(" %d", x); puts(""); } }
      if (!g) { open++; none += r == 0;
        #pragma omp critical
        printf("OPEN %s %d %d%s\n", w.str().c_str(), p, q, r ? "" : " impossible"); } } }
  printf("%s: demands %zu labelled and tested %zu, open %ld (of these impossible %ld), above 62 nodes %ld (%.1fs)\n", v[1], z.size(), z.size() - open, open, none, lng, omp_get_wtime() - t0); return open > 0; }
