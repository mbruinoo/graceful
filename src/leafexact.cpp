// Exact: can a graceful line be reached from the start line by moving at most K dots?
// Input: m (dots), m-1 edges "a b", then m start slots. Tries every set of k dots that contains an end
// of a repeated bracket (otherwise the repeat survives) and every rearrangement of their slots.
// Only sets that can create the wall-to-wall bracket are tried (see main); that loses nothing.
// Output: the least k that works with one such line's moved dots, or "more than K".  usage: leafexact K < instance
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
int m, K; vector<vector<int>> adj; vector<int> s0, s, cnt, stamp; int stampv = 0;
vector<int> idx; vector<char> in;
bool tryset(int k) {
    // edges touching the set, each once
    static vector<pair<int,int>> ed; ed.clear();
    for (int i = 0; i < k; i++) { int a = idx[i]; for (int w : adj[a]) if (!in[w] || a < w) ed.push_back({a, w}); }
    for (auto& e : ed) cnt[abs(s0[e.first] - s0[e.second])]--;
    bool clean = true; for (int a = 0; a < m && clean; a++) for (int w : adj[a]) if (a < w && !in[a] && !in[w] && cnt[abs(s0[a] - s0[w])] > 1) { clean = false; break; }
    bool found = false;
    if (clean) {
        vector<int> sl(k); for (int i = 0; i < k; i++) sl[i] = s0[idx[i]];
        sort(sl.begin(), sl.end());
        do {
            bool der = true; for (int i = 0; i < k && der; i++) if (sl[i] == s0[idx[i]]) der = false;
            if (!der) continue;
            for (int i = 0; i < k; i++) s[idx[i]] = sl[i];
            stampv++; bool good = true;
            for (auto& e : ed) { int d = abs(s[e.first] - s[e.second]); if (cnt[d] || stamp[d] == stampv) { good = false; break; } stamp[d] = stampv; }
            if (good) { found = true; break; }
        } while (next_permutation(sl.begin(), sl.end()));
        if (!found) for (int i = 0; i < k; i++) s[idx[i]] = s0[idx[i]];
    }
    for (auto& e : ed) cnt[abs(s0[e.first] - s0[e.second])]++;
    return found;
}
// Sets are built from forced dots plus free choices from a pool (dots in increasing order, no repeats).
vector<int> pool;
bool rec(int k, int pos, int from) {
    if (pos == k) return tryset(k);
    for (int i = from; i <= (int)pool.size() - (k - pos); i++) { int a = pool[i]; idx[pos] = a; in[a] = 1; bool r = rec(k, pos + 1, i + 1); in[a] = 0; if (r) return true; }
    return false;
}
bool with(int k, vector<int> forced, int banned) {
    if ((int)forced.size() > k) return false;
    pool.clear(); for (int a = 0; a < m; a++) if (a != banned && find(forced.begin(), forced.end(), a) == forced.end()) pool.push_back(a);
    for (size_t i = 0; i < forced.size(); i++) { idx[i] = forced[i]; in[forced[i]] = 1; }
    bool r = rec(k, forced.size(), 0);
    for (int a : forced) in[a] = 0;
    return r;
}
int main(int argc, char** argv) {
    K = atoi(argv[1]); if (scanf("%d", &m) != 1) return 1;
    adj.resize(m); s0.resize(m); cnt.assign(m, 0); stamp.assign(m, 0); in.assign(m, 0);
    for (int i = 0; i < m - 1; i++) { int a, b; if (scanf("%d %d", &a, &b) != 2) return 1; adj[a].push_back(b); adj[b].push_back(a); }
    for (int& x : s0) if (scanf("%d", &x) != 1) return 1;
    s = s0; int rep = 0;
    for (int a = 0; a < m; a++) for (int w : adj[a]) if (a < w) if (cnt[abs(s0[a] - s0[w])]++) rep++;
    if (!rep) { printf("0\n"); return 0; }
    for (int k = 2; k <= K; k++) {
        idx.assign(k, 0);
        // The finished line needs a bracket from slot 0 to the new end slot. The leaf (dot m-1) starts on the end
        // slot, so either the leaf moves, or it stays and its parent comes to slot 0 (parent and the dot on slot 0 move).
        int leaf = m - 1, par = adj[leaf][0], zero = 0; for (int a = 0; a < m; a++) if (s0[a] == 0) zero = a;
        if (with(k, {leaf}, -1) || (par != zero && with(k, {par, zero}, leaf))) { printf("%d  moved dots:", k); for (int i = 0; i < k; i++) printf(" %d(%d->%d)", idx[i], s0[idx[i]], s[idx[i]]); printf("\n"); return 0; }
    }
    printf("more than %d\n", K);
}
