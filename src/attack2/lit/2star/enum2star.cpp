// Spiders with k legs of length 2 (the "2-star" of Nowakowski--Whitehead 2001), centre at label 0, labels 0..2k.
// Enumerates EVERY graceful labelling with the centre at 0, up to permuting the legs, and tests each one with two
// generic checks written straight from the definitions (not from the simplified conditions v<u, v<2u):
//   OGL    : every vertex is a local max or a local min (Cahit's ordered / solid graceful; NW's "ogl" with f(r)=1)
//   GROWTH : edges taken longest first, each one after the first meets the vertices already used in exactly one vertex
//            (README section 1/8; with the centre at 0 this is a "deal", README section 13)
// Prints, for each k:  all centre-0 graceful | OGL | growth (deals) | OGL and growth | OGL not growth | growth not OGL
// Usage: enum2star kmax            (full enumeration, k = 1..kmax)
//        enum2star kmax ogl        (only labellings with every leg zigzag, much faster; still tests both properties)
#include <bits/stdc++.h>
using namespace std;
int k, m; vector<int> I, O; int U[32], V[32]; bool usedO[64], usedLen[64]; bool OGLONLY = false;
long long cAll, cOgl, cGrow, cBoth, cOglNotGrow, cGrowNotOgl;

bool isOGL() {                       // vertices: 0 = centre, 1..k inner, k+1..2k outer
  vector<int> lab(2 * k + 1); lab[0] = 0;
  for (int i = 0; i < k; i++) { lab[1 + i] = U[i]; lab[k + 1 + i] = V[i]; }
  vector<vector<int>> adj(2 * k + 1);
  for (int i = 0; i < k; i++) { adj[0].push_back(1 + i); adj[1 + i].push_back(0); adj[1 + i].push_back(k + 1 + i); adj[k + 1 + i].push_back(1 + i); }
  for (int x = 0; x <= 2 * k; x++) { bool allUp = true, allDown = true;
    for (int y : adj[x]) { if (lab[y] < lab[x]) allUp = false; if (lab[y] > lab[x]) allDown = false; }
    if (!allUp && !allDown) return false; }
  return true; }

bool isGrowth() {
  vector<array<int, 3>> e;  // length, endpoint labels
  for (int i = 0; i < k; i++) { e.push_back({U[i], 0, U[i]}); e.push_back({abs(U[i] - V[i]), U[i], V[i]}); }
  sort(e.rbegin(), e.rend());
  vector<bool> in(m + 1, false); in[e[0][1]] = in[e[0][2]] = true;
  for (size_t j = 1; j < e.size(); j++) { int a = in[e[j][1]], b = in[e[j][2]]; if (a + b != 1) return false; in[e[j][1]] = in[e[j][2]] = true; }
  return true; }

void record() {
  // sanity: labels 0..m once, lengths 1..m once
  vector<int> L(m + 1, 0), E(m + 1, 0); L[0]++;
  for (int i = 0; i < k; i++) { L[U[i]]++; L[V[i]]++; E[U[i]]++; E[abs(U[i] - V[i])]++; }
  for (int x = 0; x <= m; x++) if (L[x] != 1 || (x > 0 && E[x] != 1)) { fprintf(stderr, "bad labelling\n"); exit(1); }
  bool o = isOGL(), g = isGrowth();
  cAll++; cOgl += o; cGrow += g; cBoth += (o && g); cOglNotGrow += (o && !g); cGrowNotOgl += (g && !o); }

void dfs(int i) {                    // assign an outer label to the i-th inner label (inner labels sorted: no leg symmetry left)
  if (i == k) { record(); return; }
  int u = I[i];
  for (int v : O) { if (usedO[v]) continue; if (OGLONLY && v > u) continue; int d = abs(u - v); if (d == 0 || d > m) continue;
    // inner lengths are exactly the inner labels I, so the outer lengths must be exactly O
    if (find(O.begin(), O.end(), d) == O.end() || usedLen[d]) continue;
    usedO[v] = usedLen[d] = true; U[i] = u; V[i] = v; dfs(i + 1); usedO[v] = usedLen[d] = false; } }

int main(int argc, char** argv) {
  int kmax = atoi(argv[1]); OGLONLY = (argc > 2 && string(argv[2]) == "ogl");
  printf("%s\n k  all-centre0-graceful  OGL  growth(deal)  OGL&growth  OGL-not-growth  growth-not-OGL\n", OGLONLY ? "(zigzag legs only)" : "(full enumeration)");
  for (k = 1; k <= kmax; k++) {
    m = 2 * k; cAll = cOgl = cGrow = cBoth = cOglNotGrow = cGrowNotOgl = 0;
    for (int mask = 0; mask < (1 << m); mask++) { if (__builtin_popcount(mask) != k) continue;
      I.clear(); O.clear(); for (int x = 1; x <= m; x++) ((mask >> (x - 1)) & 1 ? I : O).push_back(x);
      if (!(mask >> (m - 1) & 1)) continue;   // label m must be inner: the length-m edge has to be {0,m}
      memset(usedO, 0, sizeof usedO); memset(usedLen, 0, sizeof usedLen); dfs(0); }
    printf("%2d  %10lld  %8lld  %8lld  %8lld  %6lld  %8lld\n", k, cAll, cOgl, cGrow, cBoth, cOglNotGrow, cGrowNotOgl); fflush(stdout); } }
