// inherit.cpp: ./inherit CLASS < trees : over every reachable line of every tree and every move of the class, check
//  (a) an old dot that is special after the move was special before it; (b) a new dot that is special hangs on a dot special before the move;
//  (c) a common gap after the move means a common gap before it. Counts moves, special new dots, violations.
#define main op_main
#include "../opening/op.cpp"
#undef main
static bool spec(const VI& at, VI& s) { int m = at.size(); VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B); int lo = 0, hi = m, a = 0, b = 0; for (auto& x : B) { lo = max(lo, x.first + 1); hi = min(hi, x.second); if (x.second - x.first == 1) a = x.first, b = x.second; } s.assign(n, 0); s[at[0]] = s[at[m - 1]] = 1; if (lo <= hi) s[at[a]] = s[at[b]] = 1; return lo <= hi; }
static long MV, NSP, V1, V2, V3, LNS; static unordered_set<u64> SEEN;
static void walk(const VI& at) { if ((int)at.size() == n || !SEEN.insert(lineHash(at, 0)).second) return; LNS++; VI s, t; bool c = spec(at, s); vector<Mv> mv; genForward(at, 0, mv); VI pos; posOf(at, pos);
  for (auto& x : mv) { VI b = applyIns(at, x); bool c2 = spec(b, t); MV++; V3 += c2 && !c; for (int v : at) V1 += t[v] && !s[v]; for (int i = 0; i < x.nv; i++) if (t[x.v[i]]) { NSP++; int p = -1; for (int y : A[x.v[i]]) if (pos[y] >= 0) p = y; V2 += !s[p]; } walk(b); } }
int main(int c, char** v) { CLS = string("TNBA").find(v[1]); string line; while (getline(cin, line)) { string s = line; for (char& ch : s) if (ch == '-') ch = ' '; stringstream q(s); int a, b; TE.clear(); n = 0; while (q >> a >> b) { TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
    A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear(); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng(); SEEN.clear(); for (auto& e : startEdges()) walk({e.first, e.second}); }
  printf("class %s n %d: lines %ld moves %ld special new dots %ld | violations: old dot freed %ld, new special dot on buried parent %ld, common gap created %ld\n", v[1], n, LNS, MV, NSP, V1, V2, V3); }
