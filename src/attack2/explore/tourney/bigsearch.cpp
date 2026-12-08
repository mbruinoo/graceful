// bigsearch.cpp : heuristic (randomised DFS, dead-state memo, time cap) version of tourney.cpp for large trees.
// Rules: ANY, DEEP (layer order from a root), BFSF (fixed BFS order, children by decreasing subtree size),
//        DPE (D on the two ends of a longest path of the current tree; D only), SPINE not included.
// Moves: L, D, LD.  Roots for rooted rules: centre(s) first, then random others, time shared.
// D moves: Lemma IC2 word test 0^a(1|20)*2^b maintained incrementally while g2 sweeps; every found move is
// re-checked from the definition (all lengths distinct) before it is used.
// Usage: ./bigsearch RULE MOVES CAP_SECONDS < trees     (lines "tag u v u v ...")
// Output: "tag n=.. RULE MOVES status=built|cap root=.. time=.. nodes=.." ; built chains are re-verified.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
const int NM = 260;
int n; vector<int> adj[NM]; vector<pair<int,int>> E; string RULE, MOVES; bool useL, useD;
int root, par_[NM], dep[NM], ord_[NM], dist_[NM][NM];
mt19937_64 rng(7);
chrono::steady_clock::time_point T0; double CAP; long nodes; bool timeout_;
double el() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
ull zob[NM][NM];
struct St { int m; int lab[NM]; bool in[NM]; int k; };
unordered_set<ull> dead;

ull hsh(const St &s) { ull h = 0; for (int v = 0; v < n; v++) if (s.in[v]) h ^= zob[v][s.lab[v]]; return h; }
bool graceful(const St &s) { vector<char> seen(s.m + 2, 0); for (auto &e : E) if (s.in[e.first] && s.in[e.second]) { int L = abs(s.lab[e.first] - s.lab[e.second]); if (L < 1 || L > s.m || seen[L]) return false; seen[L] = 1; } return true; }
int parentIn(const St &s, int v) { for (int y : adj[v]) if (s.in[y]) return y; return -1; }

// candidate next arrivals
void singles(const St &s, vector<int> &out) {
    out.clear();
    if (RULE == "BFSF") { if (s.k < n) out.push_back(ord_[s.k]); return; }
    if (RULE == "DPE") return;
    if (RULE == "DEEP") { int need = 1 << 30; for (int v = 0; v < n; v++) if (!s.in[v]) need = min(need, dep[v]);
        for (int v = 0; v < n; v++) if (!s.in[v] && dep[v] == need) out.push_back(v); return; }
    for (int v = 0; v < n; v++) if (!s.in[v] && parentIn(s, v) >= 0) out.push_back(v);
}
void pairs(const St &s, vector<pair<int,int>> &out) {
    out.clear();
    if (RULE == "BFSF") { if (s.k + 1 < n) { int a = ord_[s.k], b = ord_[s.k + 1]; if (par_[b] != a) out.push_back({a, b}); } return; }
    if (RULE == "DEEP") { vector<int> a1; singles(s, a1); for (int a : a1) { St t = s; t.in[a] = true; vector<int> b1; singles(t, b1); for (int b : b1) if (par_[b] != a && b != a) out.push_back({a, b}); } return; }
    vector<int> fr; for (int v = 0; v < n; v++) if (!s.in[v] && parentIn(s, v) >= 0) fr.push_back(v);
    if (RULE == "DPE") { // ecc in S
        vector<int> ecc(n, -1); int dS = 0; for (int x = 0; x < n; x++) if (s.in[x]) { int e = 0; for (int y = 0; y < n; y++) if (s.in[y]) e = max(e, dist_[x][y]); ecc[x] = e; dS = max(dS, e); }
        for (size_t i = 0; i < fr.size(); i++) for (size_t j = i + 1; j < fr.size(); j++) { int a = fr[i], b = fr[j]; int pa = parentIn(s, a), pb = parentIn(s, b);
            int D = max({dS, ecc[pa] + 1, ecc[pb] + 1, dist_[a][b]}); if (dist_[a][b] == D) out.push_back({a, b}); }
        return; }
    for (size_t i = 0; i < fr.size(); i++) for (size_t j = i + 1; j < fr.size(); j++) out.push_back({fr[i], fr[j]});
}

