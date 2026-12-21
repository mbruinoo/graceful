// restrict.cpp: take a whole PIECE out of a universal line, close up, and ask whether what is left is again a universal line.
// Per (T, v) with two spares and per piece (up to symmetry): the best that some universal line of T does.  0 nothing, 1 rest graceful, 2 rest buildable, 3 rest universal.
// Pieces, never touching v or a spare:  a = all leaves on one dot; b = the whole branch below and with a dot; c = one leaf from every leaf-bearing dot; d = all leaves; e = one leaf.
// usage: ./restrict MAXN OUTFILE      one output line per piece: n tree type size best (number of universal lines of T) (of them good) | one universal line of T | its restriction
// b = proper branches; z = the branch is all of T but the spares (always universal, no information)
#include "bl.h"
struct R { string t; char c; int k; int best = 0; long nU = 0, ok = 0; string ex; };
int main(int, char** a) { int N = atoi(a[1]); FILE* F = fopen(a[2], "w"); vector<SSet> S(N + 1); seed(S);
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { Tr T; vector<int> lf; vector<Pred> P; vector<u8> fl; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); T.dfsh(0, -1); leaves(T.AD, m, lf); preds(x, m, lf, S, P, fl); bool U = isU(T, lf, P); it.second = 8 | U; int j = 0; for (int y : lf) j += T.AD[y][0] == 0; if (j < 2 || !U) continue;
        map<u64, pair<int, bool>> seen; auto put = [&](char c, int mask, const vector<int>& mk) { u8 lab[MX] = {0}; for (int q : mk) lab[q] = 1; u64 key = mix(lhash(T.AD, 0, -1, lab) + c); int k = __builtin_popcount(mask), b = 0; L z; if (cut(x, m, mask, k, z)) { b = 1; if (auto p = S[m - k].find(z)) b = (*p & 1) ? 3 : 2; }
          auto& r = Q[th][key]; if (r.t.empty()) { r.t = lstr(T.AD, 0, -1, lab); r.c = c; r.k = k; } if (b > r.best || r.ex.empty()) { r.best = max(r.best, b); r.ex = show(x, m) + " | " + (b ? show(z, m - k) : "-"); } auto& e = seen[key]; e.first = 1; e.second |= b == 3; };
        vector<vector<int>> G(m); for (int y : lf) if (T.AD[y][0]) G[T.AD[y][0]].push_back(y); int all = 0; for (int y : lf) if (T.AD[y][0]) all |= 1 << y;
        for (int y : lf) if (T.AD[y][0]) put('e', 1 << y, {y});
        for (int w = 1; w < m; w++) if (!G[w].empty()) { int mk = 0; for (int y : G[w]) mk |= 1 << y; put('a', mk, {w}); }
        vector<int> br(m, 0); function<void(int)> f = [&](int c) { br[c] = 1 << c; for (int y : T.AD[c]) if (y != T.PAR[c]) { f(y); br[c] |= br[y]; } }; f(0); for (int w = 1; w < m; w++) if (T.AD[w].size() > 1) put(__builtin_popcount(br[w]) == m - 1 - j ? 'z' : 'b', br[w], {w});
        if (all) { put('d', all, {}); vector<int> ws; for (int w = 1; w < m; w++) if (!G[w].empty()) ws.push_back(w); function<void(size_t, int)> g = [&](size_t i, int mk) { if (i == ws.size()) { put('c', mk, {}); return; } for (int y : G[ws[i]]) g(i + 1, mk | 1 << y); }; g(0, 0); }
        for (auto& e : seen) { auto& r = Q[th][e.first]; r.nU++; r.ok += e.second.second; } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { auto& r = it->second; if (q.second.best > r.best) r.best = q.second.best, r.ex = q.second.ex; r.nU += q.second.nU; r.ok += q.second.ok; } }
    for (auto& q : Q[0]) { auto& r = q.second; fprintf(F, "%d %s %c %d %d %ld %ld | %s\n", m, r.t.c_str(), r.c, r.k, r.best, r.nU, r.ok, r.ex.c_str()); } fflush(F);
    map<char, array<long, 4>> h; for (auto& q : Q[0]) h[q.second.c][q.second.best]++; printf("m=%d lines %zu", m, S[m].size()); for (auto& x : h) printf(" | %c: none %ld graceful %ld buildable %ld universal %ld", x.first, x.second[0], x.second[1], x.second[2], x.second[3]); puts(""); fflush(stdout);
    if (m < N) grow(S, m, N); } }
