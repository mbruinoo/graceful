// check TABLES GEN LISTDIR N0 N1 [RANDOM SEED]: the walk and the lister against plain enumeration. Every word (or RANDOM random words per size), free or not, every allowed A' demand:
// one cut must settle it, or it must be in LISTDIR/L<n>. Without RANDOM the two sets must be equal. (Words that are not free are left to rest.cpp and only counted.)
#include "gen.h"
int main(int c, char** v) { Know K; if (!K.T.load(v[1]) || !K.load(v[2])) return 1; int n0 = atoi(v[4]), n1 = atoi(v[5]); long R = c > 6 ? atol(v[6]) : 0; K.nonfree(n1);
  for (int n = n0; n <= n1; n++) { set<tuple<W,int,int>> L; { ifstream f(string(v[3]) + "/L" + to_string(n)); string a, b; int p, q; while (f >> a) { if (a != "LEFT") { getline(f, a); continue; } f >> b >> p >> q; L.insert({parse(b), p, q}); } }
    vector<W> ws; if (!R) gen(n, ws); else { mt19937_64 r(n * 1000 + (c > 7 ? atoi(v[7]) : 1)); while ((long)ws.size() < R) { double a = (r() % 1000) / 1000., b = r() % 2 ? a : (r() % 1000) / 1000.; W w; int m = 0; while (m < n) { int l = (r() % 1000) / 1000. >= (w.L % 2 ? a : b); if (n - m == 1) l = 0; w = w.add(l); m += 1 + l; if (!ok000(w)) break; } if (m == n && ok000(w)) ws.push_back(w); } }
    long dem = 0, left = 0, notin = 0, nf = 0;
    #pragma omp parallel for schedule(dynamic, 256) reduction(+:dem,left,notin,nf)
    for (size_t i = 0; i < ws.size(); i++) { W w = ws[i]; int S[2]; w.sides(S); int G = S[(w.L - 1) & 1]; bool fr = isFree(w); for (int p = 0; p < 2 && p < S[0]; p++) for (int q = mu(n); q < G; q++) { if ((w.L % 2 && p == q) || excluded(w, p, q)) continue; dem++; if (K.onecut(w, p, q)) continue; if (!fr) { nf++; continue; } left++; if (!L.count({w, p, q})) { notin++;
              #pragma omp critical
              printf("MISSED %s %d %d\n", w.str().c_str(), p, q); } } }
    printf("n %d words %zu demands %ld without a cut %ld (list %zu) not in the list %ld; not free, without a cut %ld%s\n", n, ws.size(), dem, left, L.size(), notin, nf, !R && (size_t)left != L.size() ? " SETS DIFFER" : ""); fflush(stdout); } }
