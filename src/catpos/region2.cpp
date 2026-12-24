// region2 NB NT < words : like region.cpp but only E2 (exact end pairs) and H2 (v on t, one end on p, far end free); K = v on t, both ends free.
// Env CORNER (default 5), PIC=1 pictures of E2, PH=step (1-based) picture of H2 for that spine node.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned __int128 B; const B one = 1; const int C0 = getenv("CORNER") ? atoi(getenv("CORNER")) : 5; int NB, NT; const double GA = getenv("GAMMA") ? atof(getenv("GAMMA")) : 0;
typedef vector<B> Tb;
struct Wd { string w; int L; vector<int> pre[2]; Wd(const string& x) : w(x), L(x.size()) { for (int c = 0; c < 2; c++) { pre[c] = {0}; for (int i = 0; i < L; i++) pre[c].push_back(pre[c][i] + ((i & 1) == c || w[i] == '1')); } }
  int sz(int c, int i, int j) const { return pre[c][j + 1] - pre[c][i]; } int n(int i, int j) const { return sz(0, i, j) + sz(1, i, j); }
  bool ones(int i, int j, int ex = -1) const { for (int k = i + 1; k < j; k++) if (w[k] == '0' && k != ex) return false; return true; } };
static int ext(int p, int F) { int c = max(C0, (int)(GA * F)); return p < c ? 1 : p >= F - c ? 2 : 0; }
static int ext5(int p, int F) { return p < C0 ? 1 : p >= F - C0 ? 2 : 0; }
static B rv(B m, int k) { B r = 0; for (int i = 0; i < k; i++) if (m >> i & 1) r |= one << (k - 1 - i); return r; }
static int par(const Wd& W, int i, int j) { return ((W.sz(0, i, j) - 1) * (W.sz(1, i, j) - 1)) & 1; }
struct E2 { vector<vector<Tb>> P, R; };
static E2 pairs(const Wd& W) { int L = W.L; E2 e; e.P.assign(L, vector<Tb>(L)); e.R = e.P; vector<vector<pair<int, int>>> by(W.n(0, L - 1) + 1); for (int i = 0; i < L; i++) for (int j = i; j < L; j++) if (W.n(i, j) >= NB) by[W.n(i, j)].push_back({i, j});
  for (auto& lv : by) {
#pragma omp parallel for schedule(dynamic, 4)
    for (size_t h = 0; h < lv.size(); h++) { int i = lv[h].first, j = lv[h].second, n = W.n(i, j), F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j); Tb T(F, 0); bool same = !((i ^ j) & 1);
      if (n <= NT) { bool on = W.ones(i, j); int pr = par(W, i, j); for (int p = 0; p < F; p++) for (int q = 0; q < G; q++) { if (same && p == q) continue; int a = ext(p, F), b = ext(q, G); if (a && a == b) continue; if (on && ((pr + (W.w[i] == '1') * p + (W.w[j] == '1') * q) & 1)) continue; T[p] |= one << q; } }
      else for (int k = i; k < j; k++) { const Tb &X = e.P[i][k], &Y = e.P[k + 1][j], &XR = e.R[i][k]; if (X.empty() || Y.empty()) continue; int Qy = Y.size(), Gx = W.sz(j & 1, i, k), Fy = W.sz(i & 1, k + 1, j), m = min(W.sz(k & 1, i, k), Qy); for (int p = 0; p < (int)X.size(); p++) { B o = 0, o2 = 0; for (int d = 0; d < m; d++) { if (XR[p] >> d & 1) o |= Y[d]; if (X[p] >> d & 1) o2 |= Y[Qy - 1 - d]; } T[p] |= o << Gx; T[p + Fy] |= o2; } }
      e.P[i][j] = T; for (auto& x : T) x = rv(x, G); e.R[i][j] = T; } } return e; }
