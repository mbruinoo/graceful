// Labels every demand "LEFT word p q" of a list and tests each labelling from the definition.
#include "solve.h"
int main(int c, char** v) { Tables T; if (!T.load(v[1])) return 1; ifstream f(v[2]); int step = c > 3 ? atoi(v[3]) : 1; vector<tuple<W,int,int>> z; string a, b; int p, q; while (f >> a) { if (a != "LEFT") { getline(f, a); continue; } f >> b >> p >> q; z.push_back({parse(b), p, q}); }
  long open = 0, n = 0; 
  #pragma omp parallel reduction(+:open,n)
  { Solver s(T); Lab l;
    #pragma omp for schedule(dynamic,4)
    for (size_t i = 0; i < z.size(); i += step) { auto [w, p, q] = z[i]; n++; if (!s.demand(w, p, q, l)) { open++; printf("OPEN %s %d %d\n", w.str().c_str(), p, q); } } }
  printf("%s: %ld demands, labelled and tested %ld, open %ld\n", v[2], n, n - open, open); }
