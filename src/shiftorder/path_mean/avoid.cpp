// avoid.cpp: for every tree (format of pathmin.cpp: n then parents of 1..n-1) and every d = 1..n-1, the number of
// numberings 0..n-1 (each once) in which NO edge has length d.  Exact: the slots are read along d-step paths, state (used nodes, last node).
// Build: g++ -O2 -std=c++17 -o avoid avoid.cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main() {
    int n;
    while (cin >> n) {
        vector<int> adj(n, 0);
        for (int i = 1; i < n; i++) { int p; cin >> p; adj[i] |= 1 << p; adj[p] |= 1 << i; }
        int F = (1 << n) - 1;
        for (int d = 1; d < n; d++) {
            vector<char> end(n + 1, 0); int c = 0; end[0] = 1;
            for (int r = 0; r < d; r++) { for (int x = r; x < n; x += d) c++; end[c] = 1; }
            vector<ll> f((size_t)(F + 1) * n, 0), g(F + 1, 0); g[0] = 1;
            for (int S = 0; S <= F; S++) {
                int k = __builtin_popcount(S);
                if (end[k]) {
                    if (S) { ll t = 0; for (int v = 0; v < n; v++) t += f[(size_t)S * n + v]; g[S] = t; }
                    if (g[S]) for (int R = F & ~S; R; R &= R - 1) { int w = __builtin_ctz(R); f[(size_t)(S | 1 << w) * n + w] += g[S]; }
                } else for (int M = S; M; M &= M - 1) {
                    int v = __builtin_ctz(M); ll t = f[(size_t)S * n + v]; if (!t) continue;
                    for (int R = F & ~S & ~adj[v]; R; R &= R - 1) { int w = __builtin_ctz(R); f[(size_t)(S | 1 << w) * n + w] += t; }
                }
            }
            printf("%lld ", g[F]);
        }
        puts("");
    }
}
