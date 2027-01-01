// budget.cpp: all graceful labellings of each tree (format of pathmin.cpp) by plain search; prints N, then the average and the largest value of
// E = 1/2 * sum over nodes of (degree-2)(2x-(n-1))^2 ; also checks sum over edges of (x+y-(n-1))^2 = n(n-1)/2 + E each time.
// Build: g++ -O2 -std=c++17 -o budget budget.cpp
#include <bits/stdc++.h>
using namespace std;
int n, adj[32], at[32], dg[32], lab[32]; double N, S, X;
bool has(int l) { for (int s = 0; s + l < n; s++) if (adj[at[s]] >> at[s + l] & 1) return true; return false; }
void rec(int k, int used) {
    if (k == n) {
        for (int i = n / 2 + 1; i < n; i++) if (!has(n - i)) return;
        int e = 0, q = 0; for (int s = 0; s < n; s++) { e += (dg[at[s]] - 2) * (2 * s - n + 1) * (2 * s - n + 1); for (int t = s + 1; t < n; t++) if (adj[at[s]] >> at[t] & 1) q += (s + t - n + 1) * (s + t - n + 1); }
        if (2 * q != n * (n - 1) + e) { puts("IDENTITY FAILS"); exit(1); }
        N++; S += e / 2.0; X = max(X, e / 2.0); return;
    }
    int s = k & 1 ? n - 1 - k / 2 : k / 2;
    for (int v = 0; v < n; v++) if (!(used >> v & 1)) { at[s] = v; if ((k & 1) && !has(n - 1 - k / 2)) continue; rec(k + 1, used | 1 << v); }
}
int main() { while (cin >> n) { for (int i = 0; i < n; i++) adj[i] = dg[i] = 0; for (int i = 1; i < n; i++) { int p; cin >> p; adj[i] |= 1 << p; adj[p] |= 1 << i; dg[i]++; dg[p]++; }
    N = S = 0; X = -1e9; rec(0, 0); printf("%.0f %.4f %.1f\n", N, S / N, X); } }
