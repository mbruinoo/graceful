// For each tree (parent list per line) the histogram of the set of edge lengths over all n! numberings.
#include <cstdio>
#include <vector>
int n, par[16], val[16];
std::vector<long long> H;
void go(int i, unsigned used, unsigned len) {
  if (i == n) { H[len]++; return; }
  unsigned free = ~used & ((1u << n) - 1);
  while (free) {
    int v = __builtin_ctz(free); free &= free - 1; val[i] = v;
    int d = v - val[par[i]]; if (d < 0) d = -d;
    go(i + 1, used | 1u << v, len | 1u << (d - 1));
  }
}
int main() {
  while (scanf("%d", &n) == 1) {
    for (int i = 1; i < n; i++) if (scanf("%d", &par[i]) != 1) return 1;
    H.assign(1u << (n - 1), 0);
    for (int v = 0; v < n; v++) { val[0] = v; go(1, 1u << v, 0); }
    for (long long h : H) printf("%lld ", h);
    printf("\n"); fflush(stdout);
  }
}
