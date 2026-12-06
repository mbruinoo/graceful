// Debts ("dog-ears") of every bracket at every step of every growth placement on n vertices.
// Labels 0..m (m = n-1). Bracket i (i = 0..m-1) has length m-i and is placed at step i.
// After step t the unused set S_t has m-1-t labels. Debt of bracket e = {a<b} at time t >= e:
//   d_e(t) = #(S_t outside the open interval (a,b)) = |S_t| - #(S_t strictly between a and b).
// Condensed length c_e(t) = (b-a) - #(S_t strictly between) = g_e(t) + d_e(t), g_e(t) = (b-a) - |S_t|.
//
// Usage: ./debts n            -> per-tree table on stdout ("T" lines) and global statistics ("G" lines)
// Build: g++ -O2 -o debts debts.cpp   (delete the binary afterwards; binaries are not kept)
#include <bits/stdc++.h>
using namespace std;
int n, m;
int A[64], B[64], NEWV[64]; // bracket i: feet A<B, NEWV = label first used by it (-1 for bracket 0)
bool used_[64];
long long nplac = 0;

// global statistics
map<int, long long> hMaxDebt, hBirthDebt, hDur, hMaxSim, hTotal;
long long lamPairs = 0, crossPairs = 0, nestPairs = 0, disjPairs = 0; // time intervals of indebted brackets
long long setLaminarPlac = 0;    // placements where missed sets are laminar at every time
long long intervalLaminarPlac = 0; // placements whose debt time-intervals are laminar
long long fifoPlac = 0;          // placements where debts close in reverse order of opening (LIFO) ... counted below
long long monotoneAtBirthOnly = 0;
long long zeroDebtNonStairTimes = 0; // times t>=1 with all debts 0 but the prefix is not a staircase
long long allZeroTimes = 0;

struct TreeAgg {
  int minMaxDebt = 1e9, minTotal = 1e9, minMaxSim = 1e9, minIndebt = 1e9, minRuns = 1e9, minSkips = 1e9, minTidy = 1e9;
  long long count = 0;
  // joint: min max debt among builds achieving minRuns etc. (filled later)
  int minMaxDebtGivenMinRuns = 1e9;
  vector<array<int,7>> rows; // per placement: maxdebt,total,maxsim,indebt,runs,skips,tidy
  string example; // a build attaining minMaxDebt
};
map<string, TreeAgg> trees;

string canon(int v, int p, vector<vector<int>>& adj) {
  vector<string> ch;
  for (int w : adj[v]) if (w != p) ch.push_back(canon(w, v, adj));
  sort(ch.begin(), ch.end());
  string s = "(";
  for (auto& c : ch) s += c;
  return s + ")";
}
string treeCanon() {
  vector<vector<int>> adj(n);
  for (int i = 0; i < m; i++) { adj[A[i]].push_back(B[i]); adj[B[i]].push_back(A[i]); }
  // centers
  vector<int> deg(n), leaves; int rem = n;
  for (int v = 0; v < n; v++) { deg[v] = adj[v].size(); if (deg[v] <= 1) leaves.push_back(v); }
  while (rem > 2) {
    vector<int> nl; rem -= leaves.size();
    for (int v : leaves) for (int w : adj[v]) if (--deg[w] == 1) nl.push_back(w);
    leaves = nl;
  }
  if (leaves.size() == 1) return canon(leaves[0], -1, adj);
  string a = canon(leaves[0], leaves[1], adj), b = canon(leaves[1], leaves[0], adj);
  if (a > b) swap(a, b);
  return a + "|" + b;
}

