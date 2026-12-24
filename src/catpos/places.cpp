// places LO HI [CERT] : class of WIDE.md (U(1), no 000), every node v and place t (up to turning inside out), no wishes: labelling found / impossible (search complete) / open.  Places excluded by parity (v the only node with two neighbours) are counted apart.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; namespace rb { typedef unsigned long long U; struct W { int L; U b; int n; int s[2]; bool one(int i) const { return b >> i & 1; } void init() { n = 0; s[0] = s[1] = 0; for (int i = 0; i < L; i++) { s[i & 1]++; n++; if (one(i)) { s[1 - (i & 1)]++; n++; } } } bool isnode(int v) const { return v < L || (v < 2 * L && one(v - L)); } int side(int v) const { return v < L ? (v & 1) : 1 - ((v - L) & 1); } };
#include "../../notes/proofs/check_sameside/search.h"
}
static bool good(const string& s) { if (s.find("000") != string::npos) return false; int L = s.size(); int d[2] = {0, 0}; bool ok[2] = {true, true}; for (int i = 1; i + 1 < L; i++) if (s[i] == '0') for (int e = 0; e < 2; e++) { d[e] = max(0, d[e] + ((i & 1) != e ? 1 : -1)); if (d[e] > 1) ok[e] = false; } return ok[0] || ok[1]; }
int main(int c, char** a) { FILE* cert = c > 3 ? fopen(a[3], "w") : 0; for (int n = atoi(a[1]); n <= atoi(a[2]); n++) { vector<string> wd; function<void(string&, int)> go = [&](string& s, int m) { if (m == n) { string r(s.rbegin(), s.rend()); if (good(s) && s <= r && s.size() > 2) wd.push_back(s); return; } if (s.size() > 1 && !good(s + "1")) return; s += '0'; go(s, m + 1); s.back() = '1'; if (m + 2 <= n) go(s, m + 2); s.pop_back(); }; string s; go(s, 0); long lab = 0, par = 0, none = 0, open = 0, wbad = 0;
#pragma omp parallel for schedule(dynamic, 8) reduction(+ : lab, par, none, open, wbad)
    for (size_t k = 0; k < wd.size(); k++) { const string& w = wd[k]; rb::W q; q.L = w.size(); q.b = 0; for (int i = 0; i < q.L; i++) if (w[i] == '1') q.b |= 1ull << i; q.init(); rb::Mrv S; S.init(q); S.rng.seed(k); int L = q.L, A = q.s[0], B = q.s[1], need = ((n - 1) * (n - 2) / 2 - A * (A - 1) / 2 - B * (B - 1) / 2) & 1; vector<int> two; for (int i = 0; i < L; i++) if ((i > 0) + (i < L - 1) + (w[i] == '1') == 2) two.push_back(i); vector<vector<char>> got(2 * L, vector<char>(64, 0)); bool bad = false; string ce;
      for (int v = 0; v < 2 * L; v++) if (q.isnode(v)) { int f = q.s[q.side(v)]; for (int t = 0; 2 * t < f; t++) if (!got[v][t]) { if (two.size() == 1 && two[0] == v && (t & 1) != need) { par++; continue; } int o[128]; bool g = false, comp = false; for (long lim = 300; !g && !comp && lim <= 20000000; lim *= 4) for (int z = 0; z < 4 && !g && !comp; z++) { g = S.run(v, t, ~0ull, ~0ull, lim, o); if (!g && S.nodes <= lim) comp = true; }
          if (!g) { (comp ? none : open)++; bad = true;
#pragma omp critical
            printf("  %s: %s of step %d not on place %d of %d (%s)\n", w.c_str(), v < L ? "spine node" : "leaf", v % L + 1, t, f, comp ? "impossible" : "open"); continue; }
          lab++; set<int> sums; for (int i = 0; i < L; i++) { if (i + 1 < L) sums.insert(o[i] + o[i + 1]); if (q.one(i)) sums.insert(o[i] + o[L + i]); } if ((int)sums.size() != n - 1 || *sums.rbegin() != n - 2) { puts("WRONG"); exit(1); } if (cert) { ce += w + " :"; for (int u = 0; u < 2 * L; u++) if (q.isnode(u)) ce += " " + to_string(o[u]); ce += "\n"; } for (int u = 0; u < 2 * L; u++) if (q.isnode(u)) { int fu = q.s[q.side(u)]; got[u][o[u]] = got[u][fu - 1 - o[u]] = 1; } } } wbad += bad;
      if (cert)
#pragma omp critical
        fputs(ce.c_str(), cert); }
    printf("n=%d words %zu: labellings %ld, parity exceptions %ld, impossible %ld, open %ld, words with a missing place %ld\n", n, wd.size(), lab, par, none, open, wbad); fflush(stdout); } }
