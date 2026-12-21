// path.cpp: how long a bare path can be hung on each dot of a line, by single sorted-gap inserts (nothing else is missing).
// ./path M [LIM=12] : every graceful line of every tree on M dots (all, not only the buildable ones), every dot v: longest path that goes in
// (LIM = "goes on for ever"), split by place of v: end dot / length-1-bracket dot of a common-gap line / elsewhere.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> VI; typedef vector<pair<int,int>> BR;   // br[L] = (a,b), b-a = L
static int LIM = 12; static map<string, map<int,long>> H; static map<int, string> EX; static long LINES;
// longest path that can be hung on slot v of line with brackets br[1..m-1]
static int longest(const BR& br, int m, int v, int lim) { if (!lim) return 0; int best = 0; int lo = 0, hi = m; VI cov(m + 2, 0); for (int L = 1; L < m; L++) { cov[br[L].first + 1]++; cov[br[L].second + 1]--; } for (int g = 1; g <= m; g++) cov[g] += cov[g - 1];
  for (int k = 0; k < m; k++) { if (k) { lo = max(lo, br[m - k].first + 1); hi = min(hi, br[m - k].second); } if (lo > hi) break; int d = m - k; for (int g : {v + d, v - d + 1}) { if (g < lo || g > hi || g < 0 || g > m || cov[g] != k) continue;
      BR nb(m + 1); for (int L = 1; L < m; L++) { auto b = br[L]; int a = b.first + (b.first >= g), c = b.second + (b.second >= g); nb[c - a] = {a, c}; } int nv = v + (v >= g); nb[d] = {min(nv, g), max(nv, g)}; best = max(best, 1 + longest(nb, m + 1, g, lim - 1)); if (best == lim) return best; } }
  return best; }
static void rec(BR& br, int m, int L, vector<int>& uf) { if (!L) { LINES++; int lo = 0, hi = m; for (int x = 1; x < m; x++) lo = max(lo, br[x].first + 1), hi = min(hi, br[x].second); bool com = lo <= hi;
    for (int v = 0; v < m; v++) { int r = longest(br, m, v, LIM); string p = (v == 0 || v == m - 1) ? "end" : (com && (v == br[1].first || v == br[1].second)) ? "short bracket, common gap" : (v == br[1].first || v == br[1].second) ? "short bracket, no common gap" : "elsewhere"; H[p][r]++;
      if (p[0] == 'e' && p[1] == 'l' || p.back() == 'p' && p.find("no") != string::npos) if (!EX.count(r)) { string s = "brackets"; for (int x = 1; x < m; x++) s += " " + to_string(br[x].first) + "-" + to_string(br[x].second); EX[r] = s + " slot " + to_string(v); } } return; }
  for (int a = 0; a + L < m; a++) { int x = uf[a], y = uf[a + L]; if (x == y) continue; auto s = uf; for (int& z : uf) if (z == y) z = x; br[L] = {a, a + L}; rec(br, m, L - 1, uf); uf = s; } }
int main(int c, char** v) { int m = atoi(v[1]); if (c > 2) LIM = atoi(v[2]); BR br(m); VI uf(m); iota(uf.begin(), uf.end(), 0); rec(br, m, m - 1, uf); printf("m %d lines %ld\n", m, LINES); for (auto& p : H) { printf("  %-30s", p.first.c_str()); for (auto& q : p.second) printf(" %d:%ld", q.first, q.second); puts(""); } for (auto& e : EX) printf("  not special, path of %d: %s\n", e.first, e.second.c_str()); }
