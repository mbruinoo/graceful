// The author's longest-first picture as a measured quantity. For a target tree T on m dots, place brackets longest
// first as edges of T (growth order: each new bracket joins a placed dot to an unplaced neighbour in T, at distance
// equal to the next length). Node = partial line after k brackets, j = m-1-k brackets left.
// d(node) = least defect over ALL completions (remaining dots on remaining slots, any way) -- the author's bound is
// d <= j. live(node) = some growth completion exists (a growth placement of T below the node).
// usage: ./lf m [ex]      all trees on m dots
#include "core.h"
#include <map>
#include <array>
#include <omp.h>
int m; bool EX = false;
struct Ctx {
  vector<vector<int>> adj; int pos[MX], slotUsed[MX], cnt[2 * MX];
  // stats
  map<int, array<long long, 4>> byJ;          // j -> [d=0 live, d=0 dead, d>0, total]
  map<pair<int,int>, long long> dHist;         // (j, d) -> nodes
  long long deadEnds = 0, trapNoChild = 0, trapChildrenBad = 0; map<pair<int,int>, long long> doomHist; // (j at death, j when d first > 0)
  long long viol = 0; string trapEx;
};
// least defect of completion, at most 'cap'+1 returned if none <= cap. witness in W.
static thread_local int bestDef, budget; static thread_local int W[MX];
static void comp(Ctx& C, vector<int>& order, int i, int remEdges, int* curPos) {
  if (bestDef <= budget) return;
  int miss = 0; for (int d = 1; d < m; d++) if (!C.cnt[d]) miss++;
  if (miss - remEdges > budget) return;
  if (i == (int)order.size()) { if (miss < bestDef) { bestDef = miss; for (int v = 0; v < m; v++) W[v] = curPos[v]; } return; }
  int v = order[i]; int p = -1; for (int w : C.adj[v]) if (curPos[w] >= 0) { p = w; break; }
  for (int s = 0; s < m; s++) if (!C.slotUsed[s]) {
    int d = abs(s - curPos[p]); C.cnt[d]++; C.slotUsed[s] = 1; curPos[v] = s;
    // other placed neighbours of v (only p is placed in BFS order from the placed set... other neighbours come later)
    comp(C, order, i + 1, remEdges - 1, curPos);
    C.cnt[d]--; C.slotUsed[s] = 0; curPos[v] = -1;
    if (bestDef <= budget) return;
  }
}
static int leastDefect(Ctx& C, int from, int* wit) {
  vector<int> order; vector<char> seen(m, 0); vector<int> q;
  for (int v = 0; v < m; v++) if (C.pos[v] >= 0) { seen[v] = 1; q.push_back(v); }
  for (size_t h = 0; h < q.size(); h++) for (int w : C.adj[q[h]]) if (!seen[w]) { seen[w] = 1; q.push_back(w); order.push_back(w); }
  int cur[MX]; for (int v = 0; v < m; v++) cur[v] = C.pos[v];
  int rem = order.size();
  for (budget = from; ; budget++) { bestDef = 1 << 20; comp(C, order, 0, rem, cur); if (bestDef <= budget) { for (int v = 0; v < m; v++) wit[v] = W[v]; return bestDef; } }
}
// returns (live, d)
static pair<bool,int> node(Ctx& C, int k, int dpar, int* witPar, int jDoom) {
  int j = m - 1 - k; int wit[MX], d;
  bool consistent = true; for (int v = 0; v < m; v++) if (C.pos[v] >= 0 && C.pos[v] != witPar[v]) consistent = false;
  if (consistent) { d = dpar; for (int v = 0; v < m; v++) wit[v] = witPar[v]; } else d = leastDefect(C, dpar, wit);
  if (d < dpar || d > j) C.viol++;
  if (d > 0 && jDoom < 0) jDoom = j;
  C.dHist[{j, d}]++;
  if (j == 0) { auto& a = C.byJ[0]; if (d == 0) a[0]++; else a[2]++; a[3]++; return {true, d}; }
  int L = j; bool live = false, anyChild = false, anyZeroChild = false;
  for (int a = 0; a < m; a++) if (C.pos[a] >= 0) for (int b : C.adj[a]) if (C.pos[b] < 0) for (int sg = -1; sg <= 1; sg += 2) {
    int s = C.pos[a] + sg * L; if (s < 0 || s >= m || C.slotUsed[s]) continue;
    anyChild = true; C.pos[b] = s; C.slotUsed[s] = 1; C.cnt[L]++;
    auto r = node(C, k + 1, d, wit, jDoom); live |= r.first; if (r.second == 0) anyZeroChild = true;
    C.pos[b] = -1; C.slotUsed[s] = 0; C.cnt[L]--;
  }
  if (d == 0 && !anyZeroChild) {
    if (!anyChild) C.trapNoChild++; else C.trapChildrenBad++;
    if (C.trapEx.empty() || (anyChild && C.trapEx[0] == 'n')) { C.trapEx = string(anyChild ? "children" : "nochild") + ", j=" + to_string(j) + ", dot:slot";
      for (int v = 0; v < m; v++) if (C.pos[v] >= 0) C.trapEx += " " + to_string(v) + ":" + to_string(C.pos[v]); }
  }
  if (!anyChild) { C.deadEnds++; C.doomHist[{j, jDoom}]++; }
  auto& arr = C.byJ[j]; if (d == 0) { if (live) arr[0]++; else arr[1]++; } else arr[2]++; arr[3]++;
  return {live, d};
}
int main(int argc, char** argv) {
  m = atoi(argv[1]); EX = argc > 2;
  TreeIndex TI(m); int nt = TI.par.size();
  vector<Ctx> res(nt);
  long long noGrowth = 0;
  #pragma omp parallel for schedule(dynamic, 1)
  for (int t = 0; t < nt; t++) {
    Ctx& C = res[t]; C.adj.assign(m, {}); auto& p = TI.par[t];
    for (int v = 1; v < m; v++) { C.adj[v].push_back(p[v]); C.adj[p[v]].push_back(v); }
    for (int i = 0; i < 2 * MX; i++) C.cnt[i] = 0;
    bool live = false; int wit[MX]; for (int v = 0; v < m; v++) wit[v] = -2;
    for (int u = 0; u < m; u++) for (int w : C.adj[u]) {     // first bracket: u at slot 0, w at slot m-1
      for (int v = 0; v < m; v++) C.pos[v] = -1; for (int s = 0; s < m; s++) C.slotUsed[s] = 0;
      C.pos[u] = 0; C.pos[w] = m - 1; C.slotUsed[0] = C.slotUsed[m - 1] = 1; C.cnt[m - 1]++;
      live |= node(C, 1, 0, wit, -1).first; C.cnt[m - 1]--;
    }
    if (!live) {
      #pragma omp atomic
      noGrowth++;
    }
  }
  map<int, array<long long, 4>> byJ; map<pair<int,int>, long long> dH, doom; long long dead = 0, tN = 0, tC = 0, viol = 0; int trapTrees = 0; string ex;
  for (int t = 0; t < nt; t++) { auto& C = res[t]; for (auto& kv : C.byJ) for (int i = 0; i < 4; i++) byJ[kv.first][i] += kv.second[i];
    for (auto& kv : C.dHist) dH[kv.first] += kv.second; for (auto& kv : C.doomHist) doom[kv.first] += kv.second;
    dead += C.deadEnds; tN += C.trapNoChild; tC += C.trapChildrenBad; viol += C.viol; if (C.trapNoChild + C.trapChildrenBad) trapTrees++;
    if (ex.empty() && !C.trapEx.empty()) { ex = "tree parents"; for (int v : TI.par[t]) ex += " " + to_string(v); ex += " | " + C.trapEx; } }
  printf("m=%d trees=%d, trees with no growth placement %lld, monotonicity/bound violations %lld\n", m, nt, noGrowth, viol);
  printf(" j | nodes | d=0 and growth-completable | d=0 but no growth completion | d>0 | d histogram\n");
  for (auto it = byJ.rbegin(); it != byJ.rend(); ++it) { int j = it->first; auto& a = it->second;
    printf(" %d | %lld | %lld | %lld | %lld |", j, a[3], a[0], a[1], a[2]); for (auto& kv : dH) if (kv.first.first == j) printf(" %d:%lld", kv.first.second, kv.second); printf("\n"); }
  printf(" dead ends (no growth child, j>0): %lld; (j at death, j when d first > 0 on its path; -1 = never) :", dead);
  for (auto& kv : doom) printf(" (%d,%d):%lld", kv.first.first, kv.first.second, kv.second); printf("\n");
  printf(" traps (d=0, every growth child d>0): with no child %lld, with children %lld; trees having one %d\n", tN, tC, trapTrees);
  if (!ex.empty()) printf(" example: %s\n", ex.c_str());
}
