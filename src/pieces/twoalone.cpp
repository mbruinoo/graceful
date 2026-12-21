// twoalone.cpp: in all class-A lines with v on slot 0 (any tree, any number of spares): pairs of leaves y1, y2 on different dots w1, w2 (not v) that both peel alone, by depth of w1, depth of w2, depth of their last common ancestor.
// Printed: number of (line, pair) with both alone / number of (line, pair) at all.    usage: ./twoalone N [H: only trees of height at most H below v]
#include "bl.h"
int main(int argc, char** a) { int N = atoi(a[1]); int HM = argc > 2 ? atoi(a[2]) : 99; vector<SSet> S(N + 1); seed(S); for (int m = 2; m <= N; m++) { vector<map<array<int, 3>, array<long, 2>>> Q(NT);
    if (m >= N - 1) par([&](int s, int th) { VV A; vector<int> lf; L z; Tr T; for (auto& it : S[m].h[s]) { adj(it.first, m, T.AD); T.dfsh(0, -1); leaves(T.AD, m, lf); int dep[MX]; auto D = [&](int x) { int c = 0; while (T.PAR[x] >= 0) x = T.PAR[x], c++; return c; }; for (int x = 0; x < m; x++) dep[x] = D(x);
        for (size_t i = 0; i < lf.size(); i++) for (size_t k = i + 1; k < lf.size(); k++) { int y = lf[i], q = lf[k], w = T.AD[y][0], u = T.AD[q][0]; if (!w || !u || w == u || *max_element(dep, dep + m) > HM) continue; int c = w, d = u; while (c != d) { if (dep[c] >= dep[d]) c = T.PAR[c]; else d = T.PAR[d]; }
          auto& r = Q[th][{min(dep[w], dep[u]), max(dep[w], dep[u]), dep[c]}]; bool bo = cut(it.first, m, 1 << y, 1, z) && cut(it.first, m, 1 << q, 1, z); r[1]++; r[0] += bo; if (bo && HM == 2 && m <= 11) printf("  both alone: %s  line %s, leaves on %d and %d\n", T.mstr(0, -1, -1).c_str(), show(it.first, m).c_str(), y, q); } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { Q[0][q.first][0] += q.second[0]; Q[0][q.first][1] += q.second[1]; }
    if (m >= N - 1) { printf("m=%d\n", m); for (auto& q : Q[0]) printf("  depths %d %d meet %d: %ld / %ld\n", q.first[0], q.first[1], q.first[2], q.second[0], q.second[1]); }
    if (m < N) grow(S, m, N); if (m >= 3) S[m - 2].clear(); } }
