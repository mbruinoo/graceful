// axis NB s k [NMAX] < words : does A(s,k) of w follow by ONE cut from A(s,k) of smaller words with >= NB nodes?
// A: first spine node on p in {0,1}, last on q with s*n-k <= q <= G-1, p != q if same side; excluded if no interior bare node and the mod 2 sum is wrong.  Mirror image too.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; int NB; double sg, kp;
struct Wd { string w; int L; vector<int> pre[2], z; Wd(const string& x) : w(x), L(x.size()), z{0} { for (int c = 0; c < 2; c++) { pre[c] = {0}; for (int i = 0; i < L; i++) pre[c].push_back(pre[c][i] + ((i & 1) == c || w[i] == '1')); } for (char q : w) z.push_back(z.back() + (q == '0')); }
  int sz(int c, int i, int j) const { return pre[c][j + 1] - pre[c][i]; } int n(int i, int j) const { return sz(0, i, j) + sz(1, i, j); } bool ones(int i, int j) const { return j - i < 2 || z[j] == z[i + 1]; } };
static const int STEP = getenv("STEP") ? atoi(getenv("STEP")) : 0, MOD = getenv("MOD") ? atoi(getenv("MOD")) : 7;
static double lam(int n) { return STEP ? max(4, MOD * (n / STEP) - (MOD - 4)) : sg * n - kp; }
static bool A(const Wd& W, int i, int j, int p, int q) { int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j); if (p < 0 || q < 0 || p >= F || q >= G || (!((i ^ j) & 1) && p == q)) return false; static const int SM = getenv("SMALL") ? atoi(getenv("SMALL")) : 0; double lo = lam(W.n(i, j)); if (W.n(i, j) <= SM && !(p < 5 && q < 5) && !(p >= F - 5 && q >= G - 5)) return !(W.ones(i, j) && (((W.sz(0, i, j) - 1) * (W.sz(1, i, j) - 1) + (W.w[i] == '1') * p + (W.w[j] == '1') * q) & 1)); if (!((p <= 1 && q >= lo) || (q <= 1 && p >= lo))) return false; return !(W.ones(i, j) && (((W.sz(0, i, j) - 1) * (W.sz(1, i, j) - 1) + (W.w[i] == '1') * p + (W.w[j] == '1') * q) & 1)); }
static bool cutok(const Wd& W, int k, int p, int q) { int L = W.L, P = W.sz(k & 1, 0, k), Q = W.sz((k + 1) & 1, k + 1, L - 1), Gx = W.sz((L - 1) & 1, 0, k), Fy = W.sz(0, k + 1, L - 1), m = min(P, Q); for (int d = 0; d < m; d++) { if (q >= Gx && A(W, 0, k, p, P - 1 - d) && A(W, k + 1, L - 1, d, q - Gx)) return true; if (p >= Fy && A(W, 0, k, p - Fy, d) && A(W, k + 1, L - 1, Q - 1 - d, q)) return true; } return false; }
int main(int c, char** a) { NB = atoi(a[1]); sg = atof(a[2]); kp = atof(a[3]); vector<string> ws; string l; while (cin >> l) ws.push_back(l); map<int, array<long, 3>> T; vector<string> ex;
#pragma omp parallel for schedule(dynamic, 1)
  for (size_t h = 0; h < 2 * ws.size(); h++) { string s = ws[h / 2]; if (h & 1) reverse(s.begin(), s.end()); Wd W(s); int L = W.L, n = W.n(0, L - 1), G = W.sz((L - 1) & 1, 0, L - 1); long b = 0, m = 0; for (int p = 0; p < 2; p++) for (int q = 0; q < G; q++) if (q >= lam(n) && A(W, 0, L - 1, p, q)) { m++; bool ok = false; for (int k = 0; k < L - 1 && !ok; k++) if (W.n(0, k) >= NB && W.n(k + 1, L - 1) >= NB) ok = cutok(W, k, p, q); if (!ok) { b++;
#pragma omp critical
          if (ex.size() < 12) ex.push_back(s + " n=" + to_string(n) + " p=" + to_string(p) + " q=" + to_string(q) + " of " + to_string(G)); } }
#pragma omp critical
    { auto& t = T[n]; t[0] += b; t[1] += m; t[2]++; } }
  for (auto& t : T) printf("n=%d words %ld: lost %ld of %ld\n", t.first, t.second[2], t.second[0], t.second[1]); for (auto& e : ex) puts(e.c_str()); }