void analyse() {
  nplac++;
  // unused sets over time: filled[t] = label filled at step t
  // inS[t][x]
  static int d[64][64]; // d[e][t]
  static bool inS[64][64];
  for (int x = 0; x <= m; x++) inS[0][x] = !(x == 0 || x == m);
  for (int t = 1; t < m; t++) { for (int x = 0; x <= m; x++) inS[t][x] = inS[t - 1][x]; inS[t][NEWV[t]] = false; }
  int maxdebt = 0, total = 0, maxsim = 0, indebt = 0;
  int birth[64], close_[64];
  for (int e = 0; e < m; e++) { birth[e] = e; close_[e] = e; }
  for (int t = 0; t < m; t++) {
    int sz = m - 1 - t, sim = 0;
    for (int e = 0; e <= t; e++) {
      int under = 0; for (int x = A[e] + 1; x < B[e]; x++) under += inS[t][x];
      d[e][t] = sz - under;
      total += d[e][t]; if (d[e][t] > 0) { sim++; close_[e] = t + 1; }
    }
    maxsim = max(maxsim, sim);
    bool allz = (sim == 0);
    if (allz && t >= 1 && t <= m - 2) {
      allZeroTimes++;
      // is the prefix 0..t a staircase in the sense: each bracket shares a foot with the previous, other foot one step inward
      bool stair = true;
      for (int e = 1; e <= t; e++) {
        bool ok = (A[e] == A[e - 1] && B[e] == B[e - 1] - 1) || (B[e] == B[e - 1] && A[e] == A[e - 1] + 1);
        if (!ok) stair = false;
      }
      if (!stair) zeroDebtNonStairTimes++;
    }
  }
  for (int e = 0; e < m; e++) {
    hBirthDebt[d[e][e]]++;
    if (d[e][e] > 0) { indebt++; hDur[close_[e] - e]++; }
    maxdebt = max(maxdebt, d[e][e]);
  }
  hMaxDebt[maxdebt]++; hMaxSim[maxsim]++; hTotal[total]++;
  // laminarity of debt time intervals [birth, close)
  bool lamI = true;
  for (int e = 0; e < m; e++) if (d[e][e] > 0) for (int f = e + 1; f < m; f++) if (d[f][f] > 0) {
    int b1 = e, c1 = close_[e], b2 = f, c2 = close_[f];
    if (c1 <= b2) disjPairs++;
    else if (c2 <= c1) nestPairs++;
    else { crossPairs++; lamI = false; }
  }
  if (lamI) intervalLaminarPlac++;
  // laminarity of missed sets M_e(t) = S_t \ (a,b)
  bool lamS = true;
  for (int t = 0; t < m && lamS; t++)
    for (int e = 0; e <= t && lamS; e++) if (d[e][t] > 0)
      for (int f = e + 1; f <= t && lamS; f++) if (d[f][t] > 0) {
        bool eSubF = true, fSubE = true, disj = true;
        for (int x = 0; x <= m; x++) if (inS[t][x]) {
          bool me = (x < A[e] || x > B[e]), mf = (x < A[f] || x > B[f]);
          if (me && !mf) eSubF = false;
          if (mf && !me) fSubE = false;
          if (me && mf) disj = false;
        }
        if (!(eSubF || fSubE || disj)) lamS = false;
      }
  if (lamS) setLaminarPlac++;
  // runs, skips, tidiness (folds cost A)
  int maxruns = 0, maxskips = 0; bool skipValid = true; int tidy = 0;
  for (int t = 0; t < m; t++) {
    // runs of S_t
    vector<pair<int,int>> runs; // start,len
    for (int x = 1; x < m; x++) if (inS[t][x] && !inS[t][x - 1]) { int y = x; while (inS[t][y]) y++; runs.push_back({x, y - x}); }
    maxruns = max(maxruns, (int)runs.size());
    int big = 0; for (auto& r : runs) if (r.second >= 2) big++;
    if (big > 1) skipValid = false;
    if (!runs.empty()) maxskips = max(maxskips, (int)runs.size() - 1);
    // tidiness for the step t+1 (uses S_t, before the step)
    if (t + 1 < m) {
      int x = NEWV[t + 1]; int y = (A[t + 1] == x) ? B[t + 1] : A[t + 1];
      int mi = 0; for (int i = 1; i < (int)runs.size(); i++) if (runs[i].second > runs[mi].second) mi = i;
      int ri = -1; for (int i = 0; i < (int)runs.size(); i++) if (x >= runs[i].first && x < runs[i].first + runs[i].second) ri = i;
      int r; if (y > x) r = x - runs[ri].first; else r = runs[ri].first + runs[ri].second - 1 - x;
      if (!(ri == mi && r == 0)) tidy++;
    }
  }
  string key = treeCanon();
  TreeAgg& T = trees[key];
  T.count++;
  if (maxdebt < T.minMaxDebt) {
    T.minMaxDebt = maxdebt;
    string s; for (int i = 0; i < m; i++) { s += to_string(A[i]) + "-" + to_string(B[i]) + (i + 1 < m ? "," : ""); }
    T.example = s;
  }
  T.minTotal = min(T.minTotal, total); T.minMaxSim = min(T.minMaxSim, maxsim);
  T.minIndebt = min(T.minIndebt, indebt); T.minRuns = min(T.minRuns, maxruns);
  if (skipValid) T.minSkips = min(T.minSkips, maxskips);
  T.minTidy = min(T.minTidy, tidy);
  T.rows.push_back({maxdebt, total, maxsim, indebt, maxruns, skipValid ? maxskips : 99, tidy});
}

