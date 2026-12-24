// basesettle LIMIT [MAXSEC] < lines "LEFT word p q" : search an alpha-labelling of each word with its first spine node on place p and its last on q; every labelling found is tested from the definition of graceful.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t U;
struct W { int L, n; int s[2]; bool o[64]; bool one(int i) const { return o[i]; } bool isnode(int v) const { return v < L || o[v - L]; } int side(int v) const { return v < L ? (v & 1) : !((v - L) & 1); } };
#include "../../notes/proofs/check_sameside/search.h"
int main(int c, char** a) { long LIM = atol(a[1]); double T = c > 2 ? atof(a[2]) : 50, t0 = omp_get_wtime(); struct J { string w; int p, q; }; vector<J> v; string h, w; int p, q; while (cin >> h >> w >> p >> q) v.push_back({w, p, q}); map<int, array<long, 4>> R;
#pragma omp parallel for schedule(dynamic, 8)
  for (size_t i = 0; i < v.size(); i++) { const string& t = v[i].w; W x; x.L = t.size(); x.n = 0; x.s[0] = x.s[1] = 0; for (int k = 0; k < x.L; k++) x.o[k] = t[k] == '1'; for (int k = 0; k < 2 * x.L; k++) if (x.isnode(k)) x.s[x.side(k)]++, x.n++;
    Mrv S; S.init(x); S.rng.seed(i + 1); int out[128]; bool f = false, full = false, late = false; for (long lim = 300; !f && !full && lim <= LIM && !late; lim *= 3) for (int y = 0; y < 6 && !f; y++) { if (omp_get_wtime() - t0 > T) { late = true; break; } f = S.run(0, -1, 1ull << v[i].p, 1ull << v[i].q, lim, out); if (!f && S.nodes <= lim) { full = true; break; } }
    bool good = false; if (f) { int n = x.n; vector<int> lab(2 * x.L, -1); set<int> used, len; for (int k = 0; k < 2 * x.L; k++) if (x.isnode(k)) { lab[k] = x.side(k) ? n - 1 - out[k] : out[k]; used.insert(lab[k]); if (lab[k] < 0 || lab[k] >= n) used.insert(-1); } for (int k = 0; k + 1 < x.L; k++) len.insert(abs(lab[k] - lab[k + 1])); for (int k = 0; k < x.L; k++) if (x.o[k]) len.insert(abs(lab[k] - lab[x.L + k])); good = (int)used.size() == n && *used.begin() == 0 && *used.rbegin() == n - 1 && (int)len.size() == n - 1 && *len.begin() == 1 && out[0] == v[i].p && out[x.L - 1] == v[i].q; }
#pragma omp critical
    { auto& r = R[x.n]; r[f ? (good ? 0 : 1) : full ? 2 : 3]++; if (!(f && good)) printf("%s %s %d %d\n", f ? "WRONG" : full ? "IMPOSSIBLE" : "OPEN", t.c_str(), v[i].p, v[i].q); } }
  for (auto& r : R) printf("n=%d built and tested %ld, wrong %ld, impossible %ld, open %ld\n", r.first, r.second[0], r.second[1], r.second[2], r.second[3]); }
