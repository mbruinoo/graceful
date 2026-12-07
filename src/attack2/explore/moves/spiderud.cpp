// Up-and-down version (see main): additions AND removals.  Derived from spiderdfs.cpp: is there ONE route from a single edge to the spider S(a,b,c) by inserting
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

// removals: delete the last 'add' vertices of a leg end (a pendant path of 'add' vertices), close up the cells
static void pred(const EL &e, int n, int add, vector<EL> &out) {
    vector<vector<int>> adj(n); for (auto &p : e) { adj[p.first].push_back(p.second); adj[p.second].push_back(p.first); }
    for (int v = 0; v < n; v++) if (adj[v].size() == 1) {
        vector<int> del = {v}; int prev = v, cur = adj[v][0]; bool ok = true;
        while ((int)del.size() < add) { if (adj[cur].size() != 2) { ok = false; break; } del.push_back(cur); int nx = adj[cur][0] == prev ? adj[cur][1] : adj[cur][0]; prev = cur; cur = nx; }
        if (!ok || n - add < 2) continue;
        int M = n - add; vector<int> mp(n, -1); { int lab = 0; for (int x = 0; x < n; x++) if (find(del.begin(), del.end(), x) == del.end()) mp[x] = lab++; }
        vector<char> used(M, 0); EL f; bool g = true;
        for (auto &p : e) { if (mp[p.first] < 0 || mp[p.second] < 0) continue; int d = abs(mp[p.first] - mp[p.second]); if (used[d]) { g = false; break; } used[d] = 1; f.push_back({mp[p.first], mp[p.second]}); }
        if (g && (int)f.size() == M - 1 && fits(f, M)) out.push_back(f);
    }
}
static bool isTarget(const EL &e, int n, int T[3]) {
    if (n != T[0] + T[1] + T[2] + 1) return false; int save[3] = {A[0], A[1], A[2]}; A[0] = T[0]; A[1] = T[1]; A[2] = T[2]; bool r = fits(e, n); A[0] = save[0]; A[1] = save[1]; A[2] = save[2];
    if (!r) return false;
    vector<int> deg(n, 0); for (auto &p : e) { deg[p.first]++; deg[p.second]++; } int c3 = 0; for (int d : deg) if (d == 3) c3++; return c3 == 1;
}
// usage: spiderud a b c PMAX EXTRA [state limit]
// Universe: graceful labellings of sub-spiders of S(a+EXTRA, b+EXTRA, c+EXTRA).  Moves: insert or remove a pendant
// path of 1..PMAX vertices at a leg end (cells opened or closed anywhere).  Question: is some labelling of S(a,b,c)
// connected to the single edge?  EXTRA = 0 with removals allowed is the pure up-and-down test inside the target.
int main(int argc, char **argv) {
    int T[3] = {atoi(argv[1]), atoi(argv[2]), atoi(argv[3])}; sort(T, T + 3); PMAX = atoi(argv[4]); int extra = atoi(argv[5]); if (argc > 6) LIMIT = atoll(argv[6]);
    A[0] = T[0] + extra; A[1] = T[1] + extra; A[2] = T[2] + extra; N = A[0] + A[1] + A[2] + 1;
    deque<pair<EL,int>> q; EL e0 = {{0, 1}}; q.push_back({e0, 2}); seen.insert(key(e0, 2)); bool found = false; long long cnt = 0;
    while (!q.empty() && !found) { auto [e, n] = q.front(); q.pop_front(); if (++cnt > LIMIT) { hitLimit = true; break; }
        vector<pair<EL,int>> nb;
        for (int add = 1; add <= PMAX; add++) { vector<EL> out; if (n + add <= N) { succ(e, n, add, out); for (auto &g : out) nb.push_back({g, n + add}); } out.clear(); pred(e, n, add, out); for (auto &g : out) nb.push_back({g, n - add}); }
        for (auto &[g, m] : nb) { string k = key(g, m); if (!seen.insert(k).second) continue; if (isTarget(g, m, T)) { found = true; break; } q.push_back({g, m}); } }
    printf("S(%d,%d,%d) pieces<=%d extra=%d: %s  (states %lld)\n", T[0], T[1], T[2], PMAX, extra, found ? "YES" : (hitLimit ? "LIMIT" : "NO"), cnt);
}