struct Mv { int kind; int a, b, g1, g2, sw; };
// L moves for leaf v
void Lmoves(const St &s, int v, vector<Mv> &out) {
    int p = parentIn(s, v); int m = s.m;
    // lo/hi per length
    vector<int> lo(m + 1), hi(m + 1); for (auto &e : E) if (s.in[e.first] && s.in[e.second]) { int a = s.lab[e.first], b = s.lab[e.second]; if (a > b) swap(a, b); lo[b - a] = a; hi[b - a] = b; }
    // crossing set at g is upper interval: count crossing and min length
    for (int g = 0; g <= m + 1; g++) {
        int cnt = 0, mn = m + 1; for (int d = 1; d <= m; d++) if (lo[d] < g && g <= hi[d]) { cnt++; mn = min(mn, d); }
        if (cnt != m + 1 - mn) continue; int r = mn;
        int pl = s.lab[p] + (s.lab[p] >= g); if (abs(g - pl) == r) out.push_back({0, v, -1, g, g, 0});
    }
}
void Dgaps(const St &s, vector<array<int,4>> &out) { // g1,g2,f1,f2
    int m = s.m; vector<int> lo(m + 2), hi(m + 2); for (auto &e : E) if (s.in[e.first] && s.in[e.second]) { int a = s.lab[e.first], b = s.lab[e.second]; if (a > b) swap(a, b); lo[b - a] = a; hi[b - a] = b; }
    vector<vector<int>> startAt(m + 2), endAt(m + 2); for (int d = 1; d <= m; d++) { startAt[lo[d]].push_back(d); endAt[hi[d]].push_back(d); }
    vector<int> c(m + 3, 0);
    auto bad = [&](int d) { // violations anchored at d
        if (d < 1 || d > m) return 0; int v = 0;
        if (d + 1 <= m && ((c[d] == 1 && c[d + 1] == 0) || (c[d] == 2 && c[d + 1] == 1))) v++;
        if (d + 2 <= m && c[d] == 2 && c[d + 2] == 0) v++; return v; };
    for (int g1 = 0; g1 <= m + 1; g1++) {
        for (int d = 1; d <= m; d++) c[d] = 2 * (lo[d] < g1 && g1 <= hi[d]);
        int viol = 0; for (int d = 1; d <= m; d++) viol += bad(d);
        for (int g2 = g1; g2 <= m + 1; g2++) {
            if (g2 > g1) { // bracket straddles g2 iff lo < g2 <= hi; moving from g2-1 to g2
                auto setc = [&](int d, int val) { viol -= bad(d - 2) + bad(d - 1) + bad(d); c[d] = val; viol += bad(d - 2) + bad(d - 1) + bad(d); };
                for (int d : startAt[g2 - 1]) setc(d, c[d] + 1); // lo = g2-1 < g2 now
                for (int d : endAt[g2 - 1]) setc(d, c[d] - 1);   // hi = g2-1 < g2 now
            }
            if (viol) continue;
            int a = 0; while (a < m && c[a + 1] == 0) a++; int b = 0; while (b < m - a && c[m - b] == 2) b++;
            out.push_back({g1, g2, a + 1, m - b + 2});
        }
    }
}
void apply(const St &s, St &t, const Mv &q) {
    t = s; t.m = s.m + (q.kind ? 2 : 1); t.k = s.k + (q.kind ? 2 : 1);
    for (int v = 0; v < n; v++) if (s.in[v]) t.lab[v] = s.lab[v] + (s.lab[v] >= q.g1) + (q.kind ? (s.lab[v] >= q.g2) : 0);
    if (!q.kind) { t.lab[q.a] = q.g1; t.in[q.a] = true; }
    else { int X = q.g1, Y = q.g2 + 1; t.lab[q.a] = q.sw ? Y : X; t.lab[q.b] = q.sw ? X : Y; t.in[q.a] = t.in[q.b] = true; }
}
vector<Mv> chain;
bool dfs(const St &s) {
    if (s.k == n) return true;
    if ((++nodes & 255) == 0 && el() > CAP) timeout_ = true;
    if (timeout_) return false;
    ull h = hsh(s); if (dead.count(h)) return false;
    vector<Mv> mv; vector<int> sg; vector<pair<int,int>> pr;
    if (useL) { singles(s, sg); for (int v : sg) Lmoves(s, v, mv); }
    if (useD) { pairs(s, pr); if (!pr.empty()) { vector<array<int,4>> gp; Dgaps(s, gp);
        for (auto &ab : pr) { int a = ab.first, b = ab.second; int pa = parentIn(s, a), pb = parentIn(s, b);
            for (auto &q : gp) { auto sh = [&](int z) { return z + (z >= q[0]) + (z >= q[1]); }; int X = q[0], Y = q[1] + 1;
                for (int sw = 0; sw < 2; sw++) { int xa = sw ? Y : X, xb = sw ? X : Y; int A = abs(xa - sh(s.lab[pa])), B = abs(xb - sh(s.lab[pb]));
                    if ((A == q[2] && B == q[3]) || (A == q[3] && B == q[2])) mv.push_back({1, a, b, q[0], q[1], sw}); } } } } }
    shuffle(mv.begin(), mv.end(), rng);
    for (auto &q : mv) { St t; apply(s, t, q); if (!graceful(t)) { fprintf(stderr, "BUG move not graceful\n"); continue; }
        chain.push_back(q); if (dfs(t)) return true; chain.pop_back(); if (timeout_) return false; }
    dead.insert(h); return false;
}
void rootAt(int r) { root = r; vector<int> q = {r}; vector<bool> seen(n); seen[r] = true; par_[r] = -1; dep[r] = 0;
    for (size_t h = 0; h < q.size(); h++) { int x = q[h]; for (int y : adj[x]) if (!seen[y]) { seen[y] = true; par_[y] = x; dep[y] = dep[x] + 1; q.push_back(y); } }
    if (RULE == "BFSF") { vector<int> sz(n, 1); for (int i = n - 1; i > 0; i--) sz[par_[q[i]]] += sz[q[i]];
        vector<int> Q = {r}; for (size_t h = 0; h < Q.size(); h++) { int x = Q[h]; vector<int> ch; for (int y : adj[x]) if (y != par_[x]) ch.push_back(y);
            sort(ch.begin(), ch.end(), [&](int a, int b) { return sz[a] > sz[b]; }); for (int y : ch) Q.push_back(y); }
        for (int i = 0; i < n; i++) ord_[i] = Q[i]; } }
