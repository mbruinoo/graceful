// dexh.cpp : plain exhaustive D-build search, written independently of dfind/lfind to confirm
// "exhausted-none" verdicts.  No IC2, no branch-class dedupe, no hashing: the state is the full
// placement (length -> low end) plus the full map label -> T vertex, memoised exactly as a string.
// Move D from the definition: points at gaps g1 <= g2 (new labels X = g1, Y = g2 + 1), old label z moves
// to z + [z >= g1] + [z >= g2]; new edges t1-X, t2-Y with t1, t2 old; new images = unused T-neighbours of
// the images of t1, t2 (all of them).  The new placement must have lengths exactly 1..m+2.
// Usage: ./dexh < trees.  Output "<tag> n=.. verdict=FOUND|NONE states=.. time=.."
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> adj;
unordered_set<string> seen; long long states;
struct S { int m; vector<int> lo; vector<int> mp; };   // lo[d] for d = 1..m, mp[label]
string enc(const S &s) { string k; for (int d = 1; d <= s.m; d++) k += char(s.lo[d] & 255), k += char(s.lo[d] >> 8);
    for (int x = 0; x <= s.m; x++) k += char(s.mp[x] & 255), k += char(s.mp[x] >> 8); return k; }
bool rec(const S &s) {
    if (s.m == n - 1) return true;
    string k = enc(s); if (!seen.insert(k).second) return false; states++;
    int m = s.m;
    vector<char> usedv(n, 0); for (int x = 0; x <= m; x++) usedv[s.mp[x]] = 1;
    vector<int> deg(m + 1, 0); for (int d = 1; d <= m; d++) { deg[s.lo[d]]++; deg[s.lo[d] + d]++; }
    for (int g1 = 0; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1; g2++) {
        auto P = [&](int z) { return z + (z >= g1) + (z >= g2); };
        vector<int> cnt(m + 3, 0); bool ok = true;
        for (int d = 1; d <= m && ok; d++) { int L = P(s.lo[d] + d) - P(s.lo[d]); if (cnt[L]++) ok = false; }
        if (!ok) continue;
        vector<int> miss; for (int v = 1; v <= m + 2; v++) if (!cnt[v]) miss.push_back(v);
        if (miss.size() != 2) continue;
        int X = g1, Y = g2 + 1;
        for (int t1 = 0; t1 <= m; t1++) for (int t2 = 0; t2 <= m; t2++) {
            int l1 = abs(P(t1) - X), l2 = abs(P(t2) - Y);
            if (!((l1 == miss[0] && l2 == miss[1]) || (l1 == miss[1] && l2 == miss[0]))) continue;
            int U1 = s.mp[t1], U2 = s.mp[t2];
            for (int w1 : adj[U1]) { if (usedv[w1]) continue;
                for (int w2 : adj[U2]) { if (usedv[w2] || w2 == w1) continue;
                    S y; y.m = m + 2; y.lo.assign(m + 3, -1); y.mp.assign(m + 3, -1);
                    for (int z = 0; z <= m; z++) y.mp[P(z)] = s.mp[z];
                    y.mp[X] = w1; y.mp[Y] = w2;
                    for (int d = 1; d <= m; d++) { int a = P(s.lo[d]), b = P(s.lo[d] + d); y.lo[b - a] = a; }
                    y.lo[l1] = min(P(t1), X); y.lo[l2] = min(P(t2), Y);
                    if (rec(y)) return true;
                } }
        }
    }
    return false;
}
int main() {
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; adj.assign(n, {});
        for (auto [a, b] : E) { adj[a].push_back(b); adj[b].push_back(a); }
        auto t0 = chrono::steady_clock::now(); seen.clear(); states = 0; bool found = false;
        if (n % 2 == 0) {
            for (auto [a, b] : E) for (int o = 0; o < 2 && !found; o++) { S s; s.m = 1; s.lo = {-1, 0}; s.mp = {o ? b : a, o ? a : b}; found = rec(s); }
        } else {
            for (int c = 0; c < n && !found; c++) for (int u : adj[c]) for (int w : adj[c]) if (u != w && !found) {
                S s; s.m = 2; s.lo = {-1, 1, 0}; s.mp = {u, w, c}; found = rec(s); }
        }
        printf("%s n=%d verdict=%s states=%lld time=%.1f\n", tag.c_str(), n, found ? "FOUND" : "NONE", states,
               chrono::duration<double>(chrono::steady_clock::now() - t0).count());
        fflush(stdout);
    }
}
