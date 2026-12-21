// mine.cpp: exact live / dead of every reachable line, tallied by (r, e, i): r missing dots, e = larger end demand, i = largest interior demand
// usage: ./mine CLASS < trees
#include <bits/stdc++.h>
#include "rules2.h"
#define main eg_main
#include "../endgame/eg.cpp"
#undef main
static map<array<int,3>, array<long,2>> TAB; static unordered_map<u64, char> LV;
static bool live(const VI& at) { int m = at.size(); if (m == n) return true; u64 h = lineHash(at, 0); auto it = LV.find(h); if (it != LV.end()) return it->second;
  vector<Mv> mv; genForward(at, 0, mv); bool l = false; for (auto& x : mv) l |= live(applyIns(at, x)); LV[h] = l;
  VI pos; posOf(at, pos); RuleCtx C{n, &A, &DIST}; LineInfo I; lineInfo(C, pos, m, I, false); int e = max(I.dem[0], I.dem[m - 1]), in = 0; for (int s = 1; s < m - 1; s++) in = max(in, I.dem[s]);
  TAB[{n - m, min(e, 6), min(in, 6)}][l]++; return l; }
int main(int argc, char** argv) { string c = argv[1]; CLS = c == "T" ? 0 : c == "N" ? 1 : c == "B" ? 2 : 3; string ln;
  while (getline(cin, ln)) { stringstream ss(ln); string tok; TE.clear(); n = 0; while (ss >> tok) { size_t p = tok.find('-'); int a = stoi(tok.substr(0, p)), b = stoi(tok.substr(p + 1)); TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
    A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear(); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng();
    RuleCtx C{n, &A, &DIST}; RULE = makeRule("", C); buildSub(C); LV.clear(); for (auto& e : startEdges()) live({e.first, e.second}); }
  for (auto& t : TAB) printf("%d %d %d %ld %ld\n", t.first[0], t.first[1], t.first[2], t.second[1], t.second[0]); }
