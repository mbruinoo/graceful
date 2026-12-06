// Least D such that a tree has a growth placement in which every bracket is born with debt <= D
// (debt at birth = number of unused labels outside the new bracket, right after it is placed
//  = README Lemma 10's j + b = number of used labels strictly between the two feet).
// Debts never grow after birth, so this is also the least possible maximum debt over the whole build.
// Exhaustive search per tree with a table of failed states.
// Usage: ./mindebt n [Dmax] [part parts [Dstart]]   (trees from src/treegen.h)   prints histogram, and every tree with D >= 2.
// With Dstart > 0 the search starts at D = Dstart, so the histogram entry Dstart means "D <= Dstart".
// Environment LIMIT=N: give up on a (tree, D) after N search nodes and print it as undecided.
// Build: g++ -O2 -o mindebt mindebt.cpp
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std;
typedef unsigned long long u64;
int n, m, D;
vector<int> adj[64];
int lab[64];           // label+1, 0 = unlabelled
u64 usedm;
unordered_set<string> failed;
map<pair<int,int>, int> shapeId;   // (u,w) -> id of the rooted shape of w's side when the edge u-w is cut
string shapeOf(int w, int u) { vector<string> c; for (int x : adj[w]) if (x != u) c.push_back(shapeOf(x, w)); sort(c.begin(), c.end()); string r = "("; for (auto& t : c) r += t; return r + ")"; }
void computeShapes() { shapeId.clear(); map<string,int> ids; for (int u = 0; u < n; u++) for (int w : adj[u]) { string sh = shapeOf(w, u); if (!ids.count(sh)) { int k = ids.size(); ids[sh] = k; } shapeId[{u, w}] = ids[sh]; } }
long long nodes, nodeLimit = 0; bool hitLimit = false;

string key() { string s(n, 0); for (int i = 0; i < n; i++) s[i] = (char)lab[i]; return s; }

bool dfs(int k) { // k = number of unused labels = length of the next bracket
  if (k == 0) return true;
  string K = key();
  if (failed.count(K)) return false;
  nodes++;
  if (nodeLimit && nodes > nodeLimit) { hitLimit = true; return false; }
  for (int u = 0; u < n; u++) if (lab[u]) {
    int y = lab[u] - 1;
    for (int s = -1; s <= 1; s += 2) {
      int x = y + s * k;
      if (x < 0 || x > m || (usedm >> x & 1)) continue;
      // debt at birth: unused (after placing x) outside (min,max)
      int lo = min(x, y), hi = max(x, y);
      u64 un = ~(usedm | (1ull << x)) & ((m == 63) ? ~0ull : ((1ull << (m + 1)) - 1));
      u64 inside = (hi - lo - 1 > 0) ? (((1ull << (hi - lo - 1)) - 1) << (lo + 1)) : 0;
      int debt = __builtin_popcountll(un & ~inside);
      if (debt > D) continue;
      vector<int> tried;   // unlabelled children of u with the same shape are interchangeable
      for (int w : adj[u]) if (!lab[w]) {
        int sid = shapeId[{u, w}];
        if (find(tried.begin(), tried.end(), sid) != tried.end()) continue;
        tried.push_back(sid);
        lab[w] = x + 1; usedm |= 1ull << x;
        bool ok = dfs(k - 1);
        lab[w] = 0; usedm &= ~(1ull << x);
        if (ok) return true;
      }
    }
  }
  if (failed.size() > 30000000) failed.clear();   // memory cap
  failed.insert(K);
  return false;
}

int solveD(int d) {
  computeShapes();
  D = d; nodes = 0; hitLimit = false;
  failed.clear();
  for (int r = 0; r < n; r++) for (int s : adj[r]) if (r < s) {
    memset(lab, 0, sizeof lab);
    lab[r] = 1; lab[s] = m + 1; usedm = 1ull | (1ull << m);
    if (dfs(m - 1)) return 1;
    if (hitLimit) return -1;
  }
  return 0;
}

int main(int argc, char** argv) {
  n = atoi(argv[1]); m = n - 1;
  int Dmax = argc > 2 ? atoi(argv[2]) : 6;
  int part = argc > 4 ? atoi(argv[3]) : 0, parts = argc > 4 ? atoi(argv[4]) : 1;
  int Dstart = argc > 5 ? atoi(argv[5]) : 0;
  if (getenv("LIMIT")) nodeLimit = atoll(getenv("LIMIT"));   // per (tree, D); histogram entry 15 = undecided
  TreeGen g(n); vector<int> par(n); long long hist[16] = {0}, idx = -1;
  bool fromStdin = getenv("STDIN") != nullptr;   // STDIN=1: read trees as lines "u v u v ..." with edge i = (par, i+1)
  while (true) {
    if (fromStdin) {
      vector<int> e(2 * (n - 1));
      for (auto& x : e) if (scanf("%d", &x) != 1) goto done;
      for (int i = 0; i < n; i++) adj[i].clear();
      for (int i = 0; i < n - 1; i++) { adj[e[2*i]].push_back(e[2*i+1]); adj[e[2*i+1]].push_back(e[2*i]); par[e[2*i+1]] = e[2*i]; }
    } else {
      if (!g.next()) break;
      idx++; if (idx % parts != part) continue;
      g.parents(par);
      for (int i = 0; i < n; i++) adj[i].clear();
      for (int i = 1; i < n; i++) { adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
    }
    int d = Dstart, r = 0; while (d <= Dmax && (r = solveD(d)) == 0) d++;
    if (r < 0) { printf("? D=%d undecided (node limit) :", d); for (int i = 1; i < n; i++) printf(" %d %d", par[i], i); printf("\n"); fflush(stdout); hist[15]++; continue; }
    hist[d]++;
    if (d >= 2 && d > Dstart) { printf("%d :", d); for (int i = 1; i < n; i++) printf(" %d %d", par[i], i); printf("\n"); fflush(stdout); }
  }
  done:
  fprintf(stderr, "n=%d min max-debt histogram:", n);
  for (int d = 0; d < 16; d++) if (hist[d]) fprintf(stderr, " %d:%lld", d, hist[d]);
  fprintf(stderr, "\n");
}
