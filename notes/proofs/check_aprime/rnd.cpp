// Walk-free cross-check: random full words with n0..n1 nodes (bare density random), every allowed demand p in {0,1}, q >= mu(n): is there one cut?
#define main walk_main
#include "walk.cpp"
#undef main
int main(int c, char** v) { if (!T.load(v[1])) return 1; int n0 = atoi(v[2]), n1 = atoi(v[3]); long N = atol(v[4]), dem = 0, no = 0, noF = 0;
  #pragma omp parallel for reduction(+:dem,no,noF) schedule(dynamic,256)
  for (long i = 0; i < N; i++) { mt19937_64 r(i + 77); int n = n0 + r() % (n1 - n0 + 1); double a = (r() % 1000) / 1000.0, b = r() % 3 ? a : (r() % 1000) / 1000.0; W w{0, 0}; int m = 0; if (a < .1) a *= a;
    while (m < n) { double pb = w.L % 2 ? a : b; bool bare = (r() % 100000) < pb * 1e5; if (n - m == 1) bare = true; if (bare && w.L >= 2 && !w.at(w.L - 1) && !w.at(w.L - 2)) { if (n - m == 1) { m = -1; break; } bare = false; } if (!bare) w.b |= 1ull << w.L; w.L++; m += 2 - bare; if (w.L > 62) { m = -1; break; } }
    if (m != n) continue; int S[2]; w.sides(S); for (int p = 0; p < 2; p++) for (int q = mu(n); q < S[(w.L - 1) & 1]; q++) if (!excluded(w, p, q)) { dem++; if (!fullcut(w, p, q)) { no++; u64 z = ~w.b & ((1ull << w.L) - 1); if (__builtin_popcountll(z) == 1 && p == 1 && q == __builtin_ctzll(z) + 1) noF++; else printf("NOCUT %s %d %d\n", w.str().c_str(), p, q); } } }
  printf("random words %d..%d: %ld demands, no cut %ld, of these in F %ld\n", n0, n1, dem, no, noF); }
