// For every buildable placement: W = vertices having a removable leaf as neighbour. Does W (resp. W + {0,m})
// lie on one path of the tree?  (Steiner subtree of the set has max degree <= 2.)
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
static inline int dig(u64 x, int d) { return (x >> (4 * (d - 1))) & 15; }
static inline u64 setd(u64 x, int d, int v) { x &= ~(15ULL << (4 * (d - 1))); return x | ((u64)v << (4 * (d - 1))); }
template <class F> void insertions(u64 x, int m, F f) {
    int lo[20], hi[20];
    for (int d = 1; d <= m; d++) { lo[d] = dig(x, d); hi[d] = lo[d] + d; }
    for (int g = 0; g <= m + 1; g++) {
        int k = 0, mn = 99;
        for (int d = 1; d <= m; d++) if (lo[d] <= g - 1 && hi[d] >= g) { k++; mn = min(mn, d); }
        int r = m + 1 - k; if (k > 0 && mn != r) continue;
        for (int side = 0; side < 2; side++) {
            int t = side ? g + r - 1 : g - r; if (t < 0 || t > m) continue;
            u64 y = 0;
            for (int d = 1; d <= m; d++) { int L = d >= r ? d + 1 : d; int a = lo[d] >= g ? lo[d] + 1 : lo[d]; y = setd(y, L, a); }
            int tn = t >= g ? t + 1 : t; y = setd(y, r, min(tn, g)); f(y, g, r, t);
        }
    }
}
bool onpath(int n, vector<int> *adj, vector<bool> S) {
    // prune leaves not in S repeatedly; remaining subtree: check max degree <= 2
    vector<int> deg(n); vector<bool> gone(n); for (int v = 0; v < n; v++) deg[v] = adj[v].size();
    bool ch = true; int cnt = 0; for (int v = 0; v < n; v++) cnt += S[v]; if (cnt <= 2) return true;
    while (ch) { ch = false; for (int v = 0; v < n; v++) if (!gone[v] && !S[v] && deg[v] <= 1) { gone[v] = 1; ch = true; for (int w : adj[v]) if (!gone[w]) deg[w]--; } }
    for (int v = 0; v < n; v++) if (!gone[v] && deg[v] > 2) return false;
    return true;
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); vector<u64> cur = {0};
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1; long a1 = 0, a2 = 0; u64 ex = 0;
        for (u64 x : cur) {
            vector<int> adj[20]; int deg[20] = {0};
            for (int d = 1; d <= m; d++) { int a = dig(x, d); adj[a].push_back(a + d); adj[a + d].push_back(a); deg[a]++; deg[a + d]++; }
            vector<bool> W(n), W2(n);
            for (int d = 1; d <= m; d++) for (int e = 0; e < 2; e++) {
                int v = dig(x, d) + e * d; if (deg[v] != 1) continue; bool ok = true;
                for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((dig(x, f) < v && v < dig(x, f) + f) == (f > d));
                if (ok) W[dig(x, d) + (1 - e) * d] = 1;
            }
            W2 = W; W2[0] = W2[m] = 1;
            a1 += onpath(n, adj, W); bool b = onpath(n, adj, W2); a2 += b; if (!b && !ex) ex = x;
        }
        printf("n=%d buildable %zu: W on a path %ld, W+{0,m} on a path %ld", n, cur.size(), a1, a2);
        if (ex) { printf("  first exception:"); for (int d = 1; d <= m; d++) printf(" %d-%d", dig(ex, d), dig(ex, d) + d); }
        printf("\n"); fflush(stdout);
        if (n == NMAX) break;
        unordered_set<u64> nxt; for (u64 x : cur) insertions(x, m, [&](u64 y, int, int, int) { nxt.insert(y); });
        cur.assign(nxt.begin(), nxt.end());
    }
}
