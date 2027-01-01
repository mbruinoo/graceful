// spread.cpp: numberings of the nodes with 0..n-1 (each once), sorted by how many different lengths they give.
// For every tree and every k: N_k(T) = numberings with at least k different lengths.  Is the path lowest?
// Input as pathmin.cpp, path FIRST.  Build: g++ -O2 -std=c++17 -o spread spread.cpp ;  ./spread < trees
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main() {
    int n, trees = 0, N = 0; vector<ll> P; vector<ll> low; vector<int> below; double Pm = 0, Mm = 1e18, Px = 0, Mx = 1e18, Pe = 0, Me = 0;
    while (cin >> n) {
        N = n; vector<int> par(n, -1); for (int i = 1; i < n; i++) cin >> par[i];
        vector<ll> h(n, 0); int v[16], used = 0, cnt[16] = {0}, dist = 0; ll eq = 0;
        function<void(int)> rec = [&](int i) {
            if (i == n) { h[dist]++; return; }
            for (int x = 0; x < n; x++) {
                if (used >> x & 1) continue;
                used |= 1 << x; v[i] = x; int l = 0;
                if (i) { l = abs(x - v[par[i]]); if (!cnt[l]++) dist++; }
                rec(i + 1);
                if (i) { if (!--cnt[l]) dist--; }
                used ^= 1 << x;
            }
        };
        rec(0);
        for (int k = n - 2; k >= 0; k--) h[k] += h[k + 1];
        if (!trees) { P = h; low = h; below.assign(n, 0); }
        else for (int k = 1; k < n; k++) { if (h[k] < P[k]) below[k]++; low[k] = min(low[k], h[k]); }
        trees++;
    }
    printf("n=%d trees %d | k: trees with fewer numberings of >=k lengths than the path (lowest/path)\n ", N, trees);
    for (int k = 1; k < N; k++) printf(" k=%d: %d (%.3f)", k, below[k], P[k] ? (double)low[k] / P[k] : 0);
    printf("\n");
}
