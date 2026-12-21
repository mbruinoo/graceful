// Enumerate every line on m dots (tree drawn on slots 0..m-1, i.e. a labelling up to automorphism) with defect <= K,
// and measure the landscape: counts per tree and defect; for each line with defect d >= 1 the best defect one move
// away (X = swap two dots, H = move one dot to another slot, F = reverse a branch whose slots form an interval);
// for defect-1 lines with no one-move repair, whether two moves (X or H) repair.
// usage: ./dlines m K [two] [ex]     (two: also test two-move repair of defect-1 lines; ex: print examples)
#include "core.h"
#include <omp.h>
#include <map>
#include <mutex>
#include <cstring>
int m, K; bool TWO = false, EX = false;

struct Stats {
  vector<vector<long long>> hist;                 // [tree][defect]
  long long trapX[MX] = {0}, trapH[MX] = {0}, trapF[MX] = {0}, trapXH[MX] = {0}, trapAll[MX] = {0}, strictXH[MX] = {0}, cnt[MX] = {0};
  long long rep1X = 0, rep1H = 0, rep1F = 0, rep1any = 0, rep1XH = 0, no1 = 0, rep2 = 0, no2 = 0;
  vector<long long> t1, t1rep;                    // per tree: defect-1 lines, repaired in one move (any)
};
TreeIndex* TI;
vector<int> sigmas_flat; int nX, nH;             // permutation list for X and H moves
mutex mu; int exPrinted = 0;

static int applyDef(const int* A, const int* B, const int* s) {
  int c[MX] = {0}, miss = 0;
  for (int i = 0; i < m - 1; i++) c[abs(s[A[i]] - s[B[i]])]++;
  for (int d = 1; d < m; d++) if (!c[d]) miss++;
  return miss;
}
static void buildPerms() {
  // X: swaps
  for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { for (int k = 0; k < m; k++) sigmas_flat.push_back(k == i ? j : k == j ? i : k); }
  nX = sigmas_flat.size() / m;
  // H: move dot at i to j (|i-j| >= 2; adjacent moves are swaps)
  for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) { if (abs(i - j) < 2) continue;
    for (int k = 0; k < m; k++) { int t; if (k == i) t = j; else if (i < j && k > i && k <= j) t = k - 1; else if (j < i && k >= j && k < i) t = k + 1; else t = k; sigmas_flat.push_back(t); } }
  nH = sigmas_flat.size() / m - nX;
}
static int flipBest(const int* A, const int* B, int& cntF) {     // best defect over branch reversals
  vector<vector<int>> adj(m); for (int i = 0; i < m - 1; i++) { adj[A[i]].push_back(B[i]); adj[B[i]].push_back(A[i]); }
  int best = 99; cntF = 0;
  for (int e = 0; e < m - 1; e++) for (int side = 0; side < 2; side++) {
    int root = side ? B[e] : A[e], block = side ? A[e] : B[e];
    vector<int> st = {root}; vector<char> in(m, 0); in[root] = 1; int lo = root, hi = root, sz = 0;
    while (!st.empty()) { int v = st.back(); st.pop_back(); sz++; lo = min(lo, v); hi = max(hi, v);
      for (int w : adj[v]) if (!in[w] && !(v == root && w == block)) { in[w] = 1; st.push_back(w); } }
    if (hi - lo + 1 != sz || sz < 2) continue;
    int s[MX]; for (int k = 0; k < m; k++) s[k] = (k >= lo && k <= hi) ? lo + hi - k : k;
    cntF++; best = min(best, applyDef(A, B, s));
  }
  return best;
}
static void printLine(const char* tag, const int* A, const int* B) {
  printf("%s", tag); for (int i = 0; i < m - 1; i++) printf(" %d-%d", A[i], B[i]);
  int c[MX] = {0}; for (int i = 0; i < m - 1; i++) c[abs(A[i] - B[i])]++;
  printf("  doubled:"); for (int d = 1; d < m; d++) if (c[d] > 1) printf(" %d", d);
  printf(" missing:"); for (int d = 1; d < m; d++) if (!c[d]) printf(" %d", d); printf("\n");
}
static void visit(const int* A, const int* B, Stats& S) {
  int d = defectOf(A, B, m);
  int t = TI->id.at(canonLine(A, B, m));
  S.hist[t][d]++; S.cnt[d]++;
  if (d == 0) return;
  int bX = 99, bH = 99, wX = -1, wH = -1;
  for (int k = 0; k < nX; k++) { int v = applyDef(A, B, &sigmas_flat[k * m]); bX = min(bX, v); wX = max(wX, v); }
  for (int k = 0; k < nH; k++) { int v = applyDef(A, B, &sigmas_flat[(nX + k) * m]); bH = min(bH, v); wH = max(wH, v); }
  int cf; int bF = flipBest(A, B, cf);
  int bXH = min(bX, bH);
  if (bX >= d) S.trapX[d]++; if (bH >= d) S.trapH[d]++; if (bF >= d) S.trapF[d]++;
  if (bXH >= d) S.trapXH[d]++; if (min(bXH, bF) >= d) S.trapAll[d]++; if (bXH > d) S.strictXH[d]++;
  if (d == 1) {
    S.t1[t]++;
    if (bX == 0) S.rep1X++; if (bH == 0) S.rep1H++; if (bF == 0) S.rep1F++; if (bXH == 0) S.rep1XH++;
    if (min(bXH, bF) == 0) { S.rep1any++; S.t1rep[t]++; }
    else {
      S.no1++;
      if (TWO && bXH > 0) {
        bool ok = false; int A2[MX], B2[MX];
        for (int k = 0; k < nX + nH && !ok; k++) { const int* s = &sigmas_flat[k * m];
          for (int i = 0; i < m - 1; i++) { A2[i] = s[A[i]]; B2[i] = s[B[i]]; }
          for (int l = 0; l < nX + nH; l++) if (applyDef(A2, B2, &sigmas_flat[l * m]) == 0) { ok = true; break; } }
        if (ok) S.rep2++; else { S.no2++; if (EX) { lock_guard<mutex> g(mu); if (exPrinted < 5) { exPrinted++; printLine("  no 2-move repair:", A, B); } } }
      }
      if (EX) { lock_guard<mutex> g(mu); if (exPrinted < 3) { exPrinted++; printLine("  no 1-move repair:", A, B); } }
    }
  }
}

