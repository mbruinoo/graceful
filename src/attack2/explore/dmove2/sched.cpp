// sched.cpp : dlmin.cpp restricted to a phase schedule (env SCHED="p,q"); spider target legs A,B,C = tag order.
//   allowed shapes (vertices used on legs A,B,C; centre used): path (i,0,j) i<=p j<=q; then B,C together (p,y,q+y);
//   then A,C together (p+k,b,q+b+k); then C alone (a,b,z).  Centre unused: (i,0,j) with i<=p, j<=q.
//   env MODE2: after the path, any shape (p, y, z) with z - y >= q (B, C grown together or C alone by L).
// dlmin.cpp : exhaustive search for builds by D moves plus at most K single-leaf insertions L, from the
// definitions (no IC/IC2 shortcuts), seeds: edge (one embedding per edge+orientation) and path 0-2-1.
// Memo on (state, L budget left).  Prints the least K <= KMAX with a build and that build's step list
// (each step: D or L, size m before the step, gaps, and whether each new point is at an END gap 0/m+1).
// Usage: ./dlmin KMAX [TV]  (KMAX < 0: one pass with unlimited L) < trees   (TV: require vertex TV of the tree at label 0 or m at the end)    (lines "<tag> a-b ...")
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> adj;
unordered_set<string> seen; long long states;
struct S { int m; vector<int> lo; vector<int> mp; };
vector<string> steps; vector<int> finalmp; int TV = -1; int SP = -1, SQ = -1, LA, LB, LC; bool MODE2 = false; vector<int> legof;
bool okshape(const vector<int> &mp, int m) {
    if (SP < 0) return true;
    int x = 0, y = 0, z = 0, cen = 0; for (int i = 0; i <= m; i++) { int v = mp[i]; if (v == 0) cen = 1; else if (legof[v] == 0) x++; else if (legof[v] == 1) y++; else z++; }
    if (y == 0 && x <= SP && z <= SQ) return true;
    if (!cen) return false;
    if (MODE2) return x == SP && y <= LB && z <= LC && z - y >= SQ;
    if (x == SP && z == SQ + y) return true;
    if (y == LB && x >= SP && z == SQ + LB + (x - SP)) return true;
    if (x == LA && y == LB && z >= SQ + LB + LA - SP) return true;
    return false; }
string enc(const S &s, int k) { string r(1, char(k)); for (int d = 1; d <= s.m; d++) r += char(s.lo[d] & 255), r += char(s.lo[d] >> 8);
    for (int x = 0; x <= s.m; x++) r += char(s.mp[x] & 255), r += char(s.mp[x] >> 8); return r; }
bool rec(const S &s, int k) {
    if (s.m == n - 1) { if (!okshape(s.mp, s.m)) return false; if (TV >= 0 && s.mp[0] != TV && s.mp[s.m] != TV) return false; finalmp = s.mp; return true; }
    if (s.m > n - 1) return false;
    if ((n - 1 - s.m) % 2 == 1 && k == 0) return false;
    if (!okshape(s.mp, s.m)) return false;
    string key = enc(s, k); if (!seen.insert(key).second) return false; states++;
    int m = s.m;
    vector<char> usedv(n, 0); for (int x = 0; x <= m; x++) usedv[s.mp[x]] = 1;
    if (m + 2 <= n - 1)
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
                    if (rec(y, k)) { char buf[96]; snprintf(buf, 96, "D(m=%d,g=%d/%d%s)", m, g1, g2, (g1 == 0 || g2 == m + 1) ? ",end" : ""); steps.push_back(buf); return true; }
                } }
        }
    }
    if (k > 0)
    for (int g = 0; g <= m + 1; g++) {
        auto P = [&](int z) { return z + (z >= g); };
        vector<int> cnt(m + 2, 0); bool ok = true;
        for (int d = 1; d <= m && ok; d++) { int L = P(s.lo[d] + d) - P(s.lo[d]); if (cnt[L]++) ok = false; }
        if (!ok) continue;
        int miss = -1, nm = 0; for (int v = 1; v <= m + 1; v++) if (!cnt[v]) miss = v, nm++;
        if (nm != 1) continue;
        for (int t = 0; t <= m; t++) { if (abs(P(t) - g) != miss) continue;
            for (int w : adj[s.mp[t]]) { if (usedv[w]) continue;
                S y; y.m = m + 1; y.lo.assign(m + 2, -1); y.mp.assign(m + 2, -1);
                for (int z = 0; z <= m; z++) y.mp[P(z)] = s.mp[z];
                y.mp[g] = w;
                for (int d = 1; d <= m; d++) { int a = P(s.lo[d]), b = P(s.lo[d] + d); y.lo[b - a] = a; }
                y.lo[miss] = min(P(t), g);
                if (rec(y, k - 1)) { char buf[96]; snprintf(buf, 96, "L(m=%d,g=%d%s)", m, g, (g == 0 || g == m + 1) ? ",end" : ""); steps.push_back(buf); return true; }
            } }
    }
    return false;
}
int main(int argc, char **argv) {
    int KMAX = atoi(argv[1]); if (argc > 2) TV = atoi(argv[2]); string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; adj.assign(n, {});
        MODE2 = getenv("MODE2") != nullptr;
        if (getenv("SCHED")) { sscanf(getenv("SCHED"), "%d,%d", &SP, &SQ); sscanf(tag.c_str(), "sp%d_%d_%d", &LA, &LB, &LC);
            legof.assign(n, -1); int nx = 1, LL[3] = {LA, LB, LC}; for (int j = 0; j < 3; j++) for (int i = 0; i < LL[j]; i++) legof[nx++] = j; }
        for (auto [a, b] : E) { adj[a].push_back(b); adj[b].push_back(a); }
        auto t0 = chrono::steady_clock::now(); int got = -1; long long tot = 0; string seedname;
        for (int K = (KMAX < 0 ? 200 : 0); K <= (KMAX < 0 ? 200 : KMAX) && got < 0; K++) {
            seen.clear(); states = 0; steps.clear(); bool found = false;
            // seed edge: uses parity n even with even #L ; seed 0-2-1 otherwise.  Both are tried; budget K counts L steps after the seed.
            for (auto [a, b] : E) for (int o = 0; o < 2 && !found; o++) { S s; s.m = 1; s.lo = {-1, 0}; s.mp = {o ? b : a, o ? a : b}; found = rec(s, K); if (found) seedname = "edge"; }
            for (int c = 0; c < n && !found; c++) for (int u : adj[c]) for (int w : adj[c]) if (u != w && !found) {
                S s; s.m = 2; s.lo = {-1, 1, 0}; s.mp = {u, w, c}; found = rec(s, K); if (found) seedname = "0-2-1"; }
            tot += states;
            if (found) got = K;
        }
        reverse(steps.begin(), steps.end());
        printf("%s n=%d minL=%s states=%lld time=%.1f seed=%s steps=", tag.c_str(), n, got < 0 ? (">" + to_string(KMAX)).c_str() : to_string(got).c_str(), tot,
               chrono::duration<double>(chrono::steady_clock::now() - t0).count(), seedname.c_str());
        for (auto &x : steps) printf("%s ", x.c_str()); printf("final="); for (int v : finalmp) printf("%d,", v); printf("\n"); fflush(stdout);
    }
}
