// Exhaustive search for a top block at offset m with n_1 leaves, n_2 legs of length 2, ..., n_L legs of length L.
// A top block: legs hung at the centre 0, labels exactly m+1..m+N, edge lengths exactly m+1..m+N,
// lengths strictly decreasing outward along every leg.
// Method: deal the lengths from m+N down to m+1. A length v either opens a leg (first label v, needs label v free)
// or extends an open leg from its tip by +-v to a free label. Unopened legs of equal length are interchangeable.
// Prune: free labels above v can only be reached by extensions; there must be at most as many as extensions left.
// Usage: dfs m n1 n2 ... nL [nodecap]   (nodecap given as last arg with a leading 'c', e.g. c100000000)
// Prints  SAT <block>  |  UNSAT  |  LIMIT, then the node count.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
using namespace std;
int m, N, K; vector<int> tgt, cur, tip; vector<vector<int>> lab; vector<char> used;
long long nodes = 0, cap = 4000000000LL; bool hitcap = false;
int extLeft;     // extensions still to do
int freeAbove;   // free labels strictly above current v (maintained incrementally)
bool go(int v) {
    if (++nodes > cap) { hitcap = true; return false; }
    if (v == m) return true;  // counts force completion
    // free labels above v-1 after this step: label v itself becomes 'above' once we pass v
    // options
    // 1. open a leg/leaf with first label v
    if (!used[v]) {
        int lastT = -1;
        for (int i = 0; i < K; i++) if (cur[i] == 0 && tgt[i] != lastT) {
            lastT = tgt[i];
            used[v] = 1; cur[i] = 1; tip[i] = v; lab[i].push_back(v); extLeft -= 0;
            // freeAbove unchanged (label v used)
            if (freeAbove <= extLeft && go(v - 1)) return true;
            lab[i].pop_back(); cur[i] = 0; used[v] = 0;
            if (hitcap) return false;
        }
    }
    // 2. extend
    for (int i = 0; i < K; i++) if (cur[i] > 0 && cur[i] < tgt[i]) {
        for (int s = -1; s <= 1; s += 2) {
            int y = tip[i] + s * v; if (y < m + 1 || y > m + N || used[y]) continue;
            int old = tip[i]; used[y] = 1; tip[i] = y; cur[i]++; lab[i].push_back(y); extLeft--;
            int fa = freeAbove - (y > v ? 1 : 0) + (!used[v] ? 1 : 0);
            int sv = freeAbove; freeAbove = fa;
            if (freeAbove <= extLeft && go(v - 1)) return true;
            freeAbove = sv;
            lab[i].pop_back(); cur[i]--; tip[i] = old; used[y] = 0; extLeft++;
            if (hitcap) return false;
        }
    }
    return false;
}
int main(int c, char** argv) {
    m = atoi(argv[1]);
    for (int i = 2; i < c; i++) {
        if (argv[i][0] == 'c') { cap = atoll(argv[i] + 1); continue; }
        int cnt = atoi(argv[i]); int len = i - 1;
        for (int j = 0; j < cnt; j++) { tgt.push_back(len); N += len; }
    }
    // order legs: longer first (so that interchangeability check by tgt works, tgt sorted)
    for (size_t a = 0; a < tgt.size(); a++) for (size_t b = a + 1; b < tgt.size(); b++) if (tgt[b] > tgt[a]) swap(tgt[a], tgt[b]);
    K = tgt.size(); cur.assign(K, 0); tip.assign(K, 0); lab.assign(K, {}); used.assign(m + N + 2, 0);
    extLeft = N - K; freeAbove = 0;
    bool ok = (K > 0) && go(m + N);
    if (ok) { printf("SAT"); for (auto& l : lab) { printf(" ("); for (size_t j = 0; j < l.size(); j++) printf(j ? ",%d" : "%d", l[j]); printf(")"); } printf("\n"); }
    else printf(hitcap ? "LIMIT\n" : "UNSAT\n");
    printf("nodes %lld\n", nodes);
}
