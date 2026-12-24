// onebare S N : words with at most one bare spine node, 1^a 0 1^b (a,b>=0) and 1^k.  Up to S nodes: complete search for all pairs (p,q) of places of the two ends (nothing assumed).
// Above S: a pair is met if one cut (either piece outside) takes it to met pairs of the pieces.  Then checks statement A (four forms) for 24..N nodes and lists what is not met.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef bitset<160> B; typedef vector<B> M; // M[p][q]
static int lam(int n) { return 7 * (n / 24) - 3; }
struct Dfs { string w; int L, A[2]; unsigned long long us[2], sm; int f; M* R; 
  void go(int i, int pl) { int s = i & 1; auto nx = [&]() { if (i == L - 1) { (*R)[f][pl] = 1; return; } for (int b = 0; b < A[!s]; b++) if (!(us[!s] >> b & 1) && !(sm >> (pl + b) & 1)) { us[!s] |= 1ull << b; sm |= 1ull << (pl + b); go(i + 1, b); us[!s] &= ~(1ull << b); sm &= ~(1ull << (pl + b)); } };
    if (w[i] == '1') { for (int b = 0; b < A[!s]; b++) if (!(us[!s] >> b & 1) && !(sm >> (pl + b) & 1)) { us[!s] |= 1ull << b; sm |= 1ull << (pl + b); nx(); us[!s] &= ~(1ull << b); sm &= ~(1ull << (pl + b)); } } else nx(); }
  void run(const string& x, M& r) { w = x; L = w.size(); A[0] = A[1] = 0; for (int i = 0; i < L; i++) { A[i & 1]++; if (w[i] == '1') A[!(i & 1)]++; } r.assign(A[0], B()); R = &r; for (f = 0; f < A[0]; f++) { us[0] = 1ull << f; us[1] = sm = 0; go(0, f); } } };
