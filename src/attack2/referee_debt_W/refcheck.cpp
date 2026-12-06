// Referee W: enumerate ALL growth placements of the spider S(2^k) (k legs of length 2)
// by label-level DFS (each build = one edge set, counted once), and test every
// intermediate statement of the spiderdebt lower-bound argument with the build's own D.
#include <bits/stdc++.h>
using namespace std;
int k, m;
long long builds = 0;
map<string, long long> fails;
map<string, long long> tight; // count of builds where a bound is attained
int par[64], chl[64];          // step L: parent label, child label (L=m: first bracket)
bool usedL[64];
int deg[64];
vector<int> adjv[64];
void fail(const string& s) { fails[s]++; }
int unusedBelow(const vector<char>& u, int z) { int c = 0; for (int i = 0; i < z; i++) if (!u[i]) c++; return c; }
int unusedAbove(const vector<char>& u, int z) { int c = 0; for (int i = z + 1; i <= m; i++) if (!u[i]) c++; return c; }
void analyse() {
  // spider shape check
  int c = -1, nd2 = 0, nd1 = 0;
  for (int v = 0; v <= m; v++) { if (deg[v] == k) c = v; else if (deg[v] == 2) nd2++; else if (deg[v] == 1) nd1++; }
  if (c < 0 || nd2 != k || nd1 != k) return;
  for (int x : adjv[c]) if (deg[x] != 2) return;
  builds++;
  // used-set snapshots: after step L (L=m..1)
  vector<vector<char>> after(m + 2, vector<char>(m + 1, 0));
  vector<char> u(m + 1, 0);
  int D = 0; vector<int> bd(m + 1, 0);
  for (int L = m; L >= 1; L--) {
    int a = min(par[L], chl[L]), b = max(par[L], chl[L]);
    int d = 0; for (int z = a + 1; z < b; z++) if (u[z]) d++;
    bd[L] = d; D = max(D, d);
    u[par[L]] = 1; u[chl[L]] = 1; after[L] = u;
  }
  // S0: unused count after step L is L-1
  for (int L = m; L >= 1; L--) { int cnt = 0; for (int z = 0; z <= m; z++) if (!after[L][z]) cnt++; if (cnt != L - 1) fail("S0 unused=L-1"); }
  // S1: unused outside closed bracket after step L <= D (== birth debt)
  for (int L = m; L >= 1; L--) { int a = min(par[L], chl[L]), b = max(par[L], chl[L]); int o = 0;
    for (int z = 0; z <= m; z++) if (!after[L][z] && (z < a || z > b)) o++; if (o > D) fail("S1"); if (o != bd[L]) fail("S1 eq birthdebt"); }
  // S2: for non-first brackets, p parent, y child: from then on far side of p and beyond y <= D
  for (int L = m - 1; L >= 1; L--) { int p = par[L], y = chl[L];
    for (int t = L; t >= 1; t--) {
      if (y > p) { if (unusedBelow(after[t], p) > D) fail("S2 far side of parent"); if (unusedAbove(after[t], y) > D) fail("S2 beyond child"); }
      else { if (unusedAbove(after[t], p) > D) fail("S2 far side of parent"); if (unusedBelow(after[t], y) > D) fail("S2 beyond child"); } } }
  // S3: centre parent in both directions -> min <= 2D+1
  vector<int> cp; for (int L = m - 1; L >= 1; L--) if (par[L] == c) cp.push_back(L);
  for (int L1 : cp) for (int L2 : cp) if ((chl[L1] > c) && (chl[L2] < c)) if (min(L1, L2) > 2 * D + 1) fail("S3");
  // S4
  if ((int)cp.size() < k - 1) fail("S4 centre parent >= k-1");
  int sgn = 0; for (int L : cp) if (L >= 2 * D + 2) { int s = chl[L] > c ? 1 : -1; if (sgn && s != sgn) fail("S3 dir"); sgn = s; }
  if (!sgn) sgn = 1;
  auto R = [&](int x) { return sgn * (x - c); };
  vector<int> A; for (int L : cp) if (L >= 2 * D + 2) A.push_back(L);
  if ((int)A.size() < k - 2 * D - 2) fail("S4 |A|");
  if ((int)A.size() == k - 2 * D - 2) tight["|A|=k-2D-2"]++;
  // tip step for each mid
  map<int, int> tipstep; for (int L = m - 1; L >= 1; L--) if (par[L] != c && deg[chl[L]] == 1) tipstep[par[L]] = L;
  struct E { int L, ell, r; };
  vector<E> Ap;
  for (int L : A) { int x = chl[L];
    if (!tipstep.count(x)) { fail("S4 tip bracket of mid not with mid as parent"); continue; }
    int ell = tipstep[x]; if (ell >= L) fail("S4 ell<L");
    for (int t = L; t >= 1; t--) if ((sgn > 0 ? unusedAbove(after[t], x) : unusedBelow(after[t], x)) > D) fail("S4 right(x)<=D");
    int tip = chl[ell];
    if (R(tip) > R(x)) { if (ell > 2 * D + 1) fail("S5 tip right"); }
    else if (ell >= 2 * D + 2) { int r = R(tip); if (r != L - ell || r <= 0) fail("S5 r=L-ell>0"); Ap.push_back({L, ell, r}); } }
  int n = Ap.size(); if (!A.empty()) tight["A nonempty"]++; if (n > 0) tight["A' nonempty"]++; if (n >= 2) tight["n>=2"]++; if (k - 4*D - 3 > 0) tight["k-4D-3>0 (step5 bound nonvacuous)"]++;
  if (n < k - 4 * D - 3) fail("S5 n");
  { set<int> sr, sl; for (auto& e : Ap) { sr.insert(e.r); sl.insert(e.ell); } if ((int)sr.size() != n || (int)sl.size() != n) fail("S5 distinct"); }
  set<int> Aset(A.begin(), A.end());
  vector<pair<int, int>> S; long long sums = 0;
  for (auto& e : Ap) { int s = min(e.r, e.ell);
    int cnt = 0; for (int z : A) if (e.L - s < z && z < e.L) cnt++;
    // direct: each such mid is used at step ell and strictly inside {c+r, c+L}
    for (int z : A) if (e.L - s < z && z < e.L) { int lab = chl[z]; if (!after[e.ell + 1][lab]) fail("S6 mid not used"); if (!(R(lab) > e.r && R(lab) < e.L)) fail("S6 mid not inside"); }
    if (cnt > D) fail("S6 (P)"); if (cnt == D) tight["(P) attained"]++;
    S.push_back({e.L, s}); sums += s; }
  for (int tau = -1; tau <= m + 1; tau++) { int cnt = 0; for (auto& p : S) if (p.first - p.second < tau && tau < p.first) cnt++; if (cnt > D + 1) fail("S7"); }
  for (auto& p : S) if (p.first - p.second <= 0 || p.first >= m) fail("S8 interval in (0,2k)");
  if (sums - n > (long long)(D + 1) * (2 * k - 1)) fail("S8 sum(s-1)");
  { vector<int> ss; for (auto& p : S) ss.push_back(p.second); sort(ss.begin(), ss.end()); for (int x = 0; x <= m; x++) { int c2 = 0; for (int s : ss) if (s <= x) c2++; if (c2 > 2 * x) fail("S8 2x"); } }
  if (4 * sums < (long long)n * n) fail("S8 sum s >= n^2/4");
  if (n * n / 4.0 - n > (D + 1) * (2 * k - 1)) fail("S8 n^2/4-n");
  if (k > 4 * D + 3 + sqrt(8.0 * k * (D + 2)) + 1e-9) fail("final");
  if (k > 4 * D + 5 + sqrt(4.0 * (D + 1) * (2 * k - 1) + 4) + 1e-9) fail("final sharp");
  tight["D=" + to_string(D)]++;
}
// shape pruning: <=1 vertex of degree >=3, non-centre degree <=2, a degree-2 vertex adjacent to two deg>=2... keep simple + final check
bool okShape() {
  int big = -1, nb = 0; for (int v = 0; v <= m; v++) if (deg[v] >= 3) { nb++; big = v; } if (nb > 1) return false;
  if (big >= 0 && deg[big] > k) return false;
  // every vertex of degree 2 that is not adjacent to big: its neighbours must be ... allow; check no path of 3 edges avoiding a deg>=3 hub: leaf-mid-mid patterns
  for (int v = 0; v <= m; v++) if (usedL[v] && deg[v] == 2 && big >= 0 && v != big) { bool adjBig = false; for (int w : adjv[v]) if (w == big) adjBig = true; if (!adjBig) return false; }
  return true;
}
void rec(int L) {
  if (L == 0) { analyse(); return; }
  for (int p = 0; p <= m; p++) if (usedL[p]) for (int y : {p - L, p + L}) if (y >= 0 && y <= m && !usedL[y]) {
    usedL[y] = 1; deg[p]++; deg[y]++; adjv[p].push_back(y); adjv[y].push_back(p); par[L] = p; chl[L] = y;
    if (okShape()) rec(L - 1);
    usedL[y] = 0; deg[p]--; deg[y]--; adjv[p].pop_back(); adjv[y].pop_back(); }
}
int main(int argc, char** argv) {
  k = atoi(argv[1]); m = 2 * k;
  usedL[0] = usedL[m] = 1; deg[0] = deg[m] = 1; adjv[0].push_back(m); adjv[m].push_back(0); par[m] = 0; chl[m] = m;
  rec(m - 1);
  printf("k=%d builds=%lld\n", k, builds);
  for (auto& f : fails) printf("  FAIL %s: %lld\n", f.first.c_str(), f.second);
  if (fails.empty()) printf("  no failures\n");
  for (auto& t : tight) printf("  %s: %lld\n", t.first.c_str(), t.second);
}
