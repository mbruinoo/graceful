// Words with at most one bare step: tables by joins inside the class (nothing assumed), sizes to N. Then what is missing from
// C: 1^k, p<=2, q>=mu-1;  Z: 0 1^k, p<=1, q>=mu-1;  E: 1^k 0 1, p=2, q>=mu;  F and every word of the class: p<=1, q>=mu.
#include "solve.h"
typedef unsigned __int128 M;
int main(int c, char** v) { Tables T; if (!T.load(v[1])) return 1; int N = atoi(v[2]); map<pair<int,int>, vector<u64>> R; // (a,b): 1^a 0 1^b; (k,-1): 1^k
  auto word = [](int a, int b) { W w; if (b < 0) w = {a, (1ull << a) - 1}; else { w = {a + 1 + b, 0}; for (int i = 0; i < w.L; i++) if (i != a) w.b |= 1ull << i; } return w; };
  vector<array<int,4>> miss; map<string,int> last; long cnt = 0;
  for (int n = 1; n <= N; n++) { vector<pair<int,int>> ks; if (n % 2 == 0) ks.push_back({n / 2, -1}); else for (int a = 0; 2 * a + 1 <= n; a++) ks.push_back({a, (n - 1) / 2 - a});
    vector<vector<u64>> out(ks.size());
    #pragma omp parallel for schedule(dynamic,1)
    for (size_t i = 0; i < ks.size(); i++) { auto [a, b] = ks[i]; W w = word(a, b); int S[2]; w.sides(S); int L = w.L, gs = (L - 1) & 1, F = S[0], G = S[gs]; vector<u64> r(F, 0);
      if (n <= T.N) { for (int p = 0; p < F; p++) r[p] = T.row(w)[p]; out[i] = r; continue; }
      for (int k = 1; k < L; k++) { pair<int,int> X, Y; if (b < 0) X = {k, -1}, Y = {L - k, -1}; else if (k <= a) X = {k, -1}, Y = {a - k, b}; else X = {a, k - a - 1}, Y = {L - k, -1};
        W x = w.sub(0, k); int A[2]; x.sides(A); int zs = (k - 1) & 1, P = A[zs], Q = S[!zs] - A[!zs]; auto &RX = R[X], &RY = R[Y];
        for (int p = 0; p < A[0]; p++) { u64 o = 0, in = 0; for (u64 m = RX[p]; m; m &= m - 1) { int e = __builtin_ctzll(m); if (P - 1 - e < Q) o |= RY[P - 1 - e] << A[gs]; if (e < Q) in |= RY[Q - 1 - e]; } r[p] |= o; r[p + F - A[0]] |= in; } }
      out[i] = r; }
    for (size_t i = 0; i < ks.size(); i++) R[ks[i]] = out[i];
    if (n >= 24) for (auto [a, b] : ks) { W w = word(a, b); int S[2]; w.sides(S); int G = S[(w.L - 1) & 1]; auto& r = R[{a, b}]; string t = b < 0 ? "C" : a == 0 ? "Z" : b == 1 ? "E" : "class";
        for (int p = 0; p < 3 && p < S[0]; p++) { if (p == 2 && t != "C" && t != "E") continue; for (int q = mu(n) - ((t == "C" || t == "Z")); q < G; q++) { if (p == q && w.L % 2) continue; if (excluded(w, p, q)) continue; cnt++; if (r[p] >> q & 1) continue; miss.push_back({a, b, p, q}); printf("join-missing %s n %d %s %d %d\n", t.c_str(), n, w.str().c_str(), p, q); } } } }
  vector<tuple<W,int,int>> extra; if (c > 3) { ifstream f(v[3]); string a, b; int p, q; while (f >> a) { if (a != "LEFT") { getline(f, a); continue; } f >> b >> p >> q; extra.push_back({parse(b), p, q}); } }
  long un = 0;
  #pragma omp parallel reduction(+:un)
  { Solver s(T); Lab l;
    #pragma omp for schedule(dynamic,1)
    for (size_t i = 0; i < miss.size(); i++) { W w = word(miss[i][0], miss[i][1]); if (!s.demand(w, miss[i][2], miss[i][3], l)) { un++; printf("OPEN %s %d %d\n", w.str().c_str(), miss[i][2], miss[i][3]); } } }
  long ue = 0;
  #pragma omp parallel reduction(+:ue)
  { Solver s(T); Lab l;
    #pragma omp for schedule(dynamic,1)
    for (size_t i = 0; i < extra.size(); i++) { auto [w, p, q] = extra[i]; if (!s.demand(w, p, q, l)) { ue++; printf("OPEN %s %d %d\n", w.str().c_str(), p, q); } } }
  if (extra.size()) printf("listed demands %zu, labelled and tested %zu, open %ld\n", extra.size(), extra.size() - ue, ue);
  printf("class of words with at most one bare step, 24 to %d nodes: %ld allowed demands, %zu not reached by joins, of these not labelled %ld\n", N, cnt, miss.size(), un); }
