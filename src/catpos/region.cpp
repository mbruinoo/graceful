// region NB NT WORD... : exact demands derived by nested cuts from an assumed base.
// Assumed: for segments with NB..NT nodes every triple (v on t, first on p, last on q) outside the corners (rule `base`) is met.
// Larger segments: a triple counts only if some cut x|y (x outer or x inner) gives two triples / pairs that count.  Pieces < NB nodes are not used.
// Output per word: pairs (p,q) derived; per v the places t derived with some p, q.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned __int128 B; const int C0 = getenv("CORNER") ? atoi(getenv("CORNER")) : 5; int NB, NT;
struct Seg { int F, G, n, L, s[2]; }; // s[c] = nodes on absolute side c; first on side a, last on side b
struct Wd { string w; int L; vector<int> pre[2]; Wd(const string& x) : w(x), L(x.size()) { for (int c = 0; c < 2; c++) { pre[c] = {0}; for (int i = 0; i < L; i++) pre[c].push_back(pre[c][i] + ((i & 1) == c || w[i] == '1')); } }
  int sz(int c, int i, int j) const { return pre[c][j + 1] - pre[c][i]; } int n(int i, int j) const { return sz(0, i, j) + sz(1, i, j); }
  bool ones(int i, int j) const { for (int k = i + 1; k < j; k++) if (w[k] == '0') return false; return true; } };
