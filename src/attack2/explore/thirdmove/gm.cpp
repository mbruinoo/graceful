// gm.cpp : exhaustive reachability of graceful placements under insert-and-shift moves.
// A state is a LABELLED tree: labels 0..m, one edge per length d = 1..m, stored as lo[d] (edge lo[d] -- lo[d]+d).
// A state is kept iff it embeds in the target T (as a subtree; as a topological minor when move E is on).
// This is exact for buildability: a chain ending in a copy of T pulls back to nested subtrees (minors) of T.
// Moves (env MOVES, letters):
//   L  one new label, one new leaf on an old vertex (Lemma IC)
//   D  two new labels, two new leaves, each on an old vertex (Lemma IC2)
//   T  three new labels, three new leaves on old vertices
//   4,5  four / five new labels, leaves on old vertices
//   P  two new labels, new vertex a on an old vertex and new leaf b on a (pendant 2-path)
//   E  one new label, new vertex w replaces an old edge u-v by u-w, w-v (subdivision)
// Insertion: gaps g1 <= ... <= gk in 0..m+1 (gap g = slot before old label g); old label z -> z + #{i : g_i <= z};
// new labels X_i = g_i + (i-1).  Result must be graceful (lengths exactly 1..m+k).
// Seeds (env SEED=s, default 2): every graceful labelled tree on exactly s vertices that embeds in T.
// Usage: MOVES=LD ./gm count|build [SHAPES] < trees   (lines "tag u v u v ...")
//   count: full closure; prints states and finals.  build: stops at the first final and prints the chain.
//   SHAPES (spider targets): also print, per reachable state shape, the number of labelled states.
#include <bits/stdc++.h>
using namespace std;
const int NM = 70;
int N; vector<int> tadj[NM]; bool MINOR = false, isSpider = false; vector<int> legsT; // sorted desc
string MOVES = "LD"; int SEED = 2;
set<string> canonSet; // fallback for non-spider targets

