// threecut BETA LO HI SAMPLES : the short cut lemma of HALF.md section 3: of the three E-steps among c0-7 .. c0-2 (left cuts) one always gives a usable cut, with margin BETA + 16.  Random words of surplus <= BETA.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<int> V; int BE;
struct Q { V w; int L, s; bool leaf; int R, E; }; // w[1..L], v at step s (leaf or spine node); E = parity of the E-steps; R = 0: v on E, 1: v on O
static Q mir(const Q& q) { Q r = q; for (int i = 1; i <= q.L; i++) r.w[i] = q.w[q.L + 1 - i]; r.s = q.L + 1 - q.s; r.E = (q.L + 1 - q.E) & 1; return r; }
static bool isE(const Q& q, int i) { return (i & 1) == q.E; }
static int inc(const Q& q, int i) { return (isE(q, i) == (q.R == 0)) ? 1 : q.w[i]; }
static int gg(const Q& q, int c) { int g = 0; for (int i = 1; i <= q.L; i++) g += i <= c ? inc(q, i) : -inc(q, i); return g; }
// ---- check: left cut c|c+1, v at a step >= c+2 ----
// tight(p, s, leaf): word p[1..l], v at step s: shapes A-D at the left end
static bool tightL(const V& p, int s, bool leaf, bool& B0) { int l = p.size() - 1; B0 = false; int from = leaf ? s + 1 : s == 1 ? 2 : s; if (s > 2) return false; if (!leaf && p[s]) return false; int r = 0; while (from + r < l && !p[from + r]) r++; for (int i = 2; i < l; i++) if (!p[i] && (i < from || i >= from + r)) return false;
  if (r > 2) return false; if (leaf && s == 1) return true; if (!leaf && s == 1) { B0 = r >= 1 && !p[l]; return r >= 1; } if (leaf) return r >= 1; return r == 2; }
static bool check(const Q& q, int c) { if (c < 4 || c > q.L - 4 || q.s < c + 2) return false; V x(1, 9), y(1, 9); for (int i = 1; i <= c; i++) x.push_back(q.w[i]); for (int i = c + 1; i <= q.L; i++) y.push_back(q.w[i]); int s = q.s - c, l = q.L - c; bool B0;
  int n[2][2] = {{0, 0}, {0, 0}}; for (int i = 1; i <= q.L; i++) { int a = isE(q, i) ? 0 : 1; n[i > c][a]++; if (q.w[i]) n[i > c][1 - a]++; } int P = isE(q, c) ? 0 : 1, O = 1 - P;
  if (n[0][q.R] > n[1][q.R]) return false; bool xf = false, yf = false; for (int i = 2; i < c; i++) xf |= !x[i]; for (int i = 2; i < l; i++) yf |= !y[i] && (q.leaf || i != s); 
  V xr = x, yr = y; reverse(xr.begin() + 1, xr.end()); reverse(yr.begin() + 1, yr.end()); bool tn = tightL(y, s, q.leaf, B0), tf = tightL(yr, l + 1 - s, q.leaf, B0); int d = n[1][O] - n[0][P]; if (d > BE + 16) return false;
  if (!(xf || x[c] || !x[1])) return false; if (!(yf || y[1] || (!y[l] && (q.leaf || q.w[q.s])))) return false; if (tightL(xr, 1, false, B0) && !B0) return false; if (tn) return false; if (tf && !(y[1] && (xf || n[1][q.R] >= n[0][q.R] + 2))) return false; return true; }
static bool inU(const V& w, int L, int E) { int d = 0; for (int i = 1; i <= L; i++) { if (i > 2 && !w[i] && !w[i - 1] && !w[i - 2]) return false; if (i > 1 && i < L) { if (!w[i]) d = max(0, d + ((i & 1) == E ? -1 : 1)); if (d > BE) return false; } } return true; }

int main(int c, char** a) { BE = atoi(a[1]); int lo = atoi(a[2]), hi = atoi(a[3]), N = atoi(a[4]); long tot = 0, bad = 0, h[4] = {0, 0, 0, 0}; for (int L = lo; L <= hi; L++) { mt19937 r(L * 31 + BE); for (int k = 0; k < N; k++) { V w(L + 1, 1); int E = r() & 1, d = 0, p[2]; for (int& x : p) { int t = r() % 4; x = t == 0 ? 1 : t == 1 ? 100 : r() % 100; } bool hole = r() % 2; int c1 = r() % L, c2 = r() % L; if (c1 > c2) swap(c1, c2);
      for (int i = 1; i <= L; i++) { bool e = (i & 1) == E; bool z = (int)(r() % 100) < p[e]; if (hole && i > c1 && i < c2) z = r() % 50 == 0; if (!z || (i > 2 && !w[i - 1] && !w[i - 2])) continue; if (i > 1 && i < L) { int D = max(0, d + (e ? -1 : 1)); if (D > BE) continue; d = D; } w[i] = 0; } if (!inU(w, L, E)) { puts("generator"); return 1; }
      for (int s = 1; s <= L; s++) for (int lf = 0; lf <= w[s]; lf++) { Q q{w, L, s, (bool)lf, 0, E}; q.R = (isE(q, s) != (bool)lf) ? 0 : 1; for (int tr = 0; tr < 2; tr++) { int c0 = 0, g = gg(q, 0); for (int i = 1; i <= L; i++) { g += 2 * inc(q, i); if (g <= 0) c0 = i; } if (s < c0 + 1) { q = mir(q); continue; } int u = 0; for (int i = c0 - 7; i <= c0 - 2; i++) if (i > 3 && isE(q, i)) u += check(q, i); h[u]++; tot++; if (!u) { if (bad++ < 5) { for (int i = 1; i <= L; i++) printf("%d", q.w[i]); printf(" s=%d%s c0=%d\n", q.s, lf ? "leaf" : "", c0); } } break; } } } }
  printf("beta %d, letters %d-%d: pairs %ld, none of the three usable %ld (usable: one %ld, two %ld, three %ld)\n", BE, lo, hi, tot, bad, h[1], h[2], h[3]); }