// ---- enumeration: lengths from m-1 down to 1, count c_d >= 0 brackets of each, union-find with rollback ----
struct UF { int p[MX], sz[MX]; int hist[2 * MX], hn = 0;
  void init() { for (int i = 0; i < m; i++) { p[i] = i; sz[i] = 1; } hn = 0; }
  int f(int x) { while (p[x] != x) x = p[x]; return x; }
  bool unite(int a, int b) { a = f(a); b = f(b); if (a == b) return false; if (sz[a] > sz[b]) swap(a, b); p[a] = b; sz[b] += sz[a]; hist[hn++] = a; return true; }
  void undo() { int a = hist[--hn]; sz[p[a]] -= sz[a]; p[a] = a; } };
struct Task { int A[MX], B[MX], ne, d, miss; };

static void rec(int d, int ne, int miss, int* A, int* B, UF& uf, Stats& S, vector<Task>* collect, int stopAt);
static void place(int d, int c, int from, int ne, int miss, int* A, int* B, UF& uf, Stats& S, vector<Task>* collect, int stopAt) {
  if (c == 0) { rec(d - 1, ne, miss, A, B, uf, S, collect, stopAt); return; }
  for (int p = from; p + d < m; p++) {
    if (!uf.unite(p, p + d)) continue;
    A[ne] = p; B[ne] = p + d;
    place(d, c - 1, p + 1, ne + 1, miss, A, B, uf, S, collect, stopAt);
    uf.undo();
  }
}
static void rec(int d, int ne, int miss, int* A, int* B, UF& uf, Stats& S, vector<Task>* collect, int stopAt) {
  if (collect && d == stopAt) { Task t; memcpy(t.A, A, sizeof t.A); memcpy(t.B, B, sizeof t.B); t.ne = ne; t.d = d; t.miss = miss; collect->push_back(t); return; }
  if (d == 0) { if (ne == m - 1) visit(A, B, S); return; }
  int need = m - 1 - ne;
  // lengths d..1 remain: each missing one costs 1; total extra = missing overall at the end, so miss + (#zero among rest) <= K
  for (int c = 0; c <= min(need, m - d); c++) {
    int nm = miss + (c == 0);
    if (nm > K) continue;
    // excess so far: brackets beyond one per length; final defect = final missing = total excess
    place(d, c, 0, ne, nm, A, B, uf, S, collect, stopAt);
  }
}
int main(int argc, char** argv) {
  m = atoi(argv[1]); K = atoi(argv[2]);
  for (int i = 3; i < argc; i++) { string a = argv[i]; if (a == "two") TWO = true; if (a == "ex") EX = true; }
  TI = new TreeIndex(m); int nt = TI->par.size(); buildPerms();
  vector<Task> tasks; { Stats dummy; int A[MX], B[MX]; UF uf; uf.init(); int stop = max(1, m - 4); rec(m - 1, 0, 0, A, B, uf, dummy, &tasks, stop); }
  int nth = omp_get_max_threads(); vector<Stats> St(nth);
  for (auto& s : St) { s.hist.assign(nt, vector<long long>(m, 0)); s.t1.assign(nt, 0); s.t1rep.assign(nt, 0); }
  #pragma omp parallel for schedule(dynamic, 1)
  for (size_t i = 0; i < tasks.size(); i++) {
    Stats& S = St[omp_get_thread_num()]; Task t = tasks[i]; UF uf; uf.init();
    for (int e = 0; e < t.ne; e++) uf.unite(t.A[e], t.B[e]);
    rec(t.d, t.ne, t.miss, t.A, t.B, uf, S, nullptr, -1);
  }
  Stats T; T.hist.assign(nt, vector<long long>(m, 0)); T.t1.assign(nt, 0); T.t1rep.assign(nt, 0);
  for (auto& s : St) { for (int t = 0; t < nt; t++) { for (int d = 0; d < m; d++) T.hist[t][d] += s.hist[t][d]; T.t1[t] += s.t1[t]; T.t1rep[t] += s.t1rep[t]; }
    for (int d = 0; d < MX; d++) { T.trapX[d] += s.trapX[d]; T.trapH[d] += s.trapH[d]; T.trapF[d] += s.trapF[d]; T.trapXH[d] += s.trapXH[d]; T.trapAll[d] += s.trapAll[d]; T.strictXH[d] += s.strictXH[d]; T.cnt[d] += s.cnt[d]; }
    T.rep1X += s.rep1X; T.rep1H += s.rep1H; T.rep1F += s.rep1F; T.rep1XH += s.rep1XH; T.rep1any += s.rep1any; T.no1 += s.no1; T.rep2 += s.rep2; T.no2 += s.no2; }
  long long tot = 0; for (int d = 0; d <= min(K, m - 1); d++) tot += T.cnt[d];
  printf("m=%d K=%d trees=%d lines(defect<=K)=%lld\n", m, K, nt, tot);
  for (int d = 0; d <= min(K, m - 1); d++) if (T.cnt[d])
    printf(" defect %d: lines %lld | no better neighbour: swap %lld, shift %lld, flip %lld, swap+shift %lld, all %lld | all swap+shift neighbours worse %lld\n",
      d, T.cnt[d], T.trapX[d], T.trapH[d], T.trapF[d], T.trapXH[d], T.trapAll[d], T.strictXH[d]);
  if (K >= 1) {
    printf(" defect-1 lines repaired by one move: swap %lld, shift %lld, flip %lld, swap/shift %lld, any %lld; not by one move %lld\n", T.rep1X, T.rep1H, T.rep1F, T.rep1XH, T.rep1any, T.no1);
    if (TWO) printf(" of those: repaired by two swap/shift moves %lld, not %lld\n", T.rep2, T.no2);
    double worst = 2; int wt = -1; for (int t = 0; t < nt; t++) if (T.t1[t]) { double f = (double)T.t1rep[t] / T.t1[t]; if (f < worst) { worst = f; wt = t; } }
    if (wt >= 0) { printf(" lowest per-tree share of defect-1 lines repaired in one move: %.3f (tree parents", worst); for (int v : TI->par[wt]) printf(" %d", v); printf(")\n"); }
    long long mn0 = 1LL << 60, mn1 = 1LL << 60; for (int t = 0; t < nt; t++) { mn0 = min(mn0, T.hist[t][0]); mn1 = min(mn1, T.hist[t][1]); }
    printf(" per tree: fewest graceful lines %lld, fewest defect-1 lines %lld\n", mn0, mn1);
  }
}
