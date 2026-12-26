// Finder of alpha-labellings with some nodes on given places. A helper only: check.py tests every answer from the definition.
// in:  n p1..p(n-1) k v1 t1 .. vk tk   (p_i < i parent of i; t = place on the own side)      out: n places | NONE (search ended) | LIMIT
// Method: for every edge sum S = 0,1,2,... in turn choose the edge that has it. Restarts with growing limits; every second try is turned
// inside out (place -> depth). An edge can be chosen anywhere, joined to what is placed or not.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
struct Finder {
  int n; vector<vector<int>> g; vector<int> side, place; vector<vector<int>> who; vector<char> used; long long left; mt19937 r{7};
  bool set(int v, int p, vector<int>& sums) {
    place[v] = p; who[side[v]][p] = v; bool ok = true;
    for (int u : g[v]) if (place[u] >= 0) { int s = place[u] + p; if (used[s]) ok = false; else { used[s] = 1; sums.push_back(s); } }
    return ok; }
  void unset(int v, vector<int>& sums) { for (int s : sums) used[s] = 0; who[side[v]][place[v]] = -1; place[v] = -1; }
  int go(int S) {                                             // 1 found, 0 none, -1 limit
    while (S < n - 1 && used[S]) S++;
    if (S == n - 1) return 1;
    if (--left < 0) return -1;
    vector<array<int, 4>> one, two;
    for (int i = 0; i < (int)who[0].size() && i <= S; i++) { int j = S - i; if (j >= (int)who[1].size()) continue;
      int u = who[0][i], v = who[1][j];
      if (u >= 0 && v >= 0) continue;
      if (u >= 0) { for (int x : g[u]) if (place[x] < 0) one.push_back({x, j, -1, 0}); }
      else if (v >= 0) { for (int x : g[v]) if (place[x] < 0) one.push_back({x, i, -1, 0}); }
      else for (int x = 0; x < n; x++) if (!side[x] && place[x] < 0) for (int y : g[x]) if (place[y] < 0) two.push_back({x, i, y, j}); }
    shuffle(one.begin(), one.end(), r); shuffle(two.begin(), two.end(), r); one.insert(one.end(), two.begin(), two.end());
    for (auto& c : one) { vector<int> a, b; int res = 0; bool ok = set(c[0], c[1], a);
      if (ok && c[2] >= 0) { ok = set(c[2], c[3], b); if (ok) res = go(S); unset(c[2], b); if (res == 1) set(c[2], c[3], b); }
      else if (ok) res = go(S);
      if (res == 1) return 1;
      unset(c[0], a); if (res < 0) return -1; }
    return 0; }
};
int main(int argc, char** argv) {
  long long base = argc > 1 ? atoll(argv[1]) : 3000; int tries = argc > 2 ? atoi(argv[2]) : 60; int n;
  while (scanf("%d", &n) == 1) {
    Finder F; F.n = n; F.g.resize(n); F.side.assign(n, 0); vector<int> size{1, 0};
    for (int i = 1; i < n; i++) { int p; if (scanf("%d", &p) != 1) return 1; F.g[i].push_back(p); F.g[p].push_back(i); F.side[i] = 1 - F.side[p]; size[F.side[i]]++; }
    int k; if (scanf("%d", &k) != 1) return 1; vector<array<int, 2>> q(k); for (auto& a : q) if (scanf("%d %d", &a[0], &a[1]) != 2) return 1;
    int res = -1; bool turned = false;
    for (int t = 0; t < tries && res < 0; t++) { turned = t & 1; F.place.assign(n, -1); F.who = {vector<int>(size[0], -1), vector<int>(size[1], -1)}; F.used.assign(2 * n, 0);
      bool ok = true; vector<int> s;
      for (auto& a : q) { int p = turned ? size[F.side[a[0]]] - 1 - a[1] : a[1];
        if (p < 0 || p >= size[F.side[a[0]]] || F.who[F.side[a[0]]][p] >= 0 || !F.set(a[0], p, s)) { ok = false; break; } }
      F.left = base * (1 + t); res = ok ? F.go(0) : 0; }
    if (res == 1) { for (int v = 0; v < n; v++) printf("%d ", turned ? size[F.side[v]] - 1 - F.place[v] : F.place[v]); puts(""); }
    else puts(res ? "LIMIT" : "NONE");
    fflush(stdout); } }
