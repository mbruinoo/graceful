// Depth-first version of spiderbuild.cpp: is there ONE route from a single edge to the spider S(a,b,c) by inserting
// pieces (pendant paths of 1..PMAX new vertices, new cells anywhere), every intermediate labelling graceful and a
// sub-spider of the target?  Stops at the first route; exhaustive (visited set) when there is none.
// usage: spiderdfs a b c PMAX [node limit]     prints  YES / NO / LIMIT  and the number of states visited
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<int,int>> EL;
int A[3], PMAX, N; long long LIMIT = 4000000, visitedCount = 0; bool hitLimit = false;
unordered_set<string> seen;
static string key(EL e, int n) {
    auto enc = [&](EL x) { for (auto &p : x) if (p.first > p.second) swap(p.first, p.second); sort(x.begin(), x.end());
        string s; for (auto &p : x) { s += (char)p.first; s += (char)p.second; } return s; };
    EL m = e; for (auto &p : m) { p.first = n - 1 - p.first; p.second = n - 1 - p.second; }
    string s1 = enc(e), s2 = enc(m); return min(s1, s2);
}
static bool fits(const EL &e, int n) {
    vector<vector<int>> adj(n); for (auto &p : e) { adj[p.first].push_back(p.second); adj[p.second].push_back(p.first); }
    int c = -1; for (int v = 0; v < n; v++) { if (adj[v].size() > 3) return false; if (adj[v].size() == 3) { if (c >= 0) return false; c = v; } }
    if (c < 0) return n - 1 <= A[1] + A[2];
    int L[3], i = 0; for (int w : adj[c]) { int len = 1, prev = c, cur = w; while (adj[cur].size() == 2) { int nx = adj[cur][0] == prev ? adj[cur][1] : adj[cur][0]; prev = cur; cur = nx; len++; } L[i++] = len; }
    sort(L, L + 3); return L[0] <= A[0] && L[1] <= A[1] && L[2] <= A[2];
}
static void succ(const EL &e, int n, int add, vector<EL> &out) {
    int M = n + add; vector<int> cells(add);
    function<void(int,int)> rec = [&](int i, int from) {
        if (i < add) { for (int c = from; c < M; c++) { cells[i] = c; rec(i + 1, c + 1); } return; }
        vector<int> mp(n); { int j = 0, lab = 0; for (int v = 0; v < n; v++) { while (j < add && cells[j] == lab) { j++; lab++; } mp[v] = lab++; } }
        vector<char> used(M, 0); EL f; f.reserve(M - 1);
        for (auto &p : e) { int x = mp[p.first], y = mp[p.second], d = abs(x - y); if (used[d]) return; used[d] = 1; f.push_back({x, y}); }
        vector<int> perm = cells;
        do {
            bool ok = true; vector<int> ds; for (int j = 0; j + 1 < add && ok; j++) { int d = abs(perm[j] - perm[j + 1]); if (used[d] || find(ds.begin(), ds.end(), d) != ds.end()) ok = false; ds.push_back(d); }
            if (!ok) continue;
            int miss = -1, cnt = 0; for (int d = 1; d < M; d++) if (!used[d] && find(ds.begin(), ds.end(), d) == ds.end()) { miss = d; cnt++; }
            if (cnt != 1) continue;
            for (int sgn = -1; sgn <= 1; sgn += 2) { int vl = perm[0] + sgn * miss; if (vl < 0 || vl >= M) continue;
                if (find(cells.begin(), cells.end(), vl) != cells.end()) continue;
                EL g = f; g.push_back({vl, perm[0]}); for (int j = 0; j + 1 < add; j++) g.push_back({perm[j], perm[j + 1]});
                if (fits(g, M)) out.push_back(g); }
        } while (next_permutation(perm.begin(), perm.end()));
    };
    rec(0, 0);
}
bool dfs(const EL &e, int n) {
    if (n == N) return true;
    if (++visitedCount > LIMIT) { hitLimit = true; return false; }
    for (int add = min(PMAX, N - n); add >= 1; add--) { vector<EL> out; succ(e, n, add, out);
        for (auto &g : out) { string k = key(g, n + add); if (!seen.insert(k).second) continue; if (dfs(g, n + add)) return true; if (hitLimit) return false; } }
    return false;
}
int main(int argc, char **argv) {
    A[0] = atoi(argv[1]); A[1] = atoi(argv[2]); A[2] = atoi(argv[3]); sort(A, A + 3); PMAX = atoi(argv[4]); if (argc > 5) LIMIT = atoll(argv[5]);
    N = A[0] + A[1] + A[2] + 1; EL e = {{0, 1}}; bool r = dfs(e, 2);
    printf("S(%d,%d,%d) n=%d pieces<=%d: %s  (states visited %lld)\n", A[0], A[1], A[2], N, PMAX, r ? "YES" : (hitLimit ? "LIMIT" : "NO"), visitedCount);
}
