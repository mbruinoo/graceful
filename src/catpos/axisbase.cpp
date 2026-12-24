// axisbase N LIMIT Q0 [WORDS] : statement A at N nodes by search alone: first spine node on p in {0,1}, last on every q >= Q0, every word without 000 (both directions); WORDS > 0: that many random picks from the full list.
// Unmet demands are printed unless excluded mod 2 (no interior bare node, or 0 0 1..1 with p = 0, or its mirror for q at the top).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t U;
struct W { int L, n; int s[2]; bool o[64]; bool one(int i) const { return o[i]; } bool isnode(int v) const { return v < L || o[v - L]; } int side(int v) const { return v < L ? (v & 1) : !((v - L) & 1); } };
#include "../../notes/proofs/check_sameside/search.h"
int main(int c, char** a) { int N = atoi(a[1]); long LIM = atol(a[2]); int Q0 = atoi(a[3]), K = c > 4 ? atoi(a[4]) : 0; vector<string> ws; function<void(string&, int)> g = [&](string& s, int l) { if (!l) { ws.push_back(s); return; } int k = s.size(); if (!(k > 1 && s[k - 1] == '0' && s[k - 2] == '0')) { s += '0'; g(s, l - 1); s.pop_back(); } if (l > 1) { s += '1'; g(s, l - 2); s.pop_back(); } }; string s; g(s, N); size_t all = ws.size(); if (K && K < (int)all) { mt19937 r(7); shuffle(ws.begin(), ws.end(), r); ws.resize(K); }
  long met = 0, ex = 0, imp = 0, open = 0;
#pragma omp parallel for schedule(dynamic, 8) reduction(+ : met, ex, imp, open)
  for (size_t h = 0; h < ws.size(); h++) { const string& t = ws[h]; W w; w.L = t.size(); w.n = N; w.s[0] = w.s[1] = 0; for (int i = 0; i < w.L; i++) w.o[i] = t[i] == '1'; for (int v = 0; v < 2 * w.L; v++) if (w.isnode(v)) w.s[w.side(v)]++; Mrv S; S.init(w); S.rng.seed(h + 1); int G = w.s[(w.L - 1) & 1]; bool same = w.L & 1; int z = 0; for (int i = 1; i + 1 < w.L; i++) z += t[i] == '0'; int out[128];
    for (int p = 0; p < 2; p++) for (int q = Q0; q < G; q++) { if (same && p == q) continue; bool f = false, full = false; for (long lim = 200; !f && !full && lim <= LIM; lim *= 4) for (int y = 0; y < 4 && !f; y++) { f = S.run(0, -1, 1ull << p, 1ull << q, lim, out); if (!f && S.nodes <= lim) { full = true; break; } } if (f) { met++; continue; }
      int D = (w.s[0] - 1) * (w.s[1] - 1) + (t[0] == '1') * p + (t.back() == '1') * q; bool e = !z && (D & 1); if (z == 1 && t.substr(0, 2) == "00" && p == 0 && ((D) & 1)) e = true; if (z == 1 && t[w.L - 1] == '0' && t[w.L - 2] == '0' && q == G - 1 && ((D + w.s[w.L & 1] - 1) & 1)) e = true;
      if (e) { ex++; continue; } full ? imp++ : open++;
#pragma omp critical
      printf("  %s p=%d q=%d of %d %s\n", t.c_str(), p, q, G, full ? "impossible" : "open"); } }
  printf("n=%d: %zu of %zu words, q >= %d: met %ld, excluded mod 2 %ld, impossible %ld, open %ld\n", N, ws.size(), all, Q0, met, ex, imp, open); }
