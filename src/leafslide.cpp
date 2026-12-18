// Leaf repair in bracket notation. A graceful line of m dots is a vector q: bracket k (k = 1..m-1) starts at slot
// q[k] and joins slots q[k] and q[k]+k. Input: m, then m-1 edges of the target tree, then q[1..m-1].
// Finds the fewest brackets that must slide so that the brackets form a tree of the target's shape (any dot may
// play any role). Output: that number and the slides, or "more than J".   usage: leafslide J < instance
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
typedef uint64_t u64;
int m; vector<int> q, deg, hist, want, chosen, newpos; int mism = 0; u64 target;
u64 canon(const vector<vector<int>>& adj) {            // 0 if not a tree; else a shape fingerprint
    vector<int> d(m), layer, par(m, -1); int left = m;
    for (int v = 0; v < m; v++) { d[v] = adj[v].size(); if (d[v] == 0) return 0; if (d[v] == 1) layer.push_back(v); }
    vector<int> order; vector<char> gone(m, 0);
    while (left > 2) { if (layer.empty()) return 0; vector<int> nx; for (int v : layer) { gone[v] = 1; left--; order.push_back(v); for (int w : adj[v]) if (!gone[w] && --d[w] == 1) nx.push_back(w); } layer = nx; }
    vector<int> cen; for (int v = 0; v < m; v++) if (!gone[v]) cen.push_back(v);
    if ((int)cen.size() != left || (left == 2 && find(adj[cen[0]].begin(), adj[cen[0]].end(), cen[1]) == adj[cen[0]].end())) return 0;
    if ((int)order.size() != m - left) return 0;
    vector<u64> h(m, 0); vector<vector<u64>> kids(m);
    auto fin = [&](int v) { sort(kids[v].begin(), kids[v].end()); u64 x = 0x9E3779B97F4A7C15ULL; for (u64 c : kids[v]) x = (x ^ c) * 0xBF58476D1CE4E5B9ULL + 0x94D049BB133111EBULL; x ^= x >> 29; return x | 1; };
    vector<char> done(m, 0);
    for (int v : order) { h[v] = fin(v); done[v] = 1; int p = -1; for (int w : adj[v]) if (!done[w]) { if (p >= 0) return 0; p = w; } if (p < 0) return 0; kids[p].push_back(h[v]); }
    if (left == 1) return fin(cen[0]);
    u64 a = fin(cen[0]), b = fin(cen[1]); if (a > b) swap(a, b); return (a * 0x100000001B3ULL) ^ (b + 0x632BE59BD9B4E019ULL) | 1;
}
void bump(int v, int by) { int o = deg[v]; if (hist[o] == want[o]) mism++; hist[o]--; if (hist[o] == want[o]) mism--; deg[v] += by; int n = deg[v]; if (hist[n] == want[n]) mism++; hist[n]++; if (hist[n] == want[n]) mism--; }
bool test() {
    if (mism) return false;
    vector<vector<int>> adj(m); for (int k = 1; k < m; k++) { adj[q[k]].push_back(q[k] + k); adj[q[k] + k].push_back(q[k]); }
    return canon(adj) == target;
}
bool rec(int j, int pos, int from) {
    if (pos == j) return test();
    for (int k = from; k <= m - 1 - (j - pos) + 1 && k < m; k++) {
        int old = q[k]; bump(old, -1); bump(old + k, -1);
        for (int p = 0; p + k < m; p++) if (p != old) {
            q[k] = p; bump(p, 1); bump(p + k, 1); chosen[pos] = k; newpos[pos] = p;
            bool r = rec(j, pos + 1, k + 1);
            bump(p, -1); bump(p + k, -1);
            if (r) { q[k] = old; bump(old, 1); bump(old + k, 1); return true; }
        }
        q[k] = old; bump(old, 1); bump(old + k, 1);
    }
    return false;
}
int main(int argc, char** argv) {
    int J = atoi(argv[1]); if (scanf("%d", &m) != 1) return 1;
    vector<vector<int>> T(m); for (int i = 0; i < m - 1; i++) { int a, b; if (scanf("%d %d", &a, &b) != 2) return 1; T[a].push_back(b); T[b].push_back(a); }
    q.assign(m, 0); for (int k = 1; k < m; k++) if (scanf("%d", &q[k]) != 1) return 1;
    target = canon(T); want.assign(m + 1, 0); for (int v = 0; v < m; v++) want[T[v].size()]++;
    deg.assign(m, 0); hist.assign(m + 1, 0); hist[0] = m; for (int d = 0; d <= m; d++) if (hist[d] != want[d]) mism++;
    for (int k = 1; k < m; k++) { bump(q[k], 1); bump(q[k] + k, 1); }
    chosen.assign(J + 1, 0); newpos.assign(J + 1, 0);
    for (int j = 0; j <= J; j++) if (rec(j, 0, 1)) { printf("%d  slides:", j); for (int i = 0; i < j; i++) printf(" bracket %d: %d->%d", chosen[i], q[chosen[i]], newpos[i]); printf("\n"); return 0; }
    printf("more than %d\n", J);
}
