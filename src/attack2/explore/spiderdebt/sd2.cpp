// Least max birth debt over growth placements of the spider with k legs of length 2.
// Labels 0..m, m = 2k.  Birth debt of a new bracket = used labels strictly between its feet.
// State: used mask, open-mid mask (mids whose tip is not yet placed), centre label (NOC if not yet).
// Usage: ./sd k [D]          -> least D (or test D only), prints one optimal build
//        CENTRE=c ./sd k     -> restrict to placements with the centre at label c
//        ALL=1 ./sd k D      -> print, for every centre label c, whether debt <= D is possible
// Build: g++ -O2 -o sd sd.cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
const int NOC = 63;
int k, m, D, fixC = -1; int conly=0, tonly=0;
struct Key { u64 a, b; bool operator==(const Key& o) const { return a == o.a && b == o.b; } };
struct KH { size_t operator()(const Key& x) const { return x.a * 1000003ULL ^ (x.b + 0x9e3779b97f4a7c15ULL + (x.a << 6)); } };
unordered_set<Key, KH> failed;
u64 used, openm; int centre, legsLeft; // legsLeft = legs with mid unlabelled
vector<array<int,3>> path; // (parentLabel, childLabel, type 0=centre-mid,1=mid-tip,2=mid-centre)
long long nodes;
static inline int between(int a, int b) { if (a > b) swap(a, b); if (b - a < 2) return 0; u64 msk = ((1ULL << (b - a - 1)) - 1) << (a + 1); return __builtin_popcountll(used & msk); }
bool dfs(int L) {
  if (L == 0) return true;
  Key K{used | ((u64)centre << 58), openm};
  if (failed.count(K)) return false;
  nodes++;
  // centre unlabelled: the single open mid must reach the centre
  if (centre == NOC) {
    int x = __builtin_ctzll(openm);
    for (int s = -1; s <= 1; s += 2) { int y = x + s * L; if (y < 0 || y > m || (used >> y & 1)) continue;
      if (fixC >= 0 && y != fixC) continue;
      if (between(x, y) > D) continue;
      used |= 1ULL << y; centre = y; openm = 0; path.push_back({x, y, 2});
      if (dfs(L - 1)) return true;
      path.pop_back(); used &= ~(1ULL << y); centre = NOC; openm = 1ULL << x; }
  } else {
    if (legsLeft > 0) for (int s = -1; s <= 1; s += 2) { int y = centre + s * L; if (y < 0 || y > m || (used >> y & 1)) continue;
      if (!tonly && between(centre, y) > D) continue;
      used |= 1ULL << y; openm |= 1ULL << y; legsLeft--; path.push_back({centre, y, 0});
      if (dfs(L - 1)) return true;
      path.pop_back(); used &= ~(1ULL << y); openm &= ~(1ULL << y); legsLeft++; }
    for (u64 o = openm; o; o &= o - 1) { int x = __builtin_ctzll(o);
      for (int s = -1; s <= 1; s += 2) { int y = x + s * L; if (y < 0 || y > m || (used >> y & 1)) continue;
        if (!conly && between(x, y) > D) continue;
        used |= 1ULL << y; openm &= ~(1ULL << x); path.push_back({x, y, 1});
        if (dfs(L - 1)) return true;
        path.pop_back(); used &= ~(1ULL << y); openm |= 1ULL << x; } }
  }
  failed.insert(K);
  return false;
}
bool solve(int d) {
  D = d; failed.clear(); nodes = 0;
  // first bracket {0,m}. By complement symmetry: (a) centre at 0, mid at m, or centre at m if fixC==m;
  // (b) mid at 0, tip at m (centre later); (c) tip at 0, mid at m.
  // With fixC we must try both orientations explicitly.
  vector<int> opts;
  // option codes: 0: centre@0 mid@m ; 1: centre@m mid@0 ; 2: mid@0 tip@m ; 3: mid@m tip@0
  if (fixC < 0) opts = {0, 2}; else opts = {0, 1, 2, 3};
  for (int o : opts) {
    path.clear(); used = 1ULL | (1ULL << m);
    if (o == 0) { if (fixC >= 0 && fixC != 0) continue; centre = 0; openm = 1ULL << m; legsLeft = k - 1; path.push_back({0, m, 0}); }
    if (o == 1) { if (fixC != m) continue; centre = m; openm = 1ULL; legsLeft = k - 1; path.push_back({m, 0, 0}); }
    if (o == 2) { centre = NOC; openm = 1ULL; legsLeft = k - 1; path.push_back({0, m, 1}); }
    if (o == 3) { centre = NOC; openm = 1ULL << m; legsLeft = k - 1; path.push_back({m, 0, 1}); }
    if (dfs(m - 1)) return true;
  }
  return false;
}
int main(int argc, char** argv) {
  k = atoi(argv[1]); m = 2 * k;
  if (getenv("CONLY")) conly=1; if (getenv("TONLY")) tonly=1;
  if (getenv("CENTRE")) fixC = atoi(getenv("CENTRE"));
  if (getenv("ALL")) { int d = atoi(argv[2]);
    printf("k=%d D=%d centre labels allowing debt<=D:", k, d);
    for (int c = 0; c <= m; c++) { fixC = c; if (solve(d)) printf(" %d", c); fflush(stdout); }
    printf("\n"); return 0; }
  int d = argc > 2 ? atoi(argv[2]) : 0;
  bool only = argc > 2;
  while (!solve(d)) { if (only) { printf("k=%d D=%d impossible (nodes %lld)\n", k, d, nodes); return 0; } d++; }
  printf("k=%d m=%d mindebt=%d floor(k/3)=%d nodes=%lld\n", k, m, d, k / 3, nodes);
  printf("build:");
  for (auto& p : path) printf(" %s%d-%d", p[2] == 1 ? "t" : (p[2] == 2 ? "C" : "c"), p[0], p[1]);
  printf("\n");
}