static int ext(int p, int F) { return p < C0 ? 1 : p >= F - C0 ? 2 : 0; }
static int par(const Wd& W, int i, int j, int p, int q, int vt) { int A = W.sz(0, i, j), D = W.sz(1, i, j); return (((A - 1) * (D - 1)) + (W.w[i] == '1') * p + (W.w[j] == '1') * q + vt) & 1; }
static bool pairbase(const Wd& W, int i, int j, int p, int q) { int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j); if (((i ^ j) & 1) == 0 && p == q) return false; int a = ext(p, F), b = ext(q, G); if (a && a == b) return false; if (W.ones(i, j) && par(W, i, j, p, q, 0)) return false; return true; }
typedef vector<B> Tb; // [p] -> set of q
int main(int c, char** a) { NB = atoi(a[1]); NT = atoi(a[2]); int step = getenv("VSTEP") ? atoi(getenv("VSTEP")) : 1; bool full = getenv("PIC");
  for (int A = 3; A < c; A++) { Wd W(a[A]); int L = W.L; const B one = 1; vector<vector<Tb>> P(L, vector<Tb>(L)); auto mask = [&](int k) { return k >= 128 ? ~(B)0 : (one << k) - 1; };
    auto Xd = [&](int i, int k) { // for x = i..k: Xo[p] = depths of z (x outer), Xi[p] = places of z (x inner)
      return 0; }; (void)Xd;
    vector<pair<int, int>> sg; for (int i = 0; i < L; i++) for (int j = i; j < L; j++) if (W.n(i, j) >= NB) sg.push_back({W.n(i, j), i * 1000 + j}); sort(sg.begin(), sg.end());
    auto rv = [&](B m, int k) { B r = 0; for (int i = 0; i < k; i++) if (m >> i & 1) r |= one << (k - 1 - i); return r; };
    // reversed copy of P rows for depth
    vector<vector<Tb>> R(L, vector<Tb>(L));
    for (auto& e : sg) { int i = e.second / 1000, j = e.second % 1000, n = e.first, F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j); Tb T(F, 0);
      if (n <= NT) { for (int p = 0; p < F; p++) for (int q = 0; q < G; q++) if (pairbase(W, i, j, p, q)) T[p] |= one << q; }
      else for (int k = i; k < j; k++) { if (P[i][k].empty() || P[k + 1][j].empty()) continue; const Tb &X = P[i][k], &Y = P[k + 1][j]; const Tb& XR = R[i][k]; int Px = W.sz(k & 1, i, k), Qy = W.sz((k + 1) & 1, k + 1, j), Gx = W.sz(j & 1, i, k), Fy = W.sz(i & 1, k + 1, j), m = min(Px, Qy);
        for (int p = 0; p < (int)X.size(); p++) { B o = 0; for (int d = 0; d < m; d++) if (XR[p] >> d & 1) o |= Y[d]; T[p] |= o << Gx; // x outer: depth of z = place of u
          o = 0; for (int d = 0; d < m; d++) if (X[p] >> d & 1) o |= Y[Qy - 1 - d]; T[p + Fy] |= o; } } // x inner: place of z = depth of u
      P[i][j] = T; for (auto& x : T) x = rv(x, G); R[i][j] = T; }
    const Tb& T = P[0][L - 1]; int F = W.sz(0, 0, L - 1), G = W.sz((L - 1) & 1, 0, L - 1), n = W.n(0, L - 1); long cnt = 0; for (auto x : T) cnt += __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); printf("%s n=%d sides %d %d: end pairs derived %ld of %d\n", W.w.c_str(), n, W.sz(0, 0, L - 1), W.sz(1, 0, L - 1), cnt, F * G - (L & 1 ? F : 0));
    if (full) for (int p = 0; p < F; p++) { for (int q = 0; q < G; q++) putchar(T[p] >> q & 1 ? '#' : '.'); putchar('\n'); }
    if (getenv("ENDS")) continue;
    // interior v
    vector<string> outs(2 * L); long miss = 0, all = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : miss, all)
    for (int v = 0; v < 2 * L; v++) { int s = v % L; bool leaf = v >= L; if (leaf && W.w[s] == '0') continue; if (s % step) continue; int side = leaf ? !(s & 1) : s & 1;
      vector<vector<vector<Tb>>> V(s + 1, vector<vector<Tb>>(L)); // V[i][j][t][p]
      bool bare = !leaf && W.w[s] == '0';
      for (auto& e : sg) { int i = e.second / 1000, j = e.second % 1000, n = e.first; if (i > s || j < s) continue; int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j), H = W.sz(side, i, j); vector<Tb> T(H, Tb(F, 0));
        if (n <= NT) { bool on = W.ones(i, j) || (bare && [&] { for (int k = i + 1; k < j; k++) if (k != s && W.w[k] == '0') return false; return true; }()); int near = min(s - i, j - s);
          for (int t = 0; t < H; t++) for (int p = 0; p < F; p++) { bool vf = !leaf && s == i, vl = !leaf && s == j; if (vf && p != t) continue; if (!vf && side == (i & 1) && p == t) continue; int ep = ext(p, F), et = ext(t, H); for (int q = 0; q < G; q++) { if (vl && q != t) continue; if (!vl && side == (j & 1) && q == t) continue; int eq = ext(q, G); if (((i ^ j) & 1) == 0 && p == q) continue;
              if (ep && ep == eq) continue; if (!vf && !vl) { if (et && (et == ep || et == eq)) continue; if (near <= 3 && (ep || eq || et)) continue; }
              if (on && par(W, i, j, p, q, bare && !vf && !vl ? t : 0)) continue; T[t][p] |= one << q; } } }
        else for (int k = i; k < j; k++) { int Px = W.sz(k & 1, i, k), Qy = W.sz((k + 1) & 1, k + 1, j), Gx = W.sz(j & 1, i, k), Fy = W.sz(i & 1, k + 1, j), m = min(Px, Qy);
          if (k < s) { if (P[i][k].empty() || V[k + 1 > s ? s : k + 1][j].empty()) continue; const Tb &X = P[i][k], &XR = R[i][k]; const auto& Y = V[k + 1][j]; int Hx = W.sz(side, i, k);
            for (int t = 0; t < (int)Y.size(); t++) for (int p = 0; p < (int)X.size(); p++) { B o = 0, o2 = 0; for (int d = 0; d < m; d++) { if (XR[p] >> d & 1) o |= Y[t][d]; if (X[p] >> d & 1) o2 |= Y[t][Qy - 1 - d]; } T[t + Hx][p] |= o << Gx; T[t][p + Fy] |= o2; } }
          else { if (V[i][k].empty() || P[k + 1][j].empty()) continue; const auto& X = V[i][k]; const Tb& Y = P[k + 1][j]; int Hy = W.sz(side, k + 1, j);
            for (int t = 0; t < (int)X.size(); t++) for (int p = 0; p < (int)X[t].size(); p++) { B x = X[t][p]; if (!x) continue; B o = 0, o2 = 0; for (int d = 0; d < m; d++) { if (x >> (Px - 1 - d) & 1) o |= Y[d]; if (x >> d & 1) o2 |= Y[Qy - 1 - d]; } T[t][p] |= o << Gx; T[t + Hy][p + Fy] |= o2; } } }
        V[i][j] = T; }
      string o = "  v=" + to_string(s + 1) + (leaf ? "l" : bare ? "0" : "s") + " "; const auto& T = V[0][L - 1]; int H = T.size(), bad = 0; for (int t = 0; t < H; t++) { bool ok = false; for (auto x : T[t]) ok |= x != 0; o += ok ? '#' : '.'; bad += !ok; } miss += bad; all += H; if (bad) outs[v] = o; }
    printf("   places of v derived: %ld of %ld\n", all - miss, all); int k = 0; for (auto& o : outs) if (!o.empty() && k++ < 40) puts(o.c_str()); fflush(stdout); } }
