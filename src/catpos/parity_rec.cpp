// parity_rec BASE N2 K : words with at most K bare inner nodes (a class closed under cutting).  Demands of statement A not excluded by parity count as met up to BASE nodes (assumed);
// above it a demand is met only if ONE cut takes it to met demands of pieces >= 24 nodes.  Losses are carried forward, so what is printed is what one-cut induction really misses.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; static int lam(int n) { return 7 * (n / 24) - 3; }
struct Wd { string w; int L; vector<int> pre[2], z; Wd(const string& x) : w(x), L(x.size()), z{0} { for (int c = 0; c < 2; c++) { pre[c] = {0}; for (int i = 0; i < L; i++) pre[c].push_back(pre[c][i] + ((i & 1) == c || w[i] == '1')); } for (char q : w) z.push_back(z.back() + (q == '0')); }
  int sz(int c, int i, int j) const { return pre[c][j + 1] - pre[c][i]; } int n(int i, int j) const { return sz(0, i, j) + sz(1, i, j); } int zin(int i, int j) const { return j - i < 2 ? 0 : z[j] - z[i + 1]; } };
static bool excl(const Wd& W, int i, int j, int p, int q) { int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j), k = 0, D = (W.sz(0, i, j) - 1) * (W.sz(1, i, j) - 1) + (W.w[i] == '1') * p + (W.w[j] == '1') * q;
  if (W.w[i] == '0' && W.w[i + 1] == '0' && (p == 0 || p == F - 1)) { k++; D += p ? W.sz((i + 1) & 1, i, j) - 1 : 0; } if (W.w[j] == '0' && W.w[j - 1] == '0' && (q == 0 || q == G - 1)) { k++; D += q ? W.sz((j - 1) & 1, i, j) - 1 : 0; } return W.zin(i, j) == k && (D & 1); }
// lost[word] = set of canonical (p,q), p on the first end in {0,1}, for the word read from its left; the mirror word holds the other direction
static unordered_map<string, set<pair<int, int>>> lost;
static bool met(const Wd& W, int i, int j, int p, int q) { int F = W.sz(i & 1, i, j), G = W.sz(j & 1, i, j), l = lam(W.n(i, j)); if (p < 0 || q < 0 || p >= F || q >= G || (!((i ^ j) & 1) && p == q) || excl(W, i, j, p, q)) return false;
  string s = W.w.substr(i, j - i + 1), t(s.rbegin(), s.rend()); auto ok = [&](const string& x, int P, int Q) { auto it = lost.find(x); return it == lost.end() || !it->second.count({P, Q}); };
  return (p <= 1 && q >= l && ok(s, p, q)) || (q <= 1 && p >= l && ok(t, q, p)) || (p >= F - 2 && G - 1 - q >= l && ok(s, F - 1 - p, G - 1 - q)) || (q >= G - 2 && F - 1 - p >= l && ok(t, G - 1 - q, F - 1 - p)); }
int main(int c, char** a) { int B = atoi(a[1]), N2 = atoi(a[2]), K = atoi(a[3]); int show = c > 4 ? atoi(a[4]) : 60; long T = 0, A = 0;
  for (int n = B + 1; n <= N2; n++) { set<string> S;
    for (int e = 0; e < 4; e++) for (int zc = 0; zc <= K; zc++) { int rest = n - (e & 1 ? 1 : 2) - (e & 2 ? 1 : 2) - zc; if (rest < 0 || rest & 1) continue; int in = rest / 2 + zc; vector<int> P(zc); function<void(int, int)> g = [&](int d, int from) { if (d == zc) { string s(in, '1'); for (int x : P) s[x] = '0'; s = (e & 1 ? "0" : "1") + s + (e & 2 ? "0" : "1"); if (s.find("000") == string::npos) S.insert(s); return; } for (int x = from; x < in; x++) P[d] = x, g(d + 1, x + 1); }; g(0, 0); }
    vector<string> ws(S.begin(), S.end()); vector<set<pair<int, int>>> bad(ws.size()); long all = 0, l = 0;
#pragma omp parallel for schedule(dynamic, 4) reduction(+ : all)
    for (size_t h = 0; h < ws.size(); h++) { Wd W(ws[h]); int E = W.L - 1, G = W.sz(E & 1, 0, E); for (int p = 0; p < 2; p++) for (int q = lam(n); q < G; q++) { if ((!(E & 1) && p == q) || excl(W, 0, E, p, q)) continue; all++; bool ok = false;
        for (int k = 0; k < E && !ok; k++) { if (W.n(0, k) < 24 || W.n(k + 1, E) < 24) continue; int Gx = W.sz(E & 1, 0, k), P = W.sz(k & 1, 0, k), Q = W.sz((k + 1) & 1, k + 1, E), m = min(P, Q); if (q < Gx) break; for (int d = 0; d < m && !ok; d++) ok = met(W, 0, k, p, P - 1 - d) && met(W, k + 1, E, d, q - Gx); }
        if (!ok) bad[h].insert({p, q}); } }
    for (size_t h = 0; h < ws.size(); h++) if (bad[h].size()) { for (auto [p, q] : bad[h]) { l++; if (show-- > 0) { string s; for (size_t i = 0; i < ws[h].size();) { size_t j = i; while (j < ws[h].size() && ws[h][j] == ws[h][i]) j++; s += ws[h][i] + ("^" + to_string(j - i)) + " "; i = j; } printf("  n=%d %s p=%d q=%d lambda=%d G=%d\n", n, s.c_str(), p, q, lam(n), Wd(ws[h]).sz((ws[h].size() - 1) & 1, 0, ws[h].size() - 1)); } } lost[ws[h]] = bad[h]; }
    T += l; A += all; if (l) printf("n=%d words %zu lost %ld of %ld\n", n, ws.size(), l, all); fflush(stdout); }
  printf("TOTAL base %d..%d K=%d lost %ld of %ld\n", B, N2, K, T, A); }