// ---------- canonical forms (fallback) ----------
string rooted(const vector<vector<int>> &a, int v, int p) { vector<string> c; for (int y : a[v]) if (y != p) c.push_back(rooted(a, y, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
string canon(const vector<vector<int>> &a) {
    int n = a.size(); if (n == 1) return "()"; vector<int> deg(n); vector<int> leaves; int rem = n;
    for (int i = 0; i < n; i++) { deg[i] = a[i].size(); if (deg[i] <= 1) leaves.push_back(i); }
    vector<char> gone(n, 0);
    while (rem > 2) { vector<int> nl; for (int v : leaves) { gone[v] = 1; rem--; for (int y : a[v]) if (!gone[y] && --deg[y] == 1) nl.push_back(y); } leaves = nl; }
    string best; for (int v = 0; v < n; v++) if (!gone[v]) { string s = rooted(a, v, -1); if (best.empty() || s < best) best = s; }
    return best;
}
void buildCanonSet() {
    // BFS from T: delete a leaf; with MINOR also suppress a degree-2 vertex.
    vector<vector<int>> a(N); for (int i = 0; i < N; i++) a[i] = tadj[i];
    canonSet.clear(); deque<vector<vector<int>>> q; q.push_back(a); canonSet.insert(canon(a));
    while (!q.empty()) { auto t = q.front(); q.pop_front(); int n = t.size(); if (n <= 1) continue;
        for (int v = 0; v < n; v++) { bool leaf = t[v].size() == 1, two = MINOR && t[v].size() == 2; if (!leaf && !two) continue;
            vector<vector<int>> b; vector<int> idx(n); int k = 0; for (int i = 0; i < n; i++) idx[i] = (i == v) ? -1 : k++;
            b.assign(n - 1, {}); for (int i = 0; i < n; i++) if (i != v) for (int y : t[i]) if (y != v) b[idx[i]].push_back(idx[y]);
            if (two) { int x = idx[t[v][0]], y = idx[t[v][1]]; b[x].push_back(y); b[y].push_back(x); }
            string c = canon(b); if (canonSet.insert(c).second) q.push_back(b); } }
}
// ---------- embedding test ----------
bool RELAX = false; vector<int> legsExact;
bool exactShape(int m, const unsigned char *lo);
bool embeds(int m, const unsigned char *lo) { // lo[1..m]
    static int deg[NM]; static vector<int> a[NM];
    for (int z = 0; z <= m; z++) { deg[z] = 0; a[z].clear(); }
    for (int d = 1; d <= m; d++) { int u = lo[d], v = lo[d] + d; a[u].push_back(v); a[v].push_back(u); deg[u]++; deg[v]++; }
    if (isSpider) {
        int c = -1, K = legsT.size();
        for (int z = 0; z <= m; z++) if (deg[z] >= 3) { if (c >= 0 || deg[z] > K) return false; c = z; }
        if (c < 0) return m <= legsT[0] + legsT[1];
        vector<int> L; for (int y : a[c]) { int p = c, x = y, len = 1; while (deg[x] == 2) { int nx = a[x][0] == p ? a[x][1] : a[x][0]; p = x; x = nx; len++; } L.push_back(len); }
        sort(L.rbegin(), L.rend()); for (size_t i = 0; i < L.size(); i++) if (L[i] > legsT[i]) return false; return true;
    }
    vector<vector<int>> b(m + 1); for (int z = 0; z <= m; z++) b[z] = a[z];
    return canonSet.count(canon(b)) > 0;
}
bool exactShape(int m, const unsigned char *lo) { vector<int> save = legsT; legsT = legsExact; vector<int> s2 = legsT; bool r = false;
    // exact: embeds in T and same size means isomorphic
    r = embeds(m, lo); legsT = save; return r; }
// ---------- state store ----------
vector<string> keys; unordered_map<string, int> idxOf; vector<int> par; vector<string> how;
// 0-1 BFS on the number of "extension" moves (letters not L or D): cost[] = least number used to reach the state.
int EXTMAX = INT_MAX; vector<int> cost; deque<int> dq; int curCost = 0, stepCost = 0;
long finals = 0; int firstFinal = -1;
inline int add(const string &k, int p, const string &h) {
    int nc = curCost + stepCost; if (nc > EXTMAX) return -1;
    auto it = idxOf.find(k); if (it != idxOf.end()) { int j = it->second; if (nc < cost[j]) { cost[j] = nc; par[j] = p; how[j] = h; if (stepCost) dq.push_back(j); else dq.push_front(j); } return -1; }
    int id = keys.size(); idxOf.emplace(k, id); keys.push_back(k); par.push_back(p); how.push_back(h); cost.push_back(nc);
    if (stepCost) dq.push_back(id); else dq.push_front(id);
    if ((int)(unsigned char)k[0] == N - 1 && (!RELAX || exactShape(N - 1, (const unsigned char *)k.data()))) { finals++; if (firstFinal < 0) firstFinal = id; }
    return id;
}
// ---------- move generation ----------
int m; unsigned char lo[NM]; int hi_[NM]; vector<int> byLo[NM], byHi[NM]; vector<int> labAdj[NM];
int cur; // current state index
int g[8], K; int s_[NM]; int cnt_[NM + 8]; int bad;
inline void inc(int v) { if (cnt_[v]++ >= 1) bad++; }
inline void dec(int v) { if (--cnt_[v] >= 1) bad--; }
int newLabel(int z) { int t = z; for (int i = 0; i < K; i++) if (g[i] <= z) t++; return t; }
void emit(const vector<pair<int,int>> &newEdges, const string &tag, int addv, int removeLen = 0) {
    // old edges (except removeLen) with shifted labels, plus newEdges (in new labels)
    int M = m + addv; static unsigned char nl[NM]; static char seen[NM]; memset(seen, 0, M + 2);
    for (int d = 1; d <= m; d++) { if (d == removeLen) continue; int a = newLabel(lo[d]), b = newLabel(lo[d] + d); int L = b - a; if (L < 1 || L > M || seen[L]) return; seen[L] = 1; nl[L] = a; }
    for (auto &e : newEdges) { int a = min(e.first, e.second), b = max(e.first, e.second); int L = b - a; if (L < 1 || L > M || seen[L]) return; seen[L] = 1; nl[L] = a; }
    for (int L = 1; L <= M; L++) if (!seen[L]) return; // graceful check from the definition
    if (!embeds(M, nl)) return;
    string k(M + 1, 0); k[0] = (char)M; for (int L = 1; L <= M; L++) k[L] = nl[L];
    string h = tag + " X"; for (int i = 0; i < K; i++) h += " " + to_string(g[i] + i);
    for (auto &e : newEdges) h += " +" + to_string(e.first) + "-" + to_string(e.second);
    if (removeLen) h += " -" + to_string(newLabel(lo[removeLen])) + "-" + to_string(newLabel(lo[removeLen] + removeLen));
    add(k, cur, h);
}
bool isNew(int z) { for (int i = 0; i < K; i++) if (g[i] + i == z) return true; return false; }
void handleLeaves(const vector<int> &miss) { // K new leaves on old vertices
    vector<int> perm(K); iota(perm.begin(), perm.end(), 0); int M = m + K;
    do { // X_i gets length miss[perm[i]]
        int choice[8]; // side
        for (int mask = 0; mask < (1 << K); mask++) { vector<pair<int,int>> E; bool ok = true;
            for (int i = 0; i < K && ok; i++) { int X = g[i] + i, L = miss[perm[i]]; int u = (mask >> i & 1) ? X + L : X - L; choice[i] = u;
                if (u < 0 || u > M || isNew(u)) ok = false; else E.push_back({u, X}); }
            if (ok) emit(E, string(1, "?LDT45"[K]), K); }
    } while (next_permutation(perm.begin(), perm.end()));
}
void handleP(const vector<int> &miss) { // K==2: a on old, b on a
    int M = m + 2; int X1 = g[0], X2 = g[1] + 1; int dab = X2 - X1;
    for (int t = 0; t < 2; t++) { if (miss[t] != dab) continue; int L = miss[1 - t];
        for (int r = 0; r < 2; r++) { int a = r ? X2 : X1, b = r ? X1 : X2; for (int sd = -1; sd <= 1; sd += 2) { int u = a + sd * L; if (u < 0 || u > M || u == X1 || u == X2) continue;
            emit({{u, a}, {a, b}}, "P", 2); } } }
}
void sweep(int k, bool leaves, bool pm) {
    K = k; int M = m + k;
    function<void(int, int)> rec = [&](int lev, int start) {
        if (lev < k - 1) { for (int gg = start; gg <= m + 1; gg++) { g[lev] = gg; rec(lev + 1, gg); } return; }
        // base stretch from g[0..k-2]
        for (int d = 1; d <= m; d++) { int c = 0; for (int i = 0; i < k - 1; i++) if (lo[d] < g[i] && g[i] <= hi_[d]) c++; s_[d] = d + c; }
        int g0 = start; for (int v = 0; v <= M + 1; v++) cnt_[v] = 0; bad = 0;
        for (int d = 1; d <= m; d++) { if (lo[d] < g0 && g0 <= hi_[d]) s_[d]++; inc(s_[d]); }
        for (int gg = g0; gg <= m + 1; gg++) {
            if (gg > g0) { int z = gg - 1; for (int d : byHi[z]) { dec(s_[d]); s_[d]--; inc(s_[d]); } for (int d : byLo[z]) { dec(s_[d]); s_[d]++; inc(s_[d]); } }
            if (bad) continue; g[k - 1] = gg; vector<int> miss; for (int v = 1; v <= M; v++) if (!cnt_[v]) miss.push_back(v);
            if ((int)miss.size() != k) continue;
            if (leaves) handleLeaves(miss); if (pm) handleP(miss); }
    };
    rec(0, 0);
}
void subdiv() { // move E
    K = 1; int M = m + 1;
    for (int gg = 0; gg <= m + 1; gg++) { g[0] = gg; int X = gg;
        for (int d = 1; d <= M + 1; d++) cnt_[d] = 0;
        for (int d = 1; d <= m; d++) { s_[d] = d + (lo[d] < gg && gg <= hi_[d]); cnt_[s_[d]]++; }
        for (int e = 1; e <= m; e++) { int u = newLabel(lo[e]), v = newLabel(hi_[e]); emit({{u, X}, {X, v}}, "E", 1, e); } }
}
// move H (Hrnciar-Haviar Lemma 3 transfer): labels fixed, vertex count fixed.
// (b) u ~ u1, v = 2f(u1) - f(u): edge u-u1 becomes v-u1.  (a) u ~ u1, u2 (u1 < u2), v = f(u1)+f(u2)-f(u): edges u-u1,
// u-u2 become v-u1, v-u2.  Legal when v is a label, v != u, and v is not in the moved branches (component of u1 / u2
// after deleting the edge to u).  The result is checked graceful from the definition anyway.
void transfer() {
    K = 0; vector<int> a[NM]; for (int d = 1; d <= m; d++) { a[lo[d]].push_back(lo[d] + d); a[lo[d] + d].push_back(lo[d]); }
    auto branch = [&](int u, int x, vector<char> &in) { vector<int> st = {x}; in[x] = 1; while (!st.empty()) { int y = st.back(); st.pop_back(); for (int w : a[y]) if (w != u && !in[w]) { in[w] = 1; st.push_back(w); } } };
    auto apply = [&](int u, int v, vector<int> moved) {
        vector<pair<int,int>> E; for (int d = 1; d <= m; d++) { int x = lo[d], y = lo[d] + d; bool mv = false;
            for (int w : moved) if ((x == u && y == w) || (y == u && x == w)) mv = true;
            if (!mv) E.push_back({x, y}); }
        for (int w : moved) E.push_back({v, w});
        static unsigned char nl[NM]; static char seen[NM]; memset(seen, 0, m + 2);
        for (auto &e : E) { int L = abs(e.first - e.second); if (L < 1 || L > m || seen[L]) return; seen[L] = 1; nl[L] = min(e.first, e.second); }
        // tree check (connected)
        vector<int> p(m + 1); iota(p.begin(), p.end(), 0); function<int(int)> f = [&](int x) { return p[x] == x ? x : p[x] = f(p[x]); };
        for (auto &e : E) { int A = f(e.first), B = f(e.second); if (A == B) return; p[A] = B; }
        if (!embeds(m, nl)) return;
        string k(m + 1, 0); k[0] = (char)m; for (int L = 1; L <= m; L++) k[L] = nl[L];
        string h = "H u=" + to_string(u) + " v=" + to_string(v); for (int w : moved) h += " w=" + to_string(w);
        add(k, cur, h); };
    for (int u = 0; u <= m; u++) {
        for (int u1 : a[u]) { int v = 2 * u1 - u; if (v < 0 || v > m || v == u) continue; vector<char> in(m + 1, 0); branch(u, u1, in); if (in[v]) continue; apply(u, v, {u1}); }
        for (int i = 0; i < (int)a[u].size(); i++) for (int j = i + 1; j < (int)a[u].size(); j++) { int u1 = a[u][i], u2 = a[u][j]; int v = u1 + u2 - u; if (v < 0 || v > m || v == u) continue;
            vector<char> in(m + 1, 0); branch(u, u1, in); branch(u, u2, in); if (in[v]) continue; apply(u, v, {u1, u2}); } }
}
void expand(int id) {
    cur = id; const string k = keys[id]; m = (unsigned char)k[0]; for (int d = 1; d <= m; d++) lo[d] = k[d];
    for (int z = 0; z <= m + 1; z++) { byLo[z].clear(); byHi[z].clear(); }
    for (int d = 1; d <= m; d++) { hi_[d] = lo[d] + d; byLo[lo[d]].push_back(d); byHi[hi_[d]].push_back(d); }
    int left = N - 1 - m;
    curCost = cost[id];
    for (char c : MOVES) { stepCost = (c == 'L' || c == 'D') ? 0 : 1;
        if (c == 'L' && left >= 1) sweep(1, true, false);
        if (c == 'D' && left >= 2) sweep(2, true, false);
        if (c == 'T' && left >= 3) sweep(3, true, false);
        if (c == '4' && left >= 4) sweep(4, true, false);
        if (c == '5' && left >= 5) sweep(5, true, false);
        if (c == 'P' && left >= 2) sweep(2, false, true);
        if (c == 'E' && left >= 1) subdiv();
        if (c == 'H') transfer();
    }
}
void seeds(int s) { // all graceful labelled trees on s vertices (m = s-1) embedding in T
    int M = s - 1; vector<int> L(M + 1, 0);
    function<void(int)> rec = [&](int d) {
        if (d > M) { // tree test: connected
            vector<int> p(M + 1); iota(p.begin(), p.end(), 0); function<int(int)> f = [&](int x) { return p[x] == x ? x : p[x] = f(p[x]); };
            for (int e = 1; e <= M; e++) { int a = f(L[e]), b = f(L[e] + e); if (a == b) return; p[a] = b; }
            unsigned char nl[NM]; for (int e = 1; e <= M; e++) nl[e] = L[e]; if (!embeds(M, nl)) return;
            string k(M + 1, 0); k[0] = M; for (int e = 1; e <= M; e++) k[e] = L[e]; add(k, -1, "seed"); return; }
        for (int a = 0; a + d <= M; a++) { L[d] = a; rec(d + 1); } };
    rec(1);
}
int main(int argc, char **argv) {
    string mode = argc > 1 ? argv[1] : "count"; bool shapes = argc > 2 && string(argv[2]) == "SHAPES";
    if (getenv("MOVES")) MOVES = getenv("MOVES"); if (getenv("SEED")) SEED = atoi(getenv("SEED"));
    MINOR = MOVES.find('E') != string::npos; RELAX = getenv("RELAX") != nullptr; if (getenv("EXTMAX")) EXTMAX = atoi(getenv("EXTMAX")); bool forceGen = getenv("GENERIC") != nullptr;
    string line;
    while (getline(cin, line)) { istringstream is(line); string tag; if (!(is >> tag)) continue; vector<pair<int,int>> E; int u, v; N = 0;
        while (is >> u >> v) { E.push_back({u, v}); N = max(N, max(u, v) + 1); }
        for (int i = 0; i < N; i++) tadj[i].clear(); for (auto &e : E) { tadj[e.first].push_back(e.second); tadj[e.second].push_back(e.first); }
        int nb = 0, c = -1; for (int i = 0; i < N; i++) if (tadj[i].size() >= 3) { nb++; c = i; }
        isSpider = (nb == 1) && !forceGen; legsT.clear();
        if (isSpider) { for (int y : tadj[c]) { int p = c, x = y, len = 1; while (tadj[x].size() == 2) { int nx = tadj[x][0] == p ? tadj[x][1] : tadj[x][0]; p = x; x = nx; len++; } legsT.push_back(len); } sort(legsT.rbegin(), legsT.rend()); legsExact = legsT; if (RELAX) for (auto &x : legsT) x = N; }
        else buildCanonSet();
        keys.clear(); idxOf.clear(); par.clear(); how.clear(); cost.clear(); dq.clear(); finals = 0; firstFinal = -1; curCost = 0; stepCost = 0;
        auto T0 = chrono::steady_clock::now();
        seeds(SEED);
        bool stop = false; vector<char> done(0);
        while (!dq.empty() && !stop) { int q = dq.front(); dq.pop_front(); if ((int)done.size() < (int)keys.size()) done.resize(keys.size() * 2 + 16, 0);
            if (done[q] == 1 + 0 && false) continue; expand(q); if (mode == "build" && firstFinal >= 0) stop = true; }
        int best = INT_MAX; for (size_t i = 0; i < keys.size(); i++) if ((int)(unsigned char)keys[i][0] == N - 1 && (!RELAX || exactShape(N - 1, (const unsigned char *)keys[i].data()))) if (cost[i] < best) { best = cost[i]; firstFinal = i; }
        double el = chrono::duration<double>(chrono::steady_clock::now() - T0).count();
        printf("%s n=%d moves=%s seed=%d %s states=%zu finals=%ld built=%s minext=%d time=%.1f\n", tag.c_str(), N, MOVES.c_str(), SEED, mode.c_str(), keys.size(), finals, firstFinal >= 0 ? "yes" : (stop ? "?" : "no"), best == INT_MAX ? -1 : best, el);
        if (mode == "build" && firstFinal >= 0) { vector<int> ch; for (int x = firstFinal; x >= 0; x = par[x]) ch.push_back(x); reverse(ch.begin(), ch.end());
            printf("TREE %s\n", line.c_str() + tag.size() + 1);
            for (int x : ch) { printf("[ext %d] ", cost[x]); const string &k = keys[x]; int M = (unsigned char)k[0]; printf("%s | m=%d :", how[x].c_str(), M); for (int d = 1; d <= M; d++) printf(" %d-%d", (int)(unsigned char)k[d], (int)(unsigned char)k[d] + d); printf("\n"); }
            printf("END\n"); }
        if (getenv("DUMPALL")) for (auto &k : keys) { int M = (unsigned char)k[0]; printf("ST"); for (int d = 1; d <= M; d++) printf(" %d %d", (int)(unsigned char)k[d], (int)(unsigned char)k[d] + d); printf("\n"); }
        if (getenv("DUMPSHAPE") && isSpider) { set<vector<int>> wants; { string ds = getenv("DUMPSHAPE"); for (char &ch : ds) if (ch == ',') ch = ';'; istringstream all(ds); string part;
                while (getline(all, part, ';')) { istringstream ps(part); vector<int> w; int x; while (ps >> x) w.push_back(x); sort(w.begin(), w.end()); if (!w.empty()) wants.insert(w); } }
            for (auto &k : keys) { int M = (unsigned char)k[0]; int deg[NM]; vector<int> a[NM];
                for (int z = 0; z <= M; z++) deg[z] = 0; for (int d = 1; d <= M; d++) { int x = (unsigned char)k[d], y = x + d; a[x].push_back(y); a[y].push_back(x); deg[x]++; deg[y]++; }
                int cc = -1; for (int z = 0; z <= M; z++) if (deg[z] >= 3) cc = z; if (cc < 0) continue; vector<vector<int>> legs;
                for (int y : a[cc]) { vector<int> lg = {y}; int p = cc, x = y; while (deg[x] == 2) { int nx = a[x][0] == p ? a[x][1] : a[x][0]; p = x; x = nx; lg.push_back(x); } legs.push_back(lg); }
                sort(legs.begin(), legs.end(), [](const vector<int> &u, const vector<int> &w) { return u.size() < w.size(); });
                vector<int> L; for (auto &lg : legs) L.push_back(lg.size()); if (!wants.count(L)) continue;
                printf("DUMP m=%d centre=%d", M, cc); for (auto &lg : legs) { printf(" |"); for (int x : lg) printf(" %d", x); } printf("\n"); } }
        if (shapes && isSpider) { map<vector<int>, long> tab; for (auto &k : keys) { int M = (unsigned char)k[0]; static int deg[NM]; vector<int> a[NM];
                for (int z = 0; z <= M; z++) deg[z] = 0; for (int d = 1; d <= M; d++) { int x = (unsigned char)k[d], y = x + d; a[x].push_back(y); a[y].push_back(x); deg[x]++; deg[y]++; }
                int cc = -1; for (int z = 0; z <= M; z++) if (deg[z] >= 3) cc = z; vector<int> L;
                if (cc < 0) L = {M}; else { for (int y : a[cc]) { int p = cc, x = y, len = 1; while (deg[x] == 2) { int nx = a[x][0] == p ? a[x][1] : a[x][0]; p = x; x = nx; len++; } L.push_back(len); } sort(L.begin(), L.end()); }
                tab[L]++; }
            for (auto &t : tab) { printf("SHAPE"); for (int x : t.first) printf(" %d", x); printf(" : %ld\n", t.second); } }
        fflush(stdout);
    }
}
