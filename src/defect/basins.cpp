// Components of the set of lines with defect <= L (L = 1 or 2) under swap/shift moves, per tree.
// Reports: trees whose defect<=L set is disconnected; components of the defect-exactly-L set (L>=1 part) with no
// neighbour of smaller defect ("closed basins": a walk that never rises above L cannot leave them); smallest examples.
// usage: ./basins m L
#include "enumlines.h"
#include <mutex>
#include <map>
int m, L;
int main(int argc, char** argv) {
  m = atoi(argv[1]); L = atoi(argv[2]);
  TreeIndex TI(m); int nt = TI.par.size();
  int nth = omp_get_max_threads();
  vector<vector<pair<u64, int>>> buf(nth);           // key, tree*16+defect
  auto fn = [&](const int* A, const int* B, int tid) {
    int d = defectOf(A, B, m); int t = TI.id.at(canonLine(A, B, m));
    buf[tid].push_back({lineKey(A, B, m), t * 16 + d}); };
  Enumerator<decltype(fn)> E(m, L, fn); E.run();
  vector<pair<u64, int>> all; for (auto& b : buf) { all.insert(all.end(), b.begin(), b.end()); vector<pair<u64,int>>().swap(b); }
  sort(all.begin(), all.end()); size_t N = all.size();
  auto idx = [&](u64 k) -> long long { auto it = lower_bound(all.begin(), all.end(), make_pair(k, -1)); if (it == all.end() || it->first != k) return -1; return it - all.begin(); };
  // moves
  vector<vector<int>> sig;
  for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { vector<int> s(m); for (int k = 0; k < m; k++) s[k] = k == i ? j : k == j ? i : k; sig.push_back(s); }
  for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) { if (abs(i - j) < 2) continue; vector<int> s(m);
    for (int k = 0; k < m; k++) { int t; if (k == i) t = j; else if (i < j && k > i && k <= j) t = k - 1; else if (j < i && k >= j && k < i) t = k + 1; else t = k; s[k] = t; } sig.push_back(s); }
  vector<int> par(N); for (size_t i = 0; i < N; i++) par[i] = i;
  auto F = [&](int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; };
  vector<char> exitDown(N, 0);                           // has a neighbour of smaller defect
  vector<char> strictMin(N, 0);
  // neighbour edges within the set, in chunks (parallel), unions after each chunk; level-L edges kept for par2
  vector<int> par2(N); for (size_t i = 0; i < N; i++) par2[i] = i;
  auto F2 = [&](int x) { while (par2[x] != x) { par2[x] = par2[par2[x]]; x = par2[x]; } return x; };
  vector<vector<pair<int,int>>> eb(nth);
  const size_t CH = 1 << 20;
  for (size_t c0 = 0; c0 < N; c0 += CH) {
  size_t c1 = min(N, c0 + CH);
  #pragma omp parallel for schedule(dynamic, 4096)
  for (size_t i = c0; i < c1; i++) {
    int tid = omp_get_thread_num(); int A[MX], B[MX], A2[MX], B2[MX]; keyToLine(all[i].first, m, A, B);
    int d = all[i].second & 15; bool down = false, allWorse = true;
    for (auto& s : sig) {
      for (int e = 0; e < m - 1; e++) { A2[e] = s[A[e]]; B2[e] = s[B[e]]; }
      int d2 = defectOf(A2, B2, m);
      if (d2 < d) down = true; if (d2 <= d && lineKey(A2, B2, m) != all[i].first) allWorse = false;
      if (d2 <= L) { long long j = idx(lineKey(A2, B2, m)); if (j < 0) { fprintf(stderr, "BUG\n"); exit(1); } if ((long long)i < j) eb[tid].push_back({(int)i, (int)j}); }
    }
    exitDown[i] = down; strictMin[i] = (d > 0 && allWorse);
  }
  for (auto& b : eb) { for (auto& e : b) { int a = F(e.first), c = F(e.second); if (a != c) par[a] = c;
      if ((all[e.first].second & 15) == L && (all[e.second].second & 15) == L) { int a2 = F2(e.first), c2 = F2(e.second); if (a2 != c2) par2[a2] = c2; } }
    vector<pair<int,int>>().swap(b); }
  }
  map<int, long long> compsPerTree;                     // tree -> #components of defect<=L set
  vector<long long> lines(nt, 0), comps(nt, 0), closed(nt, 0), closedLines(nt, 0), smin(nt, 0), nL(nt, 0);
  vector<char> rootHasExit(N, 0); vector<int> csize(N, 0);
  for (size_t i = 0; i < N; i++) { int t = all[i].second >> 4; lines[t]++; if ((int)F(i) == (int)i) comps[t]++;
    if ((all[i].second & 15) == L) { nL[t]++; csize[F2(i)]++; if (exitDown[i]) rootHasExit[F2(i)] = 1; } if (strictMin[i]) smin[t]++; }
  long long totClosed = 0, totClosedLines = 0, totSmin = 0, disc = 0, totL = 0; int ex = 0;
  map<int, long long> closedSizeHist;
  for (size_t i = 0; i < N; i++) if ((all[i].second & 15) == L && (int)F2(i) == (int)i && !rootHasExit[i]) {
    int t = all[i].second >> 4; closed[t]++; closedLines[t] += csize[i]; closedSizeHist[csize[i]]++;
    if (ex < 4) { ex++; int A[MX], B[MX]; keyToLine(all[i].first, m, A, B); printf("  closed basin of %d line(s), e.g. edges", csize[i]); for (int e = 0; e < m - 1; e++) printf(" %d-%d", A[e], B[e]); printf("\n"); } }
  int wt = -1; double worst = -1;
  for (int t = 0; t < nt; t++) { totClosed += closed[t]; totClosedLines += closedLines[t]; totSmin += smin[t]; totL += nL[t]; if (comps[t] > 1) disc++;
    if (nL[t] && (double)closedLines[t] / nL[t] > worst) { worst = (double)closedLines[t] / nL[t]; wt = t; } }
  printf("m=%d L=%d lines(defect<=L)=%zu trees=%d | trees whose defect<=%d set is disconnected: %lld | defect-%d lines %lld in closed basins %lld (%lld basins) | strict local minima %lld\n",
    m, L, N, nt, L, disc, L, totL, totClosedLines, totClosed, totSmin);
  printf("  closed basin sizes:"); for (auto& kv : closedSizeHist) printf(" %d:%lld", kv.first, kv.second); printf("\n");
  if (wt >= 0) { printf("  largest share of defect-%d lines in closed basins: %.3f, tree parents", L, worst); for (int v : TI.par[wt]) printf(" %d", v); printf("\n"); }
  long long mc = 0; int mt = -1; for (int t = 0; t < nt; t++) if (comps[t] > mc) { mc = comps[t]; mt = t; }
  printf("  most components for one tree: %lld (tree parents", mc); for (int v : TI.par[mt]) printf(" %d", v); printf(")\n");
}