void dfs(int i) {
  if (i == m) { analyse(); return; }
  int k = m - i; // length of bracket i = number of unused labels before the step
  for (int x = 1; x < m; x++) if (!used_[x]) {
    for (int s = -1; s <= 1; s += 2) {
      int y = x + s * k;
      if (y < 0 || y > m || !used_[y]) continue;
      used_[x] = true; A[i] = min(x, y); B[i] = max(x, y); NEWV[i] = x;
      dfs(i + 1);
      used_[x] = false;
    }
  }
}

int main(int argc, char** argv) {
  n = atoi(argv[1]); m = n - 1;
  memset(used_, 0, sizeof used_);
  used_[0] = used_[m] = true; A[0] = 0; B[0] = m; NEWV[0] = -1;
  dfs(1);
  printf("G n=%d placements=%lld trees=%zu\n", n, nplac, trees.size());
  auto pr = [&](const char* name, map<int, long long>& h) { printf("G %s", name); for (auto& p : h) printf(" %d:%lld", p.first, p.second); printf("\n"); };
  pr("maxdebt_per_placement", hMaxDebt); pr("birthdebt_per_bracket", hBirthDebt); pr("open_duration_of_indebted_brackets", hDur);
  pr("max_simultaneous", hMaxSim);
  printf("G interval_pairs disjoint=%lld nested=%lld crossing=%lld\n", disjPairs, nestPairs, crossPairs);
  printf("G placements_interval_laminar=%lld placements_missedset_laminar=%lld\n", intervalLaminarPlac, setLaminarPlac);
  printf("G all_debts_zero_times(1<=t<=m-2)=%lld of_which_prefix_not_staircase=%lld\n", allZeroTimes, zeroDebtNonStairTimes);
  for (auto& kv : trees) {
    auto& T = kv.second;
    int best = 1e9; for (auto& r : T.rows) if (r[4] == T.minRuns) best = min(best, r[0]);
    int bestSk = 1e9; for (auto& r : T.rows) if (r[5] == T.minSkips) bestSk = min(bestSk, r[0]);
    int bestTd = 1e9; for (auto& r : T.rows) if (r[6] == T.minTidy) bestTd = min(bestTd, r[0]);
    printf("T %s count=%lld minMaxDebt=%d minTotal=%d minMaxSim=%d minIndebt=%d minRuns=%d minSkips=%d minTidyA=%d mdAtMinRuns=%d mdAtMinSkips=%d mdAtMinTidy=%d ex=%s\n",
           kv.first.c_str(), T.count, T.minMaxDebt, T.minTotal, T.minMaxSim, T.minIndebt, T.minRuns, T.minSkips == 1e9 ? -1 : T.minSkips, T.minTidy,
           best, bestSk, bestTd, T.example.c_str());
  }
}
