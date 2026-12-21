// staterules.h: the predicates on one line (never applied to the full line). I.dem, I.port are by slot.
#pragma once
static bool stateRule(const string& q, int val, const LineInfo& I) {
  int m = I.m, mx = I.mx; int e0 = I.dem[0], e1 = I.dem[m - 1];
  if (q == "M") return e0 == mx || e1 == mx;
  if (q == "P1") { for (int s = 0; s < m; s++) if (I.dem[s] == mx && I.port[s]) return true; return false; }
  if (q == "Pall") { for (int s = 0; s < m; s++) if (I.dem[s] == mx && !I.port[s]) return false; return true; }
  if (q == "Pge") { for (int s = 0; s < m; s++) if (I.dem[s] >= val && !I.port[s]) return false; return true; }
  if (q == "Pfrac") { for (int s = 0; s < m; s++) if (I.dem[s] > 0 && 100 * I.dem[s] >= val * mx && !I.port[s]) return false; return true; }
  if (q == "any") { for (int s = 0; s < m; s++) if (I.dem[s] > 0 && I.port[s]) return true; return false; }
  if (q == "W") { int c = 0; for (int s = 1; s < m - 1; s++) c += I.dem[s] > 0; return c <= val; }   // at most val interior dots are waiting
  if (q == "E") return max(e0, e1) >= min(val, mx);   // an end demand of at least min(val, largest demand)
  if (q == "BIG" || q == "BIGM") {   // rooted at a centroid: every placed dot's branch is at least as large as every missing dot's (val = slack allowed)
    const RuleCtx& C = *I.C; static vector<vector<int>> key; static vector<int> SZ; static int root;
    if (key != *C.A) { key = *C.A; SZ.assign(C.n, 0); for (int x = 0; x < C.n; x++) { int b = 0; for (int s : SUBSZ[x]) b = max(b, s); if (2 * b <= C.n) root = x; }
      function<int(int,int)> f = [&](int c, int p) { int s = 1; for (int y : key[c]) if (y != p) s += f(y, c); return SZ[c] = s; }; f(root, -1); }
    vector<char> in(C.n, 0); int mn = 1 << 20, mxu = 0; for (int v : I.at) { in[v] = 1; mn = min(mn, SZ[v]); } if (!in[root]) return false;
    for (int v = 0; v < C.n; v++) if (!in[v]) mxu = max(mxu, SZ[v]);
    return mxu <= mn + val; }
  fprintf(stderr, "unknown state rule %s\n", q.c_str()); exit(2); }