int main(int argc, char **argv) {
    RULE = argv[1]; MOVES = argv[2]; CAP = atof(argv[3]); useL = MOVES.find('L') != string::npos; useD = MOVES.find('D') != string::npos;
    for (int i = 0; i < NM; i++) for (int j = 0; j < NM; j++) zob[i][j] = rng();
    string line;
    while (getline(cin, line)) { istringstream is(line); string tag; is >> tag; vector<int> v; int x; while (is >> x) v.push_back(x); if (v.empty()) continue;
        n = v.size() / 2 + 1; E.clear(); for (int i = 0; i < n; i++) adj[i].clear();
        for (size_t i = 0; i < v.size(); i += 2) { E.push_back({v[i], v[i + 1]}); adj[v[i]].push_back(v[i + 1]); adj[v[i + 1]].push_back(v[i]); }
        for (int s = 0; s < n; s++) { for (int i = 0; i < n; i++) dist_[s][i] = -1; vector<int> q = {s}; dist_[s][s] = 0; for (size_t h = 0; h < q.size(); h++) for (int y : adj[q[h]]) if (dist_[s][y] < 0) { dist_[s][y] = dist_[s][q[h]] + 1; q.push_back(y); } }
        T0 = chrono::steady_clock::now(); nodes = 0; timeout_ = false; bool ok = false; int usedRoot = -1;
        bool rooted = (RULE == "DEEP" || RULE == "BFSF");
        vector<int> roots; { int best = 1 << 30; vector<int> ecc(n); for (int i = 0; i < n; i++) { ecc[i] = *max_element(dist_[i], dist_[i] + n); best = min(best, ecc[i]); }
            for (int i = 0; i < n; i++) if (ecc[i] == best) roots.push_back(i); vector<int> rest; for (int i = 0; i < n; i++) if (ecc[i] != best) rest.push_back(i); shuffle(rest.begin(), rest.end(), rng); for (int r : rest) roots.push_back(r); }
        if (!rooted) roots = {roots[0]};
        int tries = 0;
        while (!ok && el() < CAP) { // restarts: cycle through roots, each with a time slice
            int r = roots[tries % roots.size()]; tries++; rootAt(r); dead.clear();
            double slice = max(1.0, CAP / 8); double myEnd = min(CAP, el() + slice); double saveCap = CAP; CAP = myEnd;
            // bases
            bool odd = (MOVES == "D") && (n % 2 == 1);
            vector<vector<int>> bases;
            for (int c : adj[r]) { if (rooted && RULE == "BFSF" && c != ord_[1]) continue;
                if (!odd) bases.push_back({r, c});
                else for (int d : adj[r]) if (d != c) { if (RULE == "BFSF" && d != ord_[2]) continue; if (RULE == "DEEP" && false) continue; bases.push_back({r, c, d}); } }
            if (!rooted) { bases.clear(); for (auto &e : E) { if (!odd) bases.push_back({e.first, e.second}); else for (int d : adj[e.first]) if (d != e.second) bases.push_back({e.first, e.second, d}); } shuffle(bases.begin(), bases.end(), rng); }
            for (auto &B : bases) { if (ok || timeout_) break;
                vector<vector<int>> labs; if (B.size() == 2) labs = {{0, 1}, {1, 0}}; else labs = {{0, 1, 2}, {0, 2, 1}, {2, 0, 1}, {2, 1, 0}}; // centre B[0]
                for (auto &L : labs) { St s; s.m = B.size() - 1; s.k = B.size(); for (int i = 0; i < n; i++) { s.in[i] = false; s.lab[i] = -1; }
                    for (size_t i = 0; i < B.size(); i++) { s.in[B[i]] = true; s.lab[B[i]] = L[i]; } if (!graceful(s)) continue;
                    chain.clear(); if (dfs(s)) { ok = true; usedRoot = r; break; } if (timeout_) break; } }
            CAP = saveCap; timeout_ = false;
            if (!rooted && tries > 50) {}
        }
        printf("%s n=%d %s %s status=%s root=%d time=%.1f nodes=%ld\n", tag.c_str(), n, RULE.c_str(), MOVES.c_str(), ok ? "built" : "cap", usedRoot, el(), nodes); fflush(stdout);
    }
}
