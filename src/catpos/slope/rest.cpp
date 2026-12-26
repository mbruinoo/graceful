// rest TABLES GEN N: everything of I(n) that region/list do not cover. Prints what still needs a labelling as LEFT word p q.
// (1) every word with M0..T.N nodes, kind A, from the tables; (2) above T.N: every word that is not free, kind A; (3) kinds C, Z, E from M0 nodes on.
#include "gen.h"
int main(int, char** v) { Know K; if (!K.T.load(v[1]) || !K.load(v[2])) return 1; int N = atoi(v[3]), M0 = envi("M0", 27); K.nonfree(N); long cnt[4] = {0}, miss[4] = {0}; set<tuple<W,int,int>> done;
  auto ask = [&](int k, W w, int p, int q) { if ((w.L % 2 && p == q) || excluded(w, p, q)) return; cnt[k]++; if (K.row(w, p) >> q & 1) return; if (w.n() > K.T.N && K.onecut(w, p, q)) return; miss[k]++; if (done.insert({w, p, q}).second) printf("LEFT %s %d %d\n", w.str().c_str(), p, q); };
  auto G = [](W w) { int S[2]; w.sides(S); return S[(w.L - 1) & 1]; };
  for (int n = M0; n <= K.T.N; n++) for (W w : K.T.ws[n]) for (int p = 0; p < 2; p++) for (int q = mu(n); q < G(w); q++) ask(0, w, p, q);
  for (int n = K.T.N + 1; n <= N; n++) for (W w : K.forms[n]) for (int p = 0; p < 2; p++) for (int q = mu(n); q < G(w); q++) ask(1, w, p, q);
  for (int n = M0; n <= N; n++) { if (n % 2 == 0) { W w{n / 2, low(n / 2)}; for (int p = 0; p < 3; p++) for (int q = mu(n) - 1; q < G(w); q++) ask(2, w, p, q); W e{n / 2, 0}; (void)e; }
    else { int L = (n + 1) / 2; W z{L, low(L) & ~M(1)}; for (int p = 0; p < 2; p++) for (int q = mu(n) - 1; q < G(z); q++) ask(2, z, p, q); W e{L, low(L) & ~(M(1) << (L - 2))}; for (int q = mu(n); q < G(e); q++) ask(3, e, 2, q); } }
  printf("sizes %d to %d: allowed demands and missing: small words %ld %ld, not free %ld %ld, C and Z %ld %ld, E %ld %ld\n", M0, N, cnt[0], miss[0], cnt[1], miss[1], cnt[2], miss[2], cnt[3], miss[3]); }
