// closure.cpp: is there a family P+ of universal lines closed under the step "add the rule's leaf y"?  Greatest such family, computed backwards from horizon N.
// Rule: from v walk down to the child with the largest (heavy), smallest (light) size or largest height (tall); spares skipped at v; ties by a fixed hash.  The leaf reached is y.
// usage: ./closure MAXN heavy|light|tall [free]     free: y may go in together with one new spare
#include "bl.h"
static string RU; static u64 pick(Tr& T, int m) { vector<int> sz(m, 1), ht(m, 0); function<void(int)> f = [&](int c) { for (int y : T.AD[c]) if (y != T.PAR[c]) { f(y); sz[c] += sz[y]; ht[c] = max(ht[c], ht[y] + 1); } }; f(0); int c = 0;
  while (true) { int b = -1; pair<int, u64> kb; for (int y : T.AD[c]) if (y != T.PAR[c]) { if (c == 0 && T.AD[y].size() == 1) continue; pair<int, u64> k = {RU == "heavy" ? sz[y] : RU == "light" ? -sz[y] : ht[y], T.HV[y]}; if (b < 0 || k > kb) { b = y; kb = k; } } if (b < 0) return c ? T.marked(c) : 0; c = b; } }
int main(int argc, char** argv) { int N = atoi(argv[1]); RU = argv[2]; bool FREE = argc > 3; vector<SSet> S(N + 1); seed(S);
  for (int m = 2; m <= N; m++) { if (m > 2) par([&](int s, int) { Tr T; vector<int> lf; vector<Pred> P; vector<u8> fl; for (auto& it : S[m].h[s]) { adj(it.first, m, T.AD); T.dfsh(0, -1); leaves(T.AD, m, lf); preds(it.first, m, lf, S, P, fl); it.second = 8 | isU(T, lf, P); } }); if (m < N) grow(S, m, N); }
  // bit 1: in P+ (horizon N).  Backwards; print for each size the share of (T, v), j >= 2, with a P+ line
  for (int m = N; m >= 4; m--) { struct R { string t; int nU = 0, nP = 0; }; vector<unordered_map<u64, R>> Q(NT); int look = m + (FREE ? 2 : 1);
    par([&](int s, int th) { Tr T, T2; for (auto& it : S[m].h[s]) { if (!(it.second & 1)) continue; const L& z = it.first; adj(z, m, T.AD); u64 tv = T.dfsh(0, -1); int j = 0; for (int y : T.AD[0]) j += T.AD[y].size() == 1; if (j < 2) continue; bool good = true;
        if (look <= N) { bool need[MX] = {0}, got[MX] = {0}; for (int w = 1; w < m; w++) { T2.AD = T.AD; T2.AD.push_back({w}); T2.AD[w].push_back(m); T2.dfsh(0, -1); if (j - (T.AD[w].size() == 1 && T.AD[w][0] == 0) < 2) continue; need[w] = pick(T2, m + 1) == T2.marked(m); }
          u64 mk[MX]; T.dfsh(0, -1); for (int w = 0; w < m; w++) mk[w] = T.marked(w);
          moves(z, m, [&](const L& y, int, int sz, int s0, int s1) { if (s0 == 0 || (sz == 2 && !FREE)) return; auto pf = S[m + sz].find(y); if (!pf || !(*pf & 2)) return; auto pa = [&](int q) { for (int d = 1; d < m + sz; d++) { if (y.a[d] == q) return y.a[d] + d; if (y.a[d] + d == q) return int(y.a[d]); } return -1; }; auto un = [&](int q) { return q - (q > s0) - (sz == 2 && q > s1); };
            if (sz == 1) got[un(pa(s0))] = true; else { int p = pa(s0), q = pa(s1); if (p == 0) got[un(q)] = true; if (q == 0) got[un(p)] = true; } });
          for (int w = 1; w < m; w++) if (need[w]) { bool g = false; for (int q = 1; q < m; q++) g |= got[q] && mk[q] == mk[w]; good &= g; } }
        if (good) it.second |= 2; auto& r = Q[th][tv]; if (r.t.empty()) r.t = T.mstr(0, -1, -1); r.nU++; r.nP += good; } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { it->second.nU += q.second.nU; it->second.nP += q.second.nP; } }
    long t = 0, p = 0; string e; for (auto& q : Q[0]) { t++; if (q.second.nP) p++; else if (e.empty() || q.second.t < e) e = q.second.t; } printf("%s%s horizon %d: m=%d (%d steps before) rooted trees %ld with a P+ line %ld  %s\n", RU.c_str(), FREE ? " free" : "", N, m, max(0, N - m - FREE + 0), t, p, e.c_str()); fflush(stdout); } }
