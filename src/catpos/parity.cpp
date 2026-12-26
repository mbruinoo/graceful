// parity MODE N1 N2 K : is every demand of statement A (not excluded) reached by ONE cut into demands of A (not excluded), pieces >= 24 nodes?  lambda(n) = 7 floor(n/24) - 3.
// A for a piece, all four forms: one end on place 0/1, other on place >= lambda; or turned inside out.  Excluded: all two-neighbour nodes known mod 2 with the wrong sum; known = ends, and the bare node next to a bare end that stands on its extreme place.
// MODE Z: all words with at most K bare inner nodes, n = N1..N2.  MODE T: K random words of each trouble shape per n.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; static int lam(int n) { return 7 * (n / 24) - 3; }
static const bool NOF = getenv("NOF"); // NOF=1: leave out 1..1 0 1..1 with one end on 1 and the other on the number of steps from that end to the bare node (four forms)
struct Wd { string w; int L; vector<int> pre[2], z; Wd(const string& x) : w(x), L(x.size()), z{0} { for (int c = 0; c < 2; c++) { pre[c] = {0}; for (int i = 0; i < L; i++) pre[c].push_back(pre[c][i] + ((i & 1) == c || w[i] == '1')); } for (char q : w) z.push_back(z.back() + (q == '0')); }
  int sz(int c, int i, int j) const { return pre[c][j + 1] - pre[c][i]; } int n(int i, int j) const { return sz(0, i, j) + sz(1, i, j); } int zin(int i, int j) const { return j - i < 2 ? 0 : z[j] - z[i + 1]; } };
static bool excl(const Wd& W, int i, int j, int p, int q) { int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j), k = 0, D = (W.sz(0, i, j) - 1) * (W.sz(1, i, j) - 1) + (W.w[i] == '1') * p + (W.w[j] == '1') * q;
  if (W.w[i] == '0' && W.w[i + 1] == '0' && (p == 0 || p == F - 1)) { k++; D += p ? W.sz((i + 1) & 1, i, j) - 1 : 0; } if (W.w[j] == '0' && W.w[j - 1] == '0' && (q == 0 || q == G - 1)) { k++; D += q ? W.sz((j - 1) & 1, i, j) - 1 : 0; } if (W.zin(i, j) == k && (D & 1)) return true;
  if (NOF && W.zin(i, j) == 1 && W.w[i] == '1' && W.w[j] == '1') { int s = i + 1; while (W.w[s] == '1') s++; int a = s - i + 1, b = j - s + 1; if ((p == 1 && q == a) || (q == 1 && p == b) || (p == F - 2 && q == G - 1 - a) || (q == G - 2 && p == F - 1 - b)) return true; } return false; } // left-out family
static int form(const Wd& W, int i, int j, int p, int q) { int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j), l = lam(W.n(i, j)); if (p < 0 || q < 0 || p >= F || q >= G || (!((i ^ j) & 1) && p == q)) return 0; int f = (p <= 1 && q >= l) ? 1 : (q <= 1 && p >= l) ? 2 : (p >= F - 2 && G - 1 - q >= l) ? 3 : (q >= G - 2 && F - 1 - p >= l) ? 4 : 0; return f && !excl(W, i, j, p, q) ? f : 0; }
int main(int c, char** a) { char M = a[1][0]; int N1 = atoi(a[2]), N2 = atoi(a[3]), K = atoi(a[4]); long lostT = 0, allT = 0; vector<string> ex; long use[5] = {};
  for (int n = N1; n <= N2; n++) { set<string> S; auto nd = [](const string& s) { return (int)s.size() + (int)count(s.begin(), s.end(), '1'); }; mt19937 r(n);
    if (M == 'Z') { for (int e = 0; e < 4; e++) for (int zc = 0; zc <= K; zc++) { int rest = n - (e & 1 ? 1 : 2) - (e & 2 ? 1 : 2) - zc; if (rest < 0 || rest & 1) continue; int in = rest / 2 + zc; vector<int> P(zc); function<void(int, int)> g = [&](int d, int from) { if (d == zc) { string s(in, '1'); for (int x : P) s[x] = '0'; s = (e & 1 ? "0" : "1") + s + (e & 2 ? "0" : "1"); if (s.find("000") == string::npos) S.insert(s); return; } for (int x = from; x < in; x++) P[d] = x, g(d + 1, x + 1); }; g(0, 0); } }
    else { auto rnd = [&](int m, bool z0) { while (1) { int p0 = r() % 100, p1 = r() % 100; string s; int l = m; while (l > 0) { bool z = (int)(r() % 100) < (s.size() & 1 ? p1 : p0); int k = s.size(); if ((k > 1 && s[k - 1] == '0' && s[k - 2] == '0') || (k == 1 && z0 && s[0] == '0')) z = false; if (l == 1) z = true; s += z ? '0' : '1'; l -= z ? 1 : 2; } if ((z0 ? "0" + s : s).find("000") == string::npos) return s; } };
      for (int q = 0; q < K; q++) { int k = 8 + r() % (n / 2 - 16); string h = string(k, '1') + "0"; int m = n - nd(h); if (m < 6) continue; string s = h + rnd(m, true); S.insert(s); reverse(s.begin(), s.end()); S.insert(s); } }
    vector<string> ws(S.begin(), S.end()); long lost = 0, all = 0;
#pragma omp parallel for schedule(dynamic, 16) reduction(+ : lost, all)
    for (size_t h = 0; h < ws.size(); h++) { Wd W(ws[h]); int E = W.L - 1, G = W.sz(E & 1, 0, E); vector<int> cuts; for (int k = 0; k < E; k++) if (W.n(0, k) >= 24 && W.n(k + 1, E) >= 24) cuts.push_back(k);
      for (int p = 0; p < 2; p++) for (int q = lam(n); q < G; q++) { if (excl(W, 0, E, p, q)) continue; all++; bool ok = false; for (int k : cuts) { int Gx = W.sz(E & 1, 0, k), P = W.sz(k & 1, 0, k), Q = W.sz((k + 1) & 1, k + 1, E), m = min(P, Q); if (q < Gx) break; for (int d = 0; d < m && !ok; d++) ok = form(W, 0, k, p, P - 1 - d) && form(W, k + 1, E, d, q - Gx); if (ok) break; }
        if (!ok) { lost++;
#pragma omp critical
          if (ex.size() < 400) ex.push_back(ws[h] + " n=" + to_string(n) + " p=" + to_string(p) + " q=" + to_string(q) + " of " + to_string(G)); } } }
    if (N2 - N1 < 12 || lost) printf("n=%d words %zu lost %ld of %ld\n", n, ws.size(), lost, all); lostT += lost; allT += all; fflush(stdout); }
  for (auto& e : ex) puts(e.c_str()); printf("TOTAL %c %d..%d: lost %ld of %ld\n", M, N1, N2, lostT, allT); }
