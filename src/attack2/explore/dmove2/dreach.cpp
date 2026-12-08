// dreach.cpp : FULL exploration (no early stop) of D-only builds into a spider target T, from the
// definition (same move code as dmove/dexh.cpp).  Records, for every reachable state, its "shape":
// how many vertices of each leg of T are used, and whether the centre is used.  Prints the shape table.
// Usage: ./dreach a b c   (spider with legs a, b, c; centre 0)
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> adj; vector<int> legof, depth;
unordered_set<string> seen; long long states;
map<array<int,4>, long long> shapes;
struct S { int m; vector<int> lo; vector<int> mp; };
string enc(const S &s) { string k; for (int d = 1; d <= s.m; d++) k += char(s.lo[d] & 255), k += char(s.lo[d] >> 8);
    for (int x = 0; x <= s.m; x++) k += char(s.mp[x] & 255), k += char(s.mp[x] >> 8); return k; }
bool FOUND = false; int DUMP[3] = {-1,-1,-1}; int Lg[3];
void rec(const S &s) {
    string k = enc(s); if (!seen.insert(k).second) return; states++;
    array<int,4> sh{0,0,0,0}; for (int x = 0; x <= s.m; x++) { int v = s.mp[x]; if (v == 0) sh[3] = 1; else sh[legof[v]]++; }
    shapes[sh]++;
    if (sh[3] && DUMP[0] == sh[0] && DUMP[1] == sh[1] && DUMP[2] == sh[2]) {
        // print labels of each leg from the centre outwards
        vector<int> lab(n, -1); for (int x = 0; x <= s.m; x++) lab[s.mp[x]] = x;
        fprintf(stderr, "DUMP m=%d centre=%d", s.m, lab[0]); int nx = 1;
        for (int j = 0; j < 3; j++) { fprintf(stderr, " |"); for (int i = 0; i < Lg[j]; i++) if (lab[nx + i] >= 0) fprintf(stderr, " %d", lab[nx + i]); nx += Lg[j]; }
        fprintf(stderr, "\n"); }
    if (s.m == n - 1) { FOUND = true; return; }
    int m = s.m;
    vector<char> usedv(n, 0); for (int x = 0; x <= m; x++) usedv[s.mp[x]] = 1;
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
                    rec(y);
                } }
        }
    }
}
int main(int argc, char **argv) {
    int L[3] = {atoi(argv[1]), atoi(argv[2]), atoi(argv[3])};
    for (int j = 0; j < 3; j++) Lg[j] = L[j];
    if (getenv("DUMP")) sscanf(getenv("DUMP"), "%d,%d,%d", &DUMP[0], &DUMP[1], &DUMP[2]);
    n = 1 + L[0] + L[1] + L[2]; adj.assign(n, {}); legof.assign(n, -1); depth.assign(n, 0);
    vector<pair<int,int>> E; int nxt = 1;
    for (int j = 0; j < 3; j++) { int prev = 0; for (int i = 0; i < L[j]; i++) { E.push_back({prev, nxt}); legof[nxt] = j; depth[nxt] = i + 1; prev = nxt++; } }
    for (auto [a, b] : E) { adj[a].push_back(b); adj[b].push_back(a); }
    if (n % 2 == 0) {
        for (auto [a, b] : E) for (int o = 0; o < 2; o++) { S s; s.m = 1; s.lo = {-1, 0}; s.mp = {o ? b : a, o ? a : b}; rec(s); }
    } else {
        for (int c = 0; c < n; c++) for (int u : adj[c]) for (int w : adj[c]) if (u != w) {
            S s; s.m = 2; s.lo = {-1, 1, 0}; s.mp = {u, w, c}; rec(s); }
    }
    printf("S(%d,%d,%d) n=%d found=%d states=%lld\n", L[0], L[1], L[2], n, FOUND, states);
    // print shapes with centre used, as (x,y,z): count
    for (auto &[sh, c] : shapes) if (sh[3]) printf("%d %d %d %lld\n", sh[0], sh[1], sh[2], c);
}
