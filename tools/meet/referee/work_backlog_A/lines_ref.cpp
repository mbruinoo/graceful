// lines_ref N: items 4 and 5. Every line (places for both classes, sums 0..n-2 once each, a tree) on 2..N nodes: balance identity, and Lemma 6 for every allowed k on both sides.
#include <cstdio>
#include <cstdlib>
long L, bal, l6, l62, bad; int n, a, b, deg[2][32], par[32], ea[32], eb[32];
int fnd(int* p, int x) { while (p[x] != x) x = p[x]; return x; }
void test() { L++; int S = 0; for (int c = 0; c < 2; c++) { int f = c ? b : a; for (int i = 0; i < f; i++) S += (deg[c][i] - 1) * (2 * i - f + 1); } if (S) bal++;
  for (int c = 0; c < 2; c++) { int f = c ? b : a; for (int k = 0; k < f; k++) { if (k && deg[c][k - 1] != 1) break; l6++; l62 += k > 1; for (int s = 0; s <= k; s++) { bool ok = false; for (int e = 0; e < n - 1; e++) ok |= (c ? eb[e] : ea[e]) == s && (c ? ea[e] : eb[e]) == 0; if (!ok) { bad++; break; } } } } }
void go(int s, int* p) { if (s == n - 1) { test(); return; } for (int i = 0; i < a && i <= s; i++) { int j = s - i; if (j >= b) continue; int x = fnd(p, i), y = fnd(p, a + j); if (x == y) continue; int q[32]; for (int z = 0; z < n; z++) q[z] = p[z]; q[x] = y; deg[0][i]++; deg[1][j]++; ea[s] = i; eb[s] = j; go(s + 1, q); deg[0][i]--; deg[1][j]--; } }
int main(int c, char** v) { for (n = 2; n <= atoi(v[1]); n++) { L = bal = l6 = l62 = bad = 0; for (a = 1; a < n; a++) { b = n - a; int p[32]; for (int i = 0; i < n; i++) p[i] = i; go(0, p); } printf("n=%d lines %ld, balance broken %ld; Lemma 6 tests %ld (k>1: %ld), broken %ld\n", n, L, bal, l6, l62, bad); fflush(stdout); } }
