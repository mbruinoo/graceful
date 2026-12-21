// order.cpp: is a FIXED placing order buildable? A move adds the next dot, or the next two, of the order. Exhaustive.
// usage: ./order CLASS R COUNT SEED MODE   (random trees on R dots, a random root v; for j = 0..6: j extra leaves on v placed first)
// MODE rand: the other dots in random growing order;  dfs: branch by branch (depth first);  bfs: level by level
#include <bits/stdc++.h>
#include "rules2.h"
#define main eg_main
#include "../endgame/eg.cpp"
#undef main
int main(int argc, char** argv) { string c = argv[1]; CLS = c == "T" ? 0 : c == "N" ? 1 : c == "B" ? 2 : 3; int R = atoi(argv[2]), K = atoi(argv[3]); mt19937_64 g(atoi(argv[4])); string mode = argv[5];
  for (int j : {0, 1, 2, 3, 4, 6, 8}) { int ok = 0, und = 0; mt19937_64 q(atoi(argv[4])); for (int t = 0; t < K; t++) {
    vector<int> par(R, -1); { vector<int> seq(R - 2), deg(R, 1); for (int& x : seq) { x = q() % R; deg[x]++; } TE.clear(); for (int x : seq) { int l = 0; while (deg[l] != 1) l++; TE.push_back({l, x}); deg[l]--; deg[x]--; } int u = -1; for (int i = 0; i < R; i++) if (deg[i] == 1) { if (u < 0) u = i; else TE.push_back({u, i}); } }
    int v = q() % R; n = R + j; for (int i = 0; i < j; i++) TE.push_back({v, R + i}); A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); }
    VI ord = {v}; for (int i = 0; i < j; i++) ord.push_back(R + i); vector<char> in(n, 0); for (int x : ord) in[x] = 1; vector<int> fr; for (int y : A[v]) if (!in[y]) fr.push_back(y);
    while (!fr.empty()) { size_t i = mode == "rand" ? q() % fr.size() : mode == "dfs" ? fr.size() - 1 : 0; int x = fr[i]; fr.erase(fr.begin() + i); ord.push_back(x); in[x] = 1; for (int y : A[x]) if (!in[y]) fr.push_back(y); }
    VI rk(n); for (int i = 0; i < n; i++) rk[ord[i]] = i; RHm.clear(); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = g(); DIST.assign(n, vector<short>(n, 0)); HUBLEAF.assign(n, 0);
    RULE = Rule(); RULE.preds.push_back([&](const MoveInfo& m) { return rk[m.v[0]] < m.mAfter && (m.nv == 1 || rk[m.v[1]] < m.mAfter); }); NOAUT = true;
    DEAD.clear(); PINV = -1; NODES = 0; DEADLINE = Clock::now() + chrono::seconds(5); DFSCAP = LONG_MAX; DFSCAPPED = false; VI at = {ord[0], ord[1]}; PATH = {at}; if (dfs(at, 0)) ok++; else if (DFSCAPPED) und++; }
    printf("%s %s R=%d j=%d: buildable %d of %d, undecided %d\n", c.c_str(), mode.c_str(), R, j, ok, K, und); fflush(stdout); } }
