// axisbuild < words : the cut of SUM.md section 3 carried out.  For each word and random p in {0,1}, q: cut, label both pieces by search, join, and test the result from the definition of an alpha-labelling.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t U;
struct W { int L, n; int s[2]; bool o[64]; bool one(int i) const { return o[i]; } bool isnode(int v) const { return v < L || o[v - L]; } int side(int v) const { return v < L ? (v & 1) : !((v - L) & 1); } };
#include "../../notes/proofs/check_sameside/search.h"
static W mk(const string& s) { W w; w.L = s.size(); w.n = 0; w.s[0] = w.s[1] = 0; for (int i = 0; i < w.L; i++) w.o[i] = s[i] == '1'; for (int v = 0; v < 2 * w.L; v++) if (w.isnode(v)) w.s[w.side(v)]++, w.n++; return w; }
int main() { vector<string> ws; string l; while (cin >> l) ws.push_back(l); long built = 0, wrong = 0, not_ = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : built, wrong, not_)
  for (size_t h = 0; h < ws.size(); h++) { const string& s = ws[h]; mt19937 r(h + 1); int L = s.size(); W w = mk(s); int gs = (L - 1) & 1, G = w.s[gs], p = r() % 2, q = 18 + r() % max(1, G - 18 - 16); bool done = false;
    for (int k = 0; k < L - 1 && !done; k++) { if ((k & 1) != gs) continue; W x = mk(s.substr(0, k + 1)), y = mk(s.substr(k + 1)); int Gx = x.s[gs]; if ((Gx != q && Gx != q - 1) || x.n < 20 || y.n < 20 || x.n > 62 || y.n > 62) continue; int ou = (k + 1) & 1; int Hy = y.s[0];
      for (int d = 4; d < min(Gx - 4, Hy) && !done; d++) { Mrv A, B; A.init(x); B.init(y); A.rng.seed(h); B.rng.seed(h); int a[128], b[128]; bool f = false, g = false; for (int z = 0; z < 6 && !f; z++) f = A.run(0, -1, 1ull << p, 1ull << (Gx - 1 - d), 20000, a); for (int z = 0; f && z < 6 && !g; z++) g = B.run(0, -1, 1ull << d, 1ull << (q - Gx), 20000, b); if (!f || !g) continue;
        // join: places of w; node numbering: spine i, leaf of i = L + i
        vector<int> pl(2 * L, -1); for (int i = 0; i <= k; i++) { pl[i] = a[i]; if (s[i] == '1') pl[L + i] = a[x.L + i]; } for (int i = k + 1; i < L; i++) { int j = i - k - 1; pl[i] = b[j] + x.s[i & 1]; if (s[i] == '1') pl[L + i] = b[y.L + j] + x.s[!(i & 1)]; } (void)ou;
        set<pair<int, int>> P; set<int> S; bool ok = pl[0] == p && pl[L - 1] == q; for (int v = 0; v < 2 * L; v++) if (w.isnode(v)) { ok &= pl[v] >= 0 && pl[v] < w.s[w.side(v)]; P.insert({w.side(v), pl[v]}); } ok &= (int)P.size() == w.n; for (int i = 0; i + 1 < L; i++) S.insert(pl[i] + pl[i + 1]); for (int i = 0; i < L; i++) if (s[i] == '1') S.insert(pl[i] + pl[L + i]); ok &= (int)S.size() == w.n - 1 && *S.begin() == 0 && *S.rbegin() == w.n - 2; built++; wrong += !ok; done = true; } }
    not_ += !done; }
  printf("words %zu: built and tested %ld, wrong %ld, not built (piece search gave up or no such cut) %ld\n", ws.size(), built, wrong, not_); }