// H2 for v, near end = left end i, segment [i..L-1], far end free. H[i][t] = set of p. Uses E2 of W.
static vector<Tb> H2(const Wd& W, const E2& e, int s, bool leaf, vector<char>* K, int upto) { int L = W.L, side = leaf ? !(s & 1) : s & 1; bool bare = !leaf && W.w[s] == '0'; vector<Tb> H(L);
  for (int i = s; i >= upto; i--) { int n = W.n(i, L - 1); if (n < NB) continue; int F = W.sz(i & 1, i, L - 1), S = W.sz(side, i, L - 1); Tb T(S, 0); bool vf = !leaf && s == i;
    if (n > NT && vf) { for (int k = i; k < L - 1; k++) { const Tb &X = e.P[i][k], &XR = e.R[i][k]; if (X.empty() || W.n(k + 1, L - 1) < NB || (W.ones(k + 1, L - 1) && W.w[L - 1] == '0' && W.w[k + 1] == '1')) continue; int m = min(W.sz(k & 1, i, k), W.sz((k + 1) & 1, k + 1, L - 1)), Fy = W.sz(i & 1, k + 1, L - 1); for (int p = 0; p < (int)X.size(); p++) { if (XR[p] & ((one << m) - 1)) T[p] |= one << p; if (X[p] & ((one << m) - 1)) T[p + Fy] |= one << (p + Fy); } } } // first end = v: E2 piece, then a free piece
    else if (n <= NT) { bool kn = W.ones(i, L - 1, bare ? s : -1) && W.w[L - 1] == '0'; int pr = par(W, i, L - 1); for (int t = 0; t < S; t++) for (int p = 0; p < F; p++) { if (vf) { if (p == t && !(kn && ((pr + (W.w[i] == '1') * p) & 1))) T[t] |= one << p; continue; } if (side == (i & 1) && p == t) continue; int a = ext(p, F), b = ext5(t, S); if (a && a == b) continue; if (s - i <= 3 && (a || b)) continue; if (kn && ((pr + (W.w[i] == '1') * p + (bare ? t : 0)) & 1)) continue; T[t] |= one << p; } }
    else { for (int k = i; k < s; k++) { const Tb &X = e.P[i][k], &Y = H[k + 1]; if (X.empty() || Y.empty()) continue; int P = W.sz(k & 1, i, k), Q = W.sz((k + 1) & 1, k + 1, L - 1), m = min(P, Q), Sx = W.sz(side, i, k), Fy = W.sz(i & 1, k + 1, L - 1);
        // transpose X: for depth d / place d the set of p
        Tb Xt(P, 0); for (int p = 0; p < (int)X.size(); p++) for (int z = 0; z < P; z++) if (X[p] >> z & 1) Xt[z] |= one << p;
        for (int t = 0; t < (int)Y.size(); t++) { B y = Y[t]; if (!y) continue; for (int d = 0; d < m; d++) { if (y >> d & 1) T[t + Sx] |= Xt[P - 1 - d]; if (y >> (Q - 1 - d) & 1) T[t] |= Xt[d] << Fy; } } }
      // v on the constrained side: x = [i..k], y free and able to take any place
      for (int k = s; k < L - 1; k++) { if (W.n(i, k) < NB || W.n(k + 1, L - 1) < NB) continue; int P = W.sz(k & 1, i, k), Q = W.sz((k + 1) & 1, k + 1, L - 1); if (P > Q) continue; if (W.ones(k + 1, L - 1) && W.w[L - 1] == '0' && W.w[k + 1] == '1') continue; if (k == s && 0) continue; Wd Z(W.w.substr(0, k + 1)); /* H2 of the shorter word */ static thread_local map<string, vector<Tb>> memo; string key = Z.w + (leaf ? "l" : "s") + to_string(s); auto it = memo.find(key); if (it == memo.end()) { if (memo.size() > 3000) memo.clear(); it = memo.emplace(key, H2(Z, e, s, leaf, nullptr, 0)).first; } const Tb& X = it->second[i]; if (X.empty()) continue; int Sy = W.sz(side, k + 1, L - 1), Fy = W.sz(i & 1, k + 1, L - 1); for (int t = 0; t < (int)X.size(); t++) { T[t] |= X[t]; T[t + Sy] |= X[t] << Fy; } } }
    H[i] = T; }
  return H; }
int main(int c, char** a) { NB = atoi(a[1]); NT = atoi(a[2]); int step = getenv("VSTEP") ? atoi(getenv("VSTEP")) : 1; string line; long bad = 0, all = 0; while (cin >> line) { Wd W(line), M(string(line.rbegin(), line.rend())); int L = W.L, n = W.n(0, L - 1); E2 e = pairs(W), f = pairs(M); printf("%s n=%d sides %d %d\n", line.c_str(), n, W.sz(0, 0, L - 1), W.sz(1, 0, L - 1));
    if (getenv("PIC")) for (auto x : e.P[0][L - 1]) { for (int q = 0; q < W.sz((L - 1) & 1, 0, L - 1); q++) putchar(x >> q & 1 ? '#' : '.'); putchar('\n'); }
    vector<string> out(2 * L); long b1 = 0, a1 = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : b1, a1)
    for (int v = 0; v < 2 * L; v++) { int s = v % L; bool leaf = v >= L; if ((leaf && W.w[s] == '0') || s % step) continue; int side = leaf ? !(s & 1) : s & 1, S = W.sz(side, 0, L - 1); vector<char> ok(S, 0);
      for (int r = 0; r < 2; r++) { const Wd& U = r ? M : W; const E2& g = r ? f : e; int s1 = r ? L - 1 - s : s, sd = leaf ? !(s1 & 1) : s1 & 1; auto H = H2(U, g, s1, leaf, nullptr, 0); if (getenv("PH") && atoi(getenv("PH")) == s + 1 && !leaf && !r) {
#pragma omp critical
          for (auto x : H[0]) { for (int p = 0; p < U.sz(0, 0, L - 1); p++) putchar(x >> p & 1 ? '#' : '.'); putchar('\n'); } }
        for (int t = 0; t < S; t++) if (H[0][t]) ok[t] = 1;
        for (int k = 0; k < s1; k++) if (!H[k + 1].empty() && U.n(0, k) >= NB) { if (U.ones(0, k) && U.w[0] == '0' && U.w[k] == '1') continue; int P = U.sz(k & 1, 0, k), Q = U.sz((k + 1) & 1, k + 1, L - 1), m = min(P, Q), Sx = U.sz(sd, 0, k); for (int t = 0; t < (int)H[k + 1].size(); t++) { B y = H[k + 1][t]; for (int d = 0; d < m; d++) { if (y >> d & 1) ok[t + Sx] = 1; if (y >> (Q - 1 - d) & 1) ok[t] = 1; } } } }
      string o = "  v=" + to_string(s + 1) + (leaf ? "l " : W.w[s] == '0' ? "0 " : "s "); int z = 0; for (char x : ok) o += x ? '#' : '.', z += !x; b1 += z; a1 += S; if (z) out[v] = o; }
    bad += b1; all += a1; printf("   places of v not derived: %ld of %ld\n", b1, a1); for (auto& o : out) if (!o.empty()) puts(o.c_str()); fflush(stdout); }
  printf("TOTAL not derived %ld of %ld\n", bad, all); }
