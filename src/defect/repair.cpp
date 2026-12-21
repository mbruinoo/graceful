// Distance (number of swap / one-dot-shift moves, same tree) from defect-1 lines to the nearest graceful line.
// usage: ./repair m all      every defect-1 line on m dots: distance 1, 2, 3, more; split by (doubled D, missing M)
//        ./repair m top      the canonical lines: a graceful line of T-leaf on m-1 dots plus the leaf on the new top
//                            slot m-1 (parent at slot p >= 1, so e = m-1-p is doubled and m-1 is missing);
//                            distance by e, and whether moving the leaf alone repairs (= a sorted-gap insert exists)
#include "enumlines.h"
#include <map>
int m; vector<vector<int>> sig; vector<u64> G0, G1;
static bool has(const vector<u64>& v, u64 k) { return binary_search(v.begin(), v.end(), k); }
static void buildMoves() {
  for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { vector<int> s(m); for (int k = 0; k < m; k++) s[k] = k == i ? j : k == j ? i : k; sig.push_back(s); }
  for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) { if (abs(i - j) < 2) continue; vector<int> s(m);
    for (int k = 0; k < m; k++) { int t; if (k == i) t = j; else if (i < j && k > i && k <= j) t = k - 1; else if (j < i && k >= j && k < i) t = k + 1; else t = k; s[k] = t; } sig.push_back(s); }
}
static int dist(const int* A, const int* B, int cap) {        // 1..cap, or cap+1
  int A2[MX], B2[MX], A3[MX], B3[MX];
  for (auto& s : sig) { for (int e = 0; e < m - 1; e++) { A2[e] = s[A[e]]; B2[e] = s[B[e]]; } if (defectOf(A2, B2, m) == 0) return 1; }
  if (cap < 2) return 2;
  for (auto& s : sig) { for (int e = 0; e < m - 1; e++) { A2[e] = s[A[e]]; B2[e] = s[B[e]]; } if (has(G1, lineKey(A2, B2, m))) return 2; }
  if (cap < 3) return 3;
  for (auto& s : sig) { for (int e = 0; e < m - 1; e++) { A2[e] = s[A[e]]; B2[e] = s[B[e]]; }
    for (auto& t : sig) { for (int e = 0; e < m - 1; e++) { A3[e] = t[A2[e]]; B3[e] = t[B2[e]]; } if (has(G1, lineKey(A3, B3, m))) return 3; } }
  return 4;
}
int main(int argc, char** argv) {
  m = atoi(argv[1]); string mode = argv[2]; int cap = argc > 3 ? atoi(argv[3]) : 3;
  buildMoves(); int nth = omp_get_max_threads();
  { vector<vector<u64>> b(nth); auto fn = [&](const int* A, const int* B, int tid) { b[tid].push_back(lineKey(A, B, m)); };
    Enumerator<decltype(fn)> E(m, 0, fn); E.run(); for (auto& x : b) G0.insert(G0.end(), x.begin(), x.end()); sort(G0.begin(), G0.end()); }
  { vector<vector<u64>> b(nth);
    #pragma omp parallel for
    for (size_t i = 0; i < G0.size(); i++) { int A[MX], B[MX], A2[MX], B2[MX]; keyToLine(G0[i], m, A, B); auto& o = b[omp_get_thread_num()]; o.push_back(G0[i]);
      for (auto& s : sig) { for (int e = 0; e < m - 1; e++) { A2[e] = s[A[e]]; B2[e] = s[B[e]]; } o.push_back(lineKey(A2, B2, m)); } }
    for (auto& x : b) G1.insert(G1.end(), x.begin(), x.end()); sort(G1.begin(), G1.end()); G1.erase(unique(G1.begin(), G1.end()), G1.end()); }
  printf("m=%d graceful lines %zu, lines within one move of one %zu\n", m, G0.size(), G1.size());
  if (mode == "all") {
    vector<map<pair<int,int>, array<long long, 5>>> R(nth); vector<vector<string>> ex(nth);
    auto fn = [&](const int* A, const int* B, int tid) {
      if (defectOf(A, B, m) != 1) return; int c[MX] = {0}; for (int e = 0; e < m - 1; e++) c[abs(A[e] - B[e])]++;
      int D = 0, M = 0; for (int d = 1; d < m; d++) { if (c[d] == 2) D = d; if (!c[d]) M = d; }
      int k = dist(A, B, cap); R[tid][{D, M}][k]++;
      if (k > cap && ex[tid].size() < 3) { string s; for (int e = 0; e < m - 1; e++) s += " " + to_string(A[e]) + "-" + to_string(B[e]); ex[tid].push_back(s); } };
    Enumerator<decltype(fn)> E(m, 1, fn); E.run();
    map<pair<int,int>, array<long long, 5>> T; for (auto& r : R) for (auto& kv : r) for (int k = 0; k < 5; k++) T[kv.first][k] += kv.second[k];
    array<long long, 5> tot{}; array<long long, 5> top{}; for (auto& kv : T) for (int k = 0; k < 5; k++) { tot[k] += kv.second[k]; if (kv.first.second == m - 1) top[k] += kv.second[k]; }
    printf("all defect-1 lines: distance 1 %lld, 2 %lld, 3 %lld, more than %d: %lld\n", tot[1], tot[2], tot[3], cap, tot[cap + 1]);
    printf("  of which missing the longest length (M = m-1): 1 %lld, 2 %lld, 3 %lld, more %lld\n", top[1], top[2], top[3], top[cap + 1]);
    printf("  (D,M) classes with lines farther than %d:", cap); for (auto& kv : T) if (kv.second[cap + 1]) printf(" (%d,%d):%lld/%lld", kv.first.first, kv.first.second, kv.second[cap + 1], kv.second[1] + kv.second[2] + kv.second[3] + kv.second[4]); printf("\n");
    for (auto& e : ex) for (auto& s : e) printf("  farther than %d:%s\n", cap, s.c_str());
  } else {
    // graceful lines on m-1 dots, each slot p as parent of a new top leaf
    int mm = m - 1; vector<u64> L0; { vector<vector<u64>> b(nth); auto fn = [&](const int* A, const int* B, int tid) { b[tid].push_back(lineKey(A, B, mm)); };
      Enumerator<decltype(fn)> E(mm, 0, fn); E.run(); for (auto& x : b) L0.insert(L0.end(), x.begin(), x.end()); }
    vector<array<long long, 6>> byE(m, array<long long, 6>{});         // [e][dist 1..4], [5] = moving the leaf alone repairs
    vector<vector<array<long long, 6>>> loc(nth, byE);
    vector<map<string, array<long long, 2>>> perTree(nth);
    #pragma omp parallel for schedule(dynamic, 64)
    for (size_t i = 0; i < L0.size(); i++) {
      int A[MX], B[MX]; keyToLine(L0[i], mm, A, B); auto& o = loc[omp_get_thread_num()];
      for (int p = 1; p < mm; p++) {
        A[mm - 1] = p; B[mm - 1] = m - 1; int e = m - 1 - p;
        int k = dist(A, B, cap); o[e][k]++;
        { string c = canonLine(A, B, m); auto& tt = perTree[omp_get_thread_num()][c]; tt[0]++; if (k == 1) tt[1]++; }
        // leaf alone: remove leaf, reinsert at any gap g attached to p (old slots >= g move up)
        bool ok = false; int A2[MX], B2[MX];
        for (int g = 0; g <= mm && !ok; g++) { for (int t = 0; t < mm - 1; t++) { A2[t] = A[t] + (A[t] >= g); B2[t] = B[t] + (B[t] >= g); }
          A2[mm - 1] = p + (p >= g); B2[mm - 1] = g; if (defectOf(A2, B2, m) == 0) ok = true; }
        o[e][5] += ok;
      }
    }
    for (auto& o : loc) for (int e = 0; e < m; e++) for (int k = 0; k < 6; k++) byE[e][k] += o[e][k];
    printf("top-leaf lines from %zu graceful lines on %d dots; by doubled length e = m-1-p: distance 1 / 2 / 3 / more | leaf move alone repairs\n", L0.size(), mm);
    for (int e = 1; e < m - 1; e++) printf("  e=%d: %lld / %lld / %lld / %lld | %lld\n", e, byE[e][1], byE[e][2], byE[e][3], byE[e][4], byE[e][5]);
    map<string, array<long long, 2>> PT; for (auto& x : perTree) for (auto& kv : x) { PT[kv.first][0] += kv.second[0]; PT[kv.first][1] += kv.second[1]; }
    int all1 = 0; for (auto& kv : PT) if (kv.second[0] == kv.second[1]) { all1++; printf("  every top-leaf line of this tree is one move from graceful: %s (%lld lines)\n", kv.first.c_str(), kv.second[0]); }
    printf("  trees with every top-leaf line one move from graceful: %d of %zu\n", all1, PT.size());
  }
}
