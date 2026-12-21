// width.cpp: along ONE fixed placing order, how many distinct lines (up to mirror) are reachable at each size m
// usage: ./width CLASS R COUNT SEED MODE [MAXLINES]    order modes: rand, dfs, bfs, asc (depth first, smallest branch first, from a centroid),
//        walk2 (as walk, largest branch first), walkr (walk from a random dot), big (next dot = the one with the largest branch),
//        walk (from a centroid: always hang the next dot on the placed dot of largest demand), flat (never on it unless forced: smallest demand first)
#include <bits/stdc++.h>
#include "rules2.h"
#define main eg_main
#include "../endgame/eg.cpp"
#undef main
int main(int argc, char** argv) { string c = argv[1]; CLS = c == "T" ? 0 : c == "N" ? 1 : c == "B" ? 2 : 3; int R = atoi(argv[2]), K = atoi(argv[3]); mt19937_64 g(atoi(argv[4])); string mode = argv[5];
  size_t CAPL = argc > 6 ? atoi(argv[6]) : 3000; vector<vector<double>> W(R + 1); int j = 0; { int ok = 0, und = 0; mt19937_64 q(atoi(argv[4])); for (int t = 0; t < K; t++) {
    vector<int> par(R, -1); { vector<int> seq(R - 2), deg(R, 1); for (int& x : seq) { x = q() % R; deg[x]++; } TE.clear(); for (int x : seq) { int l = 0; while (deg[l] != 1) l++; TE.push_back({l, x}); deg[l]--; deg[x]--; } int u = -1; for (int i = 0; i < R; i++) if (deg[i] == 1) { if (u < 0) u = i; else TE.push_back({u, i}); } }
    int v = q() % R; n = R + j;  for (int i = 0; i < j; i++) TE.push_back({v, R + i}); A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); }
    RuleCtx CC{n, &A, &DIST}; buildSub(CC); if (mode == "asc" || mode == "walk" || mode == "flat" || mode == "walk2" || mode == "big") { for (int x = 0; x < n; x++) { int mx = 0; for (int z : SUBSZ[x]) mx = max(mx, z); if (2 * mx <= n) v = x; } }
    auto br = [&](int x) { int p = -1; (void)p; return x; }; (void)br; VI ord = {v}; for (int i = 0; i < j; i++) ord.push_back(R + i); vector<char> in(n, 0); for (int x : ord) in[x] = 1; vector<int> fr; for (int y : A[v]) if (!in[y]) fr.push_back(y);
    while (!fr.empty()) { size_t i = mode == "rand" ? q() % fr.size() : mode == "dfs" ? fr.size() - 1 : 0;
      auto dem = [&](int p) { int d = 0; for (size_t z = 0; z < A[p].size(); z++) if (!in[A[p][z]]) d += SUBSZ[p][z]; return d; }; auto parOf = [&](int x) { for (int y : A[x]) if (in[y]) return y; return -1; };
      auto size = [&](int x) { int p = parOf(x); for (size_t z = 0; z < A[p].size(); z++) if (A[p][z] == x) return SUBSZ[p][z]; return 0; };
      if (mode == "asc") { int lastp = -1; for (int k = (int)ord.size() - 1; k >= 0 && lastp < 0; k--) if (dem(ord[k])) lastp = ord[k]; int best = 1 << 20; for (size_t z = 0; z < fr.size(); z++) if (parOf(fr[z]) == lastp && size(fr[z]) < best) { best = size(fr[z]); i = z; } }
      if (mode == "big") { int best = 0; for (size_t z = 0; z < fr.size(); z++) if (size(fr[z]) > best) { best = size(fr[z]); i = z; } }
      if (mode == "walk" || mode == "flat" || mode == "walk2" || mode == "walkr") { int sg = mode == "flat" ? -1 : 1, sb = mode == "walk2" ? -1 : 1; long best = LONG_MIN; for (size_t z = 0; z < fr.size(); z++) { long key = sg * 1000L * dem(parOf(fr[z])) - sb * size(fr[z]); if (key > best) { best = key; i = z; } } } int x = fr[i]; fr.erase(fr.begin() + i); ord.push_back(x); in[x] = 1; for (int y : A[x]) if (!in[y]) fr.push_back(y); }
    VI rk(n); for (int i = 0; i < n; i++) rk[ord[i]] = i; RHm.clear(); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = g(); DIST.assign(n, vector<short>(n, 0)); HUBLEAF.assign(n, 0);
    RULE = Rule(); RULE.preds.push_back([&](const MoveInfo& m) { return rk[m.v[0]] < m.mAfter && (m.nv == 1 || rk[m.v[1]] < m.mAfter); }); NOAUT = true; PINV = -1;
    vector<unordered_map<u64, VI>> S(n + 1); VI at = {ord[0], ord[1]}; S[2][lineHash(at, 0)] = at; vector<Mv> mv;
    for (int m = 2; m < n; m++) { size_t cnt = 0; for (auto& it : S[m]) { if (++cnt > CAPL) break; genForward(it.second, 0, mv); for (auto& x : mv) { VI b = applyIns(it.second, x); S[b.size()][lineHash(b, 0)] = b; } } }
    for (int m = 2; m <= n; m++) W[m].push_back(S[m].size()); if (S[n].size()) ok++; }
  printf("%s %s R=%d: %d of %d orders buildable; lines kept, 10/50/90 percentile, and orders with none, at m =", c.c_str(), mode.c_str(), R, ok, K); for (int m = 4; m <= R; m += 2) { auto w = W[m]; sort(w.begin(), w.end()); int z = count(w.begin(), w.end(), 0.0); printf(" %d:%g/%g/%g(%d)", m, w[K / 10], w[K / 2], w[K * 9 / 10], z); } printf("\n"); } }
