// Exact: can a graceful line be reached from the start line by moving at most K dots?
// Input: m (dots), m-1 edges "a b", then m start slots. Tries every set of k dots that contains an end
// of a repeated bracket (otherwise the repeat survives) and every rearrangement of their slots.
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
bool rec(int k, int pos, int from) {
    if (pos == k) return tryset(k);
    for (int a = from; a <= m - (k - pos); a++) { idx[pos] = a; in[a] = 1; bool r = rec(k, pos + 1, a + 1); in[a] = 0; if (r) return true; }
    return false;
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
        if (rec(k, 0, 0)) { printf("%d  moved dots:", k); for (int i = 0; i < k; i++) printf(" %d(%d->%d)", idx[i], s0[idx[i]], s[idx[i]]); printf("\n"); return 0; }
    }
    printf("more than %d\n", K);
}
