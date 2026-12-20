// Robin Hood Lemma probe.  Shift-closed graphs on 0..M-1, t[d] = length of diagonal d (1..M-1).
// A SWING (i -> j, pivot w) removes edge {i,w}, the last edge of diagonal |i-w| (t = min(i,w)+1),
// and adds edge {j,w}, the next edge of diagonal |j-w| (t = min(j,w)); it changes the degrees by -e_i + e_j.
// Every single rod exchange that realises -e_i+e_j (i<j) is a swing (ROBINHOOD.md section 1).
//   ./rh M        statistics for all sorted c and all sorted unit transfers c -> b = c - e_i + e_j
#include <bits/stdc++.h>
using namespace std;
int M;
typedef vector<int> V;
map<V, vector<V>> R;  // sorted degree sequence -> realisations t (t[0] unused)
V deg(const V& t) {
  V b(M, 0);
  for (int d = 1; d < M; d++) for (int k = 0; k < t[d]; k++) { b[k]++; b[k + d]++; }
  return b;
}
bool sorted_(const V& b) { for (int k = 0; k + 1 < M; k++) if (b[k] < b[k + 1]) return false; return true; }
void rec(V& t, int d) {
  if (d == M) { V b = deg(t); if (sorted_(b)) R[b].push_back(t); return; }
  for (int x = 0; x <= M - d; x++) { t[d] = x; rec(t, d + 1); }
}
// pivots w giving a swing i->j in t
vector<int> swings(const V& t, int i, int j) {
  vector<int> out;
  for (int w = 0; w < M; w++) {
    if (w == i || w == j) continue;
    int e = abs(i - w), d = abs(j - w);
    if (d == e) continue;
    if (t[e] == min(i, w) + 1 && t[d] == min(j, w)) out.push_back(w);
  }
  return out;
}
int kind(const V& c, int i, int j) {  // Brylawski covers: 2 = adjacent (j=i+1); 1 = run (c_i = c_j + 2, j>i+1); 0 = not a cover
  if (j == i + 1) return 2; return c[i] == c[j] + 2 ? 1 : 0;
}
string S(const V& v, int from = 0) { string s; for (size_t k = from; k < v.size(); k++) { s += to_string(v[k]); if (k + 1 < v.size()) s += ","; } return s; }
int main(int argc, char** argv) {
  M = atoi(argv[1]);
  V t(M, 0); rec(t, 1);
  long nT[3] = {0, 0, 0}, nZero[3] = {0, 0, 0}, nAllSwing[3] = {0, 0, 0};
  vector<string> ex[3];
  map<string, long> pivotType[3];  // which pivot position class is used: L (w<i), M (i<w<j), R (w>j)
  for (auto& [c, Tc] : R) {
    for (int i = 0; i < M; i++) for (int j = i + 1; j < M; j++) {
      V b = c; b[i]--; b[j]++;
      if (b[i] < 0 || !sorted_(b)) continue;
      int cv = kind(c, i, j);
      nT[cv]++;
      int good = 0;
      set<char> types;
      for (auto& tt : Tc) {
        auto P = swings(tt, i, j);
        if (!P.empty()) good++;
        for (int w : P) types.insert(w < i ? 'L' : (w < j ? 'M' : 'R'));
      }
      string ty(types.begin(), types.end()); pivotType[cv][ty.empty() ? "-" : ty]++;
      if (good == 0) { nZero[cv]++; if (ex[cv].size() < 6) ex[cv].push_back("c=" + S(c) + " i=" + to_string(i) + " j=" + to_string(j) + " #real=" + to_string(Tc.size()) + (R.count(b) ? " b realised" : " b NOT realised")); }
      if (good == (int)Tc.size()) nAllSwing[cv]++;
    }
  }
  const char* KN[3] = {"non-cover", "RUN cover", "ADJACENT cover"};
  for (int cv = 2; cv >= 0; cv--) {
    printf("M=%d %s transfers: %ld; with no realisation of c one swing from b: %ld; every realisation of c swings: %ld\n", M, KN[cv], nT[cv], nZero[cv], nAllSwing[cv]);
    for (auto& s : ex[cv]) printf("   %s\n", s.c_str());
    printf("   pivot classes used (L: w<i, M: i<w<j, R: w>j):");
    for (auto& [k, v] : pivotType[cv]) printf(" %s:%ld", k.c_str(), v);
    printf("\n");
  }
}
