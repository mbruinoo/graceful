// Coarse scan: does a plain swap search finish on the families that look worst, at n = 2k..20k?
// g++ -O2 -o scan_small scan_small.cpp && ./scan_small      (expected before the first run: always)
#include <bits/stdc++.h>
using namespace std;
static bool search(const vector<int>& par, int k, bool sums, mt19937& g) {
  int n = par.size();
  vector<vector<int>> adj(n); vector<int> col(n, 0), x(n), tn(k), tl(k), have(k, 0);
  for (int v = 1; v < n; v++) { adj[v].push_back(par[v]); adj[par[v]].push_back(v); col[v] = 1 - col[par[v]]; }
  for (int v = 0; v < n; v++) tn[v % k]++;
  if (sums) { tl = tn; tl[0]--; } else for (int l = 1; l < n; l++) tl[l % k]++;
  { int v = 0; for (int a = 0; a < k; a++) for (int j = 0; j < tn[a]; j++) x[v++] = a; }
  auto val = [&](int a, int b) { if (sums) return (x[a] + x[b]) % k; int d = col[a] ? x[b] - x[a] : x[a] - x[b]; return (d + k) % k; };
  for (int restart = 0; restart < 4; restart++) {
    shuffle(x.begin(), x.end(), g);
    fill(have.begin(), have.end(), 0);
    for (int v = 1; v < n; v++) have[val(v, par[v])]++;
    long cost = 0; for (int l = 0; l < k; l++) cost += labs(have[l] - tl[l]);
    for (long it = 0; it < 3000000 && cost; it++) {
      int a = g() % n, b = g() % n;
      if (x[a] == x[b]) continue;
      long before = cost;
      auto edges = [&](int sign) {
        for (int w : adj[a]) { int l = val(a, w); cost -= labs(have[l] - tl[l]); have[l] += sign; cost += labs(have[l] - tl[l]); }
        for (int w : adj[b]) if (w != a) { int l = val(b, w); cost -= labs(have[l] - tl[l]); have[l] += sign; cost += labs(have[l] - tl[l]); }
      };
      edges(-1); swap(x[a], x[b]); edges(+1);
      if (cost > before && !(cost <= before + 2 && g() % 2000 == 0)) { edges(-1); swap(x[a], x[b]); edges(+1); }
    }
    if (!cost) return true;
  }
  return false;
}
static vector<int> make(int family, int n, int k, mt19937& g) {
  vector<int> par{0};
  auto add = [&](int p) { par.push_back(p); return (int)par.size() - 1; };
  if (family == 0) {                     // a path with bunches of sizes 1, 2, 3, ... (all different)
    int v = 0;
    for (int s = 1; (int)par.size() < n; s++) { for (int j = 0; j < s && (int)par.size() < n; j++) add(v); if ((int)par.size() < n) v = add(v); }
  } else if (family == 1) {              // a star of bunches of all different sizes
    for (int s = 1; (int)par.size() < n; s++) { int v = add(0); for (int j = 0; j < s && (int)par.size() < n; j++) add(v); }
  } else if (family == 2) {              // bunches of k - 1 leaves along a path
    int v = 0;
    while ((int)par.size() < n) { for (int j = 0; j < k - 1 && (int)par.size() < n; j++) add(v); if ((int)par.size() < n) v = add(v); }
  } else {                               // broom: a path of about k nodes, the rest at its end
    int v = 0; for (int j = 1; j < min(k, n / 2); j++) v = add(v);
    while ((int)par.size() < n) add(v);
  }
  return par;
}
int main() {
  const char* name[] = {"sizes 1,2,3.. on a path", "sizes 1,2,3.. on a star", "k-1 on a path", "broom"};
  mt19937 g(1); time_t t0 = time(0);
  for (int k : {16, 32, 64, 101}) for (int c : {2, 3, 5, 10, 20}) {
    int done = 0, tried = 0; string bad;
    for (int f = 0; f < 4; f++) for (int sums = 0; sums < 2; sums++) {
      if (time(0) - t0 > 165) { printf("out of time\n"); return 0; }
      auto par = make(f, c * k, k, g); tried++;
      if (search(par, k, sums, g)) done++; else bad += string(" [") + name[f] + (sums ? ", sums]" : ", differences]");
    }
    printf("k=%3d n=%5d: %d of %d finish%s\n", k, c * k, done, tried, bad.c_str()); fflush(stdout);
  }
}