// word (a,b): b=-1 means 1^a ; else 1^a 0 1^b
static map<pair<int, int>, M> T; static int nn(pair<int, int> w) { return w.second < 0 ? 2 * w.first : 2 * (w.first + w.second) + 1; } static int len(pair<int, int> w) { return w.second < 0 ? w.first : w.first + w.second + 1; }
static string str(pair<int, int> w) { return w.second < 0 ? string(w.first, '1') : string(w.first, '1') + "0" + string(w.second, '1'); }
static int side(const string& s, int c, int i, int j) { int k = 0; for (int t = i; t <= j; t++) k += ((t & 1) == c) + ((t & 1) != c && s[t] == '1'); return k; }
int main(int c, char** v) { int S = atoi(v[1]), N = atoi(v[2]); vector<vector<pair<int, int>>> by(N + 1); for (int k = 1; 2 * k <= N; k++) by[2 * k].push_back({k, -1}); for (int a = 0; 2 * a + 1 <= N; a++) for (int b = 0; 2 * (a + b) + 1 <= N; b++) by[2 * (a + b) + 1].push_back({a, b});
  long miss = 0, tot = 0, combm = 0, combt = 0, lown = 0; map<int, int> comblow; for (int n = 1; n <= N; n++) { vector<M> out(by[n].size());
#pragma omp parallel for schedule(dynamic, 1)
    for (size_t h = 0; h < by[n].size(); h++) { auto w = by[n][h]; string s = str(w); if (n <= S) { Dfs d; d.run(s, out[h]); continue; } int L = s.size(), E = L - 1, F = side(s, 0, 0, E), G = side(s, E & 1, 0, E); M r(F);
      for (int k = 0; k < E; k++) { pair<int, int> X, Y; if (w.second < 0) X = {k + 1, -1}, Y = {L - k - 1, -1}; else if (k < w.first) X = {k + 1, -1}, Y = {w.first - k - 1, w.second}; else X = {w.first, k - w.first}, Y = {L - k - 1, -1};
        const M &x = T.at(X), &y = T.at(Y); int Gx = side(s, E & 1, 0, k), P = side(s, k & 1, 0, k), Q = side(s, (k + 1) & 1, k + 1, E), Fx = side(s, 0, 0, k);
        for (int p = 0; p < Fx; p++) for (int d = 0; d < min(P, Q); d++) if (x[p][P - 1 - d]) { r[p] |= y[d] << Gx; /* complement: */ } }
      // complement (y outside): place -> size-1-place on both ends
      M rr = r; for (int p = 0; p < F; p++) for (int q = 0; q < G; q++) if (r[p][q]) rr[F - 1 - p][G - 1 - q] = 1; out[h] = rr; }
    for (size_t h = 0; h < by[n].size(); h++) T[by[n][h]] = out[h];
    for (size_t h = 0; h < by[n].size(); h++) { auto w = by[n][h]; string s = str(w); int L = s.size(), E = L - 1, F = side(s, 0, 0, E), G = side(s, E & 1, 0, E); const M& r = out[h];
      if (w.second < 0) { int m = 0; string e; for (int p = 0; p < F; p++) for (int q = 0; q < G; q++) if (((p + q + L - 1) & 1) == 0 && !(L % 2 && p == q)) { combt++; if (!r[p][q]) { m++; if (p + q < L - 1 && p <= q && m < 9) e += " (" + to_string(p) + "," + to_string(q) + ")"; } } combm += m; if (getenv("LIST") && m && L <= 24) printf("comb 1^%d not met %d:%s\n", L, m, e.c_str()); }
      if (n < 24) continue; for (int p = 0; p < 2; p++) for (int q = max(0, lam(n)); q < G; q++) { if (L % 2 && p == q) continue; int D = (side(s, 0, 0, E) - 1) * (side(s, 1, 0, E) - 1) + (s[0] == '1') * p + (s[E] == '1') * q; bool known = w.second < 0 || w.first == 0 || w.second == 0; if (known && (D & 1)) continue; tot++; if (!r[p][q]) { miss++; if (getenv("LIST")) printf("A not met: 1^%d 0 1^%d n=%d p=%d q=%d lambda=%d G=%d\n", w.first, w.second, n, p, q, lam(n), G); } } } }
  { // the side claims used by hand in SUM_PARITY.md, checked in the tables
    long tmu = 0, fmu = 0, t[4] = {}, f[4] = {}; int last[4] = {}; auto rd = [&](int i, int n, bool ok) { t[i]++; if (!ok) f[i]++, last[i] = max(last[i], n); };
    for (int n = 24; n <= N; n++) for (auto w : by[n]) { string s = str(w); int L = s.size(), E = L - 1, G = side(s, E & 1, 0, E), F = side(s, 0, 0, E); const M& r = T.at(w); int D0 = (side(s, 0, 0, E) - 1) * (side(s, 1, 0, E) - 1);
      if (w.second < 0) for (int p = 0; p < 3; p++) for (int q = lam(n) - 1; q < G; q++) if (!((D0 + p + q) & 1) && !(L % 2 && p == q)) rd(0, n, r[p][q]);                 // C1: comb, p<=2, q >= lambda-1
      if (w.first == 0 && w.second > 0) for (int p = 0; p < 2; p++) for (int q = lam(n) - 1; q < G; q++) if (!((D0 + q) & 1)) rd(1, n, r[p][q]);                                   // C2: 0 1^i, p<=1, q >= lambda-1
      if (w.second == 1 && w.first > 0) for (int q = lam(n); q < G; q++) if (!(L % 2 && q == 2)) rd(2, n, r[2][q]);                                                               // C3: 1^b 0 1, first on 2, last on q >= lambda
      if (w.second > 0 && w.second % 2 == 0 && w.first > 0 && w.first + 1 >= lam(n) && w.first + 1 < G && n >= 83) rd(3, n, r[1][w.first + 1]); }                                 // F: 1^(q-1) 0 1^b, b even, first on 1, last on q
    if (getenv("FMU")) for (int n = 28; n <= N; n++) for (auto w : by[n]) if (w.second > 0 && w.first > 0) { string s = str(w); int G = side(s, (s.size() - 1) & 1, 0, s.size() - 1), q = w.first + 1; if (q >= max(4, 8 * n / 25 - 3) && q < G) { tmu++; if (!T.at(w)[1][q]) fmu++, printf("LEFT %s 1 %d\n", s.c_str(), q); } } if (getenv("FMU")) printf("F with q >= floor(8n/25) - 3, n = 28..%d: not met %ld of %ld\n", N, fmu, tmu); // FMU=1 : F at the threshold of BASE.md
    const char* nm[4] = {"C1 comb", "C2 0 1^i", "C3 1^b 0 1", "F (n>=83)"}; for (int i = 0; i < 4; i++) printf("%s: not met %ld of %ld, largest n %d\n", nm[i], f[i], t[i], last[i]); bool pk = T.at({12, -1})[1][10]; printf("1^12 with ends on 1 and depth 1: %s\n", pk ? "met" : "NOT met"); }
  // wide statement A(P): one end on 0..P-1, other on place >= lambda(n) (four forms), parity-excluded and same-place pairs left out.  (1) true from the tables?  (2) for n >= N1: is one cut into the tables (pieces below N1 nodes) or into A(P) (pieces from N1 nodes) enough?  Losses there break an induction from base N1-1.
  if (c > 5) { int P0 = atoi(v[3]), R = atoi(v[4]), N1 = atoi(v[5]); int off = c > 6 ? atoi(v[6]) : 0; auto mu = [&](int n) { return lam(n) + off; };
    auto bad = [&](const string& s, pair<int, int> w, int F, int G, int p, int q) { int L = s.size(), E = L - 1; if (L % 2 && p == q) return true; int A0 = side(s, 0, 0, E), A1 = side(s, 1, 0, E), D = (A0 - 1) * (A1 - 1) + (s[0] == '1') * p + (s[E] == '1') * q; int z = w.second < 0 ? 0 : 1, k = 0; if (s[0] == '0' || s[E] == '0') z = 0; if (z == k && (D & 1)) return true; return false; };
    auto in = [&](pair<int, int> w, int p, int q) { static map<pair<int, int>, array<int, 2>> cache; string s = str(w); int n = nn(w); if (n < N1) return p >= 0 && q >= 0 && p < (int)T.at(w).size() && q < 160 && T.at(w)[p][q]; int F = side(s, 0, 0, s.size() - 1), G = side(s, (s.size() - 1) & 1, 0, s.size() - 1), l = mu(n); if (p < 0 || q < 0 || p >= F || q >= G) return false; if (!((p < P0 && q >= l) || (q < P0 && p >= l) || (F - 1 - p < P0 && G - 1 - q >= l) || (G - 1 - q < P0 && F - 1 - p >= l))) return false; return !bad(s, w, F, G, p, q); };
    long t1 = 0, f1 = 0, t2 = 0, f2 = 0; int lastf = 0; long pr = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : t1, f1, t2, f2)
    for (int n = R; n <= N; n++) for (auto w : by[n]) { string s = str(w); int L = s.size(), E = L - 1, F = side(s, 0, 0, E), G = side(s, E & 1, 0, E); const M& r = T.at(w); struct Ct { pair<int, int> X, Y; int Gx, P, Q; }; vector<Ct> cs;
      for (int k = 0; k < E; k++) { pair<int, int> X, Y; if (w.second < 0) X = {k + 1, -1}, Y = {L - k - 1, -1}; else if (k < w.first) X = {k + 1, -1}, Y = {w.first - k - 1, w.second}; else X = {w.first, k - w.first}, Y = {L - k - 1, -1}; cs.push_back({X, Y, side(s, E & 1, 0, k), side(s, k & 1, 0, k), side(s, (k + 1) & 1, k + 1, E)}); }
      for (int p = 0; p < P0; p++) for (int q = mu(n); q < G; q++) if (!bad(s, w, F, G, p, q)) { t1++; if (!r[p][q]) { f1++;
#pragma omp critical
          { lastf = max(lastf, n); if (getenv("LIST2")) printf("false? %s n=%d p=%d q=%d mu=%d\n", ("1^" + to_string(w.first) + " " + to_string(w.second)).c_str(), n, p, q, mu(n)); } }
        if (n >= N1) { t2++; bool ok = false; for (auto& u : cs) { if (q < u.Gx) break; for (int e = 0; e < min(u.P, u.Q) && !ok; e++) { int d = e; ok = in(u.X, p, u.P - 1 - d) && in(u.Y, d, q - u.Gx); } if (ok) break; } if (!ok) { f2++;
#pragma omp critical
            if (pr++ < 25) printf("one cut not enough: 1^%d 0 1^%d n=%d p=%d q=%d mu=%d G=%d\n", w.first, w.second, n, p, q, mu(n), G); } } } }
    printf("A(%d), offset %d, %d..%d nodes: not in the tables %ld of %ld, largest n %d\none cut into tables (below %d nodes) or A(%d), n=%d..%d: not reached %ld of %ld\n", P0, off, R, N, f1, t1, lastf, N1, P0, N1, N, f2, t2); }
  printf("statement A, 24..%d nodes, class with at most one bare spine node: not met %ld of %ld\ncombs: parity pairs not met %ld of %ld\n", N, miss, tot, combm, combt); }
