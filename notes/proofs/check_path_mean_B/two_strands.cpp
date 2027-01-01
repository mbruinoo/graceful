// two_strands a b < forests: for every typed forest on a+b-2 nodes, p on a strand of a places and q on one of b places:
// weighted number of plus against minus placements. Reports the least ratio. (notes/proofs/path_mean_B.md, section 7)
#include <bits/stdc++.h>
using namespace std;
int main(int c, char** v) {
  int A = atoi(v[1]), B = atoi(v[2]), m = A + B - 2, E; long cnt = 0, bad = 0, bp = 0, bm = 1;
  while (scanf("%d", &E) == 1) {
    vector<int> t(m), adj(m, 0); for (auto& z : t) if (scanf("%d", &z) != 1) return 1;
    for (int i = 0, a, b; i < E; i++) { if (scanf("%d%d", &a, &b) != 2) return 1; adj[a] |= 1 << b; adj[b] |= 1 << a; }
    long plus = 0, minus = 0;
    for (int p = 0; p < A; p++) for (int q = 0; q < B; q++) {
      vector<int> s(A + B + 3, -1); int P = p + 1, R = A + 2 + q; vector<int> slot;
      for (int i = 0; i < A; i++) if (i != p) slot.push_back(i + 1);
      for (int i = 0; i < B; i++) if (i != q) slot.push_back(A + 2 + i);
      auto ty = [&](int i) { return s[i] < 0 ? 0 : t[s[i]]; };
      function<void(int, int)> go = [&](int k, int used) {
        if (k == m) {
          int a = ty(P - 1), b = ty(P + 1), g = ty(R - 1), h = ty(R + 1);
          int f = -((a == 1 || b == 1) - (g == 1 || h == 1)) * ((a == 2 || b == 2) - (g == 2 || h == 2)); if (!f) return;
          auto has = [](int l, int r, int w) { return l == w || r == w || l == 5 || r == 5; };
          int w = (!has(a, b, 3) && !has(g, h, 4)) + (!has(a, b, 4) && !has(g, h, 3));
          (f > 0 ? plus : minus) += w; return;
        }
        int& x = s[slot[k]]; int pr = s[slot[k] - 1];
        for (int z = 0; z < m; z++) if (!(used >> z & 1) && !(pr >= 0 && (adj[pr] >> z & 1))) { x = z; go(k + 1, used | 1 << z); }
        x = -1;
      };
      go(0, 0);
    }
    cnt++; if (plus < minus) bad++;
    if (minus && (!bp || plus * bm < bp * minus)) bp = plus, bm = minus;
  }
  long g = __gcd(bp, bm);
  printf("strands %d and %d: %ld typed forests, plus < minus in %ld; least plus/minus = %ld/%ld (2m/(m+2) = %.4f, here %.4f)\n", A, B, cnt, bad, bp / g, bm / g, 2.0 * m / (m + 2), double(bp) / bm);
}
