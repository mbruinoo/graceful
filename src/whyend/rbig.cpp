// rbig.cpp: rooted chain search on one big tree. The root v sits on slot 0 for the whole chain (no loss: fixed-end lemma).
// usage: ./rbig CLASS CAPSEC [RULE] [--exhaust] < file, each line "v y a-b a-b ..." ; y = -1: any chain, else y must be added by the last move; v = -1: no root,
// any start edge allowed by the rule.
// output: FOUND (chain re-checked) / NONE (exhausted) / UNDECIDED
#include <bits/stdc++.h>
#include "rules2.h"
#define main eg_main
#include "../endgame/eg.cpp"
#undef main
int main(int argc, char** argv) { string c = argv[1]; CLS = c == "T" ? 0 : c == "N" ? 1 : c == "B" ? 2 : 3; double cap = atof(argv[2]); string base; bool EX = false;
  for (int i = 3; i < argc; i++) if (string(argv[i]) == "--exhaust") EX = true; else base = argv[i];
  string ln; int idx = 0; while (getline(cin, ln)) { string o = ln; for (char& ch : ln) if (ch == '-' ) ch = ' '; 
    stringstream ss(o); int v, y; ss >> v >> y; string tok; TE.clear(); n = 0; while (ss >> tok) { size_t p = tok.find('-'); int a = stoi(tok.substr(0, p)), b = stoi(tok.substr(p + 1)); TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
    A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear();
    if (y >= 0) RHm[{y, A[y][0]}] = 0xdeadbeef12345ULL;   // y is distinguishable from its siblings, at every depth
    DIST.assign(n, vector<short>(n, -1)); for (int s = 0; s < n; s++) { VI q = {s}; DIST[s][s] = 0; for (size_t i = 0; i < q.size(); i++) for (int z : A[q[i]]) if (DIST[s][z] < 0) { DIST[s][z] = DIST[s][q[i]] + 1; q.push_back(z); } }
    rng.seed(1000003ULL + idx); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng(); HUBLEAF.assign(n, 0);
    RuleCtx C{n, &A, &DIST}; string spec = base; if (y >= 0) spec += (spec.empty() ? "" : ",") + string("lastleaf=") + to_string(y); RULE = makeRule(spec, C);
    auto t0 = Clock::now(); DEADLINE = t0 + chrono::milliseconds((long)(cap * 1000)); NODES = 0; DEAD.clear(); FMAX = 0; bool found = false, done = false;
    vector<pair<int,int>> SE; set<u64> seen; if (v < 0) SE = startEdges(); else for (int z : A[v]) if (RULE.startOk(v, z) && seen.insert(rh(z, v)).second) SE.push_back({v, z});
    if (EX) { done = true; for (auto& e : SE) { PINV = v; VI at = {e.first, e.second}; PATH = {at}; DFSCAP = LONG_MAX; DFSCAPPED = false; if (dfs(at, 0)) { found = true; break; } if (DFSCAPPED) { done = false; break; } } }
    else for (int r = 0; !timeUp() && !SE.empty(); r++) { PINV = v; auto e = SE[rng() % SE.size()]; VI at = {e.first, e.second}; PATH = {at}; DFSCAP = NODES + 1000 * luby(r); DFSCAPPED = false; if (dfs(at, 0)) { found = true; break; } if (!DFSCAPPED && SE.size() == 1) { done = true; break; } }
    string res = found ? "FOUND" : done || SE.empty() ? "NONE" : "UNDECIDED"; if (found) { if (!checkChain(PATH)) res = "BADCHAIN"; if (v >= 0) for (auto& L : PATH) if (L[0] != v) res = "BADROOT"; }
    int two = 0; if (found) two = countTwo(PATH); printf("%d n %d v %d y %d %s time %.1f nodes %ld two %d maxdots %d\n", idx++, n, v, y, res.c_str(), chrono::duration<double>(Clock::now() - t0).count(), NODES, two, found ? n : FMAX); fflush(stdout); }
}
