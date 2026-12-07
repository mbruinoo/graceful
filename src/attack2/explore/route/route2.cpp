// As route.cpp, keeping every level, with (i) optional extra free moves and (ii) a printed trace for every tree whose
// best placement needs a jump.  MOVES bitmask (env): 1 leaf insertion (always on), 2 insertion of a pendant path of
// two vertices (inverse of deleting a leaf together with its degree-2 neighbour), 4 vertex split (inverse of
// contracting the length-1 bracket).  Extra moves are validated by brute force: delete/contract, close the gap,
// check that the lengths are 1..m' once each.
// usage: [MOVES=k] ./route2 NMAX [TRACE_FROM]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned char u8;
int n, m; u64 WL[20][20]; vector<u8> lev[20];
static inline void decode(int nn, u64 x, int *a) { int mm = nn - 1; for (int d = 1; d <= mm; d++) { int r = mm - d + 1; a[d] = x % r; x /= r; } }
int uf[20]; int fnd(int x) { while (uf[x] != x) x = uf[x] = uf[uf[x]]; return x; }
static inline bool istree(int mm, const int *a) { for (int i = 0; i <= mm; i++) uf[i] = i; for (int d = 1; d <= mm; d++) { int x = fnd(a[d]), y = fnd(a[d] + d); if (x == y) return false; uf[x] = y; } return true; }
string enc(int v, int p, vector<int> *adj) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v, adj)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
string canon(int nn, const int *a) {
    int mm = nn - 1; vector<int> adj[20]; int deg[20] = {0};
    for (int d = 1; d <= mm; d++) { adj[a[d]].push_back(a[d] + d); adj[a[d] + d].push_back(a[d]); }
    vector<int> layer; int left = nn; bool gone[20] = {0};
    for (int i = 0; i < nn; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { vector<int> nx; left -= layer.size(); for (int v : layer) { gone[v] = 1; for (int w : adj[v]) if (!gone[w] && --deg[w] == 1) nx.push_back(w); } layer = nx; }
    string best; for (int c : layer) { string s = enc(c, -1, adj); if (best.empty() || s < best) best = s; } return best;
}
string show(int nn, const int *a) { string s; for (int d = 1; d < nn; d++) s += to_string(a[d]) + "-" + to_string(a[d] + d) + " "; return s; }
int MOVES = 1;
// all "down" moves of placement a on nn vertices: returns (level drop, index below, description)
struct Down { int drop; u64 y; string what; };
void downs(int nn, const int *a, vector<Down> &out) {
    int mm = nn - 1, deg[20] = {0}, nb[20]; out.clear();
    for (int d = 1; d <= mm; d++) { deg[a[d]]++; deg[a[d] + d]++; }
    auto tryremove = [&](int v1, int v2, int drop, const string &what) {        // delete vertices v1 (and v2 if >= 0), close gaps
        u64 y = 0; unsigned seen = 0; int cnt = 0;
        for (int f = 1; f <= mm; f++) { int lo = a[f], hi = a[f] + f; if (lo == v1 || hi == v1 || lo == v2 || hi == v2) continue;
            lo -= (lo > v1) + (v2 >= 0 && lo > v2); hi -= (hi > v1) + (v2 >= 0 && hi > v2); int L = hi - lo; if (seen >> L & 1) return; seen |= 1u << L; y += (u64)lo * WL[nn - drop][L]; cnt++; }
        if (cnt != mm - drop) return; out.push_back({drop, y, what}); };
    for (int d = 1; d <= mm; d++) for (int e = 0; e < 2; e++) {
        int v = e ? a[d] + d : a[d], w = e ? a[d] : a[d] + d; if (deg[v] != 1) continue;
        tryremove(v, -1, 1, "leaf " + to_string(v));
        if ((MOVES & 2) && deg[w] == 2 && nn >= 4) tryremove(v, w, 2, "pendant path " + to_string(v) + "-" + to_string(w));
    }
    if ((MOVES & 4) && nn >= 3) {                                               // contract the length-1 bracket
        int p = a[1]; bool ok = true; for (int f = 2; f <= mm && ok; f++) ok = (a[f] <= p && p + 1 <= a[f] + f);
        if (ok) { u64 y = 0; for (int f = 2; f <= mm; f++) y += (u64)a[f] * WL[nn - 1][f - 1]; out.push_back({1, y, "contract " + to_string(p) + "-" + to_string(p + 1)}); }
    }
}
void trace(int nn, u64 x) {
    int a[20]; decode(nn, x, a); int c = lev[nn][x]; printf("      n=%d cost %d: %s\n", nn, c, show(nn, a).c_str()); if (c == 0 || nn == 2) return;
    vector<Down> dn; downs(nn, a, dn);
    for (auto &D : dn) if (lev[nn - D.drop][D.y] == c) { printf("        remove %s\n", D.what.c_str()); trace(nn - D.drop, D.y); return; }
    int mm = nn - 1, deg[20] = {0}; for (int d = 1; d <= mm; d++) { deg[a[d]]++; deg[a[d] + d]++; }
    for (int d = 1; d < mm; d++) for (int q = 0; q <= mm - d; q++) if (q != a[d]) { u64 y = x + (u64)q * WL[nn][d] - (u64)a[d] * WL[nn][d];
        if (lev[nn][y] == c - 1) { int b[20]; decode(nn, y, b); bool leafb = deg[a[d]] == 1 || deg[a[d] + d] == 1; int lf = deg[a[d]] == 1 ? a[d] : a[d] + d; bool swing = leafb && (lf == q || lf == q + d);
            printf("        JUMP (undone): bracket of length %d sits at %d-%d here, came from %d-%d; %s; shape %s\n", d, a[d], a[d] + d, q, q + d, swing ? "leaf swing" : leafb ? "leaf bracket, not a swing" : "inner bracket", canon(nn, a) == canon(nn, b) ? "kept" : "changed"); trace(nn, y); return; } }
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]), TF = argc > 2 ? atoi(argv[2]) : 99; if (getenv("MOVES")) MOVES = atoi(getenv("MOVES")) | 1;
    for (int nn = 2; nn <= NMAX; nn++) { int mm = nn - 1; WL[nn][1] = 1; for (int d = 1; d < mm; d++) WL[nn][d + 1] = WL[nn][d] * (mm - d + 1); }
    for (n = 2; n <= NMAX; n++) {
        m = n - 1; u64 tot = WL[n][m]; vector<u8> &cur = lev[n]; cur.assign(tot, 255); u64 ntree = 0; int a[20]; vector<Down> dn;
        for (u64 x = 0; x < tot; x++) { decode(n, x, a); if (!istree(m, a)) continue; ntree++; u8 best = n == 2 ? 0 : 254;
            if (n > 2) { downs(n, a, dn); for (auto &D : dn) { u8 c = lev[n - D.drop][D.y]; if (c < best) best = c; } } cur[x] = best; }
        for (int c = 0; c < 200; c++) { u64 changed = 0;
            for (u64 x = 0; x < tot; x++) if (cur[x] == c) { decode(n, x, a);
                for (int d = 1; d < m; d++) for (int q = 0; q <= m - d; q++) if (q != a[d]) { u64 y = x + (u64)q * WL[n][d] - (u64)a[d] * WL[n][d]; if (cur[y] != 255 && cur[y] > c + 1) { cur[y] = c + 1; changed++; } } }
            if (!changed) { bool more = false; for (u64 x = 0; x < tot && !more; x++) if (cur[x] > c && cur[x] < 254) more = true; if (!more) break; } }
        map<int, u64> byc; unordered_map<string, pair<int, u64>> shape;
        for (u64 x = 0; x < tot; x++) if (cur[x] != 255) { byc[cur[x]]++; decode(n, x, a); string s = canon(n, a); auto it = shape.find(s); if (it == shape.end()) shape[s] = {cur[x], x}; else if (cur[x] < it->second.first) it->second = {cur[x], x}; }
        map<int, int> sc; for (auto &kv : shape) sc[kv.second.first]++;
        printf("n=%d: placements %llu; by total jumps:", n, ntree); for (auto &kv : byc) printf(" %d:%llu", kv.first, kv.second);
        printf("; trees %zu; least total jumps per tree:", shape.size()); for (auto &kv : sc) printf(" %d:%d", kv.first, kv.second); printf("\n");
        if (n >= TF) for (auto &kv : shape) if (kv.second.first > 0) { printf("   tree needing a jump:\n"); trace(n, kv.second.second); }
        fflush(stdout);
    }
}
