// clone.cpp N K: every graceful line with dot 0 on slot 0, every tree on 3..N dots; every clean set D of at most K leaves (parents need not be distinct; the dot on slot 0 is never in D).
// Checks (1) L - D is graceful; (2) D cloned (a copy beside each dot of D, on the side away from its parent) is graceful; (3) every clean set of L of size <= K is clean in the clone, and so is the set of copies;
// (4) order-keeping removals (L - D graceful and brackets keep their order) are exactly the clean sets.
#include "clean.h"
static long nl = 0, nd = 0, bad1 = 0, bad2 = 0, bad3 = 0, bad4 = 0;
static bool cloneit(const L& x, const vector<Leaf>& D, L& y, vector<int>& up, vector<int>& cp) { int m = x.m, k = D.size(); vector<int> bef(m, 0), aft(m, 0); for (auto& l : D) (l.w < l.s ? aft : bef)[l.s]++; up.assign(m, 0); cp.clear(); int c = 0; for (int s = 0; s < m; s++) { c += bef[s]; up[s] = c++; c += aft[s]; }
  y = L(); y.m = m + k; u64 us = 0; bool ok = true; auto put = [&](int a, int b) { int d = abs(a - b); if (d < 1 || d >= m + k || (us >> d & 1)) { ok = false; return; } us |= 1ULL << d; y.a[d] = min(a, b); };
  for (int d = 1; d < m; d++) put(up[x.a[d]], up[x.a[d] + d]); for (auto& l : D) { int s = up[l.s] + (l.w < l.s ? 1 : -1); cp.push_back(s); put(s, up[l.w]); } return ok; }
int main(int c, char** v) { int N = atoi(v[1]), K = atoi(v[2]);
  for (int n = 3; n <= N; n++) { L x; x.m = n; vector<int> uf(n); function<void(int, vector<int>)> rec = [&](int d, vector<int> comp) { if (d == 0) { nl++; vector<Leaf> lf = lvs(x); int m = lf.size(); vector<vector<int>> C; vector<int> D;
          function<void(int)> go = [&](int s) { if (D.size()) { vector<int> S, Ln; u64 mk = 0; for (int q : D) S.push_back(lf[q].s), Ln.push_back(lf[q].len), mk |= 1ULL << lf[q].s; bool cl = clean(x, S, Ln); L z; bool g = int(D.size()) < n - 1 && cut(x, mk, z);
              bool ord = g; if (g) { int last = 0; for (int e = 1; e < n; e++) { int a = x.a[e], b = a + e; if ((mk >> a & 1) || (mk >> b & 1)) continue; int l = b - a - __builtin_popcountll(mk & ((1ULL << b) - 1) & ~((2ULL << a) - 1)); if (l <= last) ord = false; last = l; } }
              if (cl && !g && int(D.size()) < n - 1) bad1++; if (int(D.size()) < n - 2) { bool own = true; for (size_t i = 0; i < D.size(); i++) { int cc = 0, r = 0; for (size_t j = 0; j < D.size(); j++) { int a = min(lf[D[i]].s, lf[D[i]].w), b = max(lf[D[i]].s, lf[D[i]].w); cc += a < S[j] && S[j] < b; r += Ln[j] < Ln[i]; } own &= cc == r; } if (cl != (ord && own)) bad4++; }
              if (cl) C.push_back(D), nd++; } if (int(D.size()) == K) return; for (int q = s; q < m; q++) { D.push_back(q); go(q + 1); D.pop_back(); } }; go(0);
          for (auto& D0 : C) { vector<Leaf> E; for (int q : D0) E.push_back(lf[q]); L y; vector<int> up, cp; if (!cloneit(x, E, y, up, cp)) { bad2++; continue; } auto tst = [&](const vector<int>& S, const vector<int>& W) { vector<int> Ln; for (size_t i = 0; i < S.size(); i++) Ln.push_back(abs(S[i] - W[i])); return clean(y, S, Ln); };
            { vector<int> W; for (auto& l : E) W.push_back(up[l.w]); if (!tst(cp, W)) bad3++; } for (auto& G : C) { vector<int> S, W; for (int q : G) S.push_back(up[lf[q].s]), W.push_back(up[lf[q].w]); if (!tst(S, W)) bad3++; } }
          return; }
        for (int a = 0; a + d < n; a++) { int p = comp[a], q = comp[a + d]; if (p == q) continue; vector<int> c2 = comp; for (int& z : c2) if (z == q) z = p; x.a[d] = a; rec(d - 1, c2); } };
    iota(uf.begin(), uf.end(), 0); rec(n - 1, uf); printf("n<=%d lines %ld clean sets %ld | not graceful after removal %ld, clone not graceful %ld, clean set lost %ld, characterisation wrong %ld\n", n, nl, nd, bad1, bad2, bad3, bad4); fflush(stdout); } }
