// zb.cpp : build a given tree T from one edge at a chosen vertex r, keeping label 0 on r throughout.
// A state is a graceful labelling of a subtree of T containing r, with lab[r] = 0.  Moves insert k new label points
// at gaps g1 <= ... <= gk, all >= 1 (gap g = slot just before old label g; g = m+1 is the right end), so label 0 never
// moves.  Old label z -> z + #{i : g_i <= z}; new labels X_i = g_i + (i-1).  An old bracket d straddling c_d new points
// becomes d + c_d (PROOF_IC2 Addendum 2); the result is graceful iff these are distinct and the new brackets take the
// k missing lengths.
//   L : one new leaf on an old vertex.            D : two new leaves on old vertices.
//   P : new vertex a on an old vertex, new leaf b on a.     T : three new leaves on old vertices (window g3-g1 <= W3).
// Search: randomised DFS, children ordered by fewest "orphans" (open vertices that are not L receivers), dead-state
// memo (Zobrist hash of the labelled subtree), restarts with growing node limit, overall time cap.
// Usage: ./zb MOVES CAP [SEED] [CHAINFILE] < lines "tag r u v u v ..."
// Output: tag n r MOVES status time nodes restarts maxm   (status built | exhausted | cap)
//   "exhausted" = full DFS finished with no build (with T: within the T window only).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
const int NM = 260;
int n, R, NT; bool RESERVE = false; vector<int> resX, resV; vector<int> adj[NM]; int NOISE = 0, PREFK = 0, HEUR = 0; long LIM0 = 200; double LIMG = 1.5;
bool useL, useD, useP, useT; int W3 = 12;
mt19937_64 rng; ull zob[NM][NM];
chrono::steady_clock::time_point T0; double CAP; long nodes, nodeLimit; bool cut_; int maxm;
double el() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
struct St { int m; short lab[NM], vert[NM], rem[NM]; ull h; };
struct Mv { char kind; char k; short X[3]; short w[3]; };   // new labels (new numbering) and new vertices
static int lo_[NM], hi_[NM];
void brackets(const St &s) {
    for (int v = 0; v < n; v++) if (s.lab[v] >= 0) for (int y : adj[v]) if (y > v && s.lab[y] >= 0) {
        int a = s.lab[v], b = s.lab[y]; if (a > b) swap(a, b); lo_[b - a] = a; hi_[b - a] = b; }
}
bool graceful(const St &s) {
    static char seen[NM]; memset(seen, 0, s.m + 2); int cnt = 0;
    for (int v = 0; v < n; v++) if (s.lab[v] >= 0) for (int y : adj[v]) if (y > v && s.lab[y] >= 0) {
        int L = abs(s.lab[v] - s.lab[y]); if (L < 1 || L > s.m || seen[L]) return false; seen[L] = 1; cnt++; }
    return cnt == s.m && s.lab[R] == 0;
}
void applyMv(const St &s, const Mv &mv, St &t) {
    t.m = s.m + mv.k;
    for (int v = 0; v < n; v++) { t.lab[v] = -1; t.rem[v] = s.rem[v]; }
    for (int z = 0; z <= s.m; z++) { int nz = z; for (int i = 0; i < mv.k; i++) if (z >= mv.X[i] - i) nz++; t.vert[nz] = s.vert[z]; t.lab[s.vert[z]] = nz; }
    for (int i = 0; i < mv.k; i++) { t.vert[mv.X[i]] = mv.w[i]; t.lab[mv.w[i]] = mv.X[i]; for (int y : adj[mv.w[i]]) t.rem[y]--; }
    t.h = 0; for (int z = 0; z <= t.m; z++) t.h ^= zob[t.vert[z]][z];
}
// L receivers; if out, emit L moves; returns number of distinct open vertices that are L receivers
int genL(const St &s, vector<Mv> *out) {
    int m = s.m; static long cnt[NM], sum[NM]; static char mark[NM];
    for (int g = 0; g <= m + 2; g++) cnt[g] = sum[g] = 0;
    brackets(s);
    for (int d = 1; d <= m; d++) { cnt[lo_[d] + 1]++; cnt[hi_[d] + 1]--; sum[lo_[d] + 1] += d; sum[hi_[d] + 1] -= d; }
    int mob = 0; if (!out) memset(mark, 0, n);
    long c = 0, sm = 0;
    for (int g = 0; g <= m + 1; g++) { c += cnt[g]; sm += sum[g];
        if (g == 0) continue;                                   // label 0 stays on r
        if (sm != c * (2 * m - c + 1) / 2) continue; int r = m + 1 - c;
        for (int side = 0; side < 2; side++) { int p = side ? g + r - 1 : g - r; if (p < 0 || p > m) continue; int u = s.vert[p]; if (s.rem[u] <= 0) continue;
            if (!out) { if (!mark[u]) { mark[u] = 1; mob++; } continue; }
            for (int w : adj[u]) if (s.lab[w] < 0) { Mv mv{'L', 1, {(short)g, 0, 0}, {(short)w, 0, 0}}; out->push_back(mv); } } }
    return mob;
}
static int stamp = 1, seenL[2 * NM];
// k-point check for gaps G[0..k-1]; fills missing lengths f (ascending). Uses lo_/hi_ (call brackets first).
bool kcheck(int m, int k, const int *G, int *f) {
    stamp++;
    for (int d = 1; d <= m; d++) { int c = 0; for (int i = 0; i < k; i++) c += (lo_[d] < G[i] && G[i] <= hi_[d]);
        int L = d + c; if (seenL[L] == stamp) return false; seenL[L] = stamp; }
    int j = 0; for (int L = 1; L <= m + k; L++) if (seenL[L] != stamp) { if (j >= k) return false; f[j++] = L; }
    return j == k;
}
inline int oldOf(int q, int k, const short *X) { int o = q; for (int i = 0; i < k; i++) if (q > X[i]) o--; return o; }
void genMulti(const St &s, vector<Mv> &out) {
    int m = s.m; brackets(s); int G[3], f[3];
    // Two-point check by sweep: for fixed g1, moving g2 one step right changes the crossing count only of brackets that
    // end at label g2 (lose one) or start at label g2 (gain one).  Keep a count per new length and the number of
    // collisions; a pair is valid iff there are none.  O(m) per g1 instead of O(m^2).
    static int byLo[NM], byHi[NM], nxLo[NM], nxHi[NM], cntL[NM + 4], curL[NM];
    if (useD || useP) { for (int z = 0; z <= m + 1; z++) byLo[z] = byHi[z] = 0;
        for (int d = m; d >= 1; d--) { nxLo[d] = byLo[lo_[d]]; byLo[lo_[d]] = d; nxHi[d] = byHi[hi_[d]]; byHi[hi_[d]] = d; } }
    if (useD || useP) for (int g1 = 1; g1 <= m + 1; g1++) { int dup = 0;
      for (int L = 0; L <= m + 3; L++) cntL[L] = 0;
      for (int d = 1; d <= m; d++) { curL[d] = d + 2 * (lo_[d] < g1 && g1 <= hi_[d]); if (cntL[curL[d]]++) dup++; }
      for (int g2 = g1; g2 <= m + 1; g2++) {
        if (g2 > g1) { int z = g2 - 1;
            for (int d = byHi[z]; d; d = nxHi[d]) { if (--cntL[curL[d]]) dup--; curL[d]--; if (cntL[curL[d]]++) dup++; }
            for (int d = byLo[z]; d; d = nxLo[d]) { if (--cntL[curL[d]]) dup--; curL[d]++; if (cntL[curL[d]]++) dup++; } }
        if (dup) continue;
        { int j = 0; for (int L = 1; L <= m + 2; L++) if (!cntL[L]) f[j++] = L; }
        G[0] = g1; G[1] = g2;
        short X[2] = {(short)g1, (short)(g2 + 1)}; int M = m + 2;
        auto isNew = [&](int q) { return q == X[0] || q == X[1]; };
        if (useD) for (int sw = 0; sw < 2; sw++) { int fx = f[sw], fy = f[1 - sw];
            for (int sx = -1; sx <= 1; sx += 2) for (int sy = -1; sy <= 1; sy += 2) {
                int nx = X[0] + sx * fx, ny = X[1] + sy * fy; if (nx < 0 || nx > M || ny < 0 || ny > M || isNew(nx) || isNew(ny)) continue;
                int u = s.vert[oldOf(nx, 2, X)], v = s.vert[oldOf(ny, 2, X)];
                if (s.rem[u] <= 0 || s.rem[v] <= 0 || (u == v && s.rem[u] < 2)) continue;
                for (int wa : adj[u]) if (s.lab[wa] < 0) for (int wb : adj[v]) if (s.lab[wb] < 0 && wb != wa) {
                    Mv mv{'D', 2, {X[0], X[1], 0}, {(short)wa, (short)wb, 0}}; out.push_back(mv); } } }
        if (useP) { int dXY = X[1] - X[0];
            for (int t = 0; t < 2; t++) if (f[t] == dXY) { int fo = f[1 - t];
                for (int ai = 0; ai < 2; ai++) { int A = X[ai], B = X[1 - ai];
                    for (int sx = -1; sx <= 1; sx += 2) { int q = A + sx * fo; if (q < 0 || q > M || isNew(q)) continue;
                        int u = s.vert[oldOf(q, 2, X)]; if (s.rem[u] <= 0) continue;
                        for (int a : adj[u]) if (s.lab[a] < 0) for (int b : adj[a]) if (b != u) {
                            Mv mv; mv.kind = 'P'; mv.k = 2; mv.X[0] = X[0]; mv.X[1] = X[1]; mv.X[2] = 0;
                            mv.w[ai] = a; mv.w[1 - ai] = b; mv.w[2] = 0; out.push_back(mv); } } } } }
    } }
    if (useT) for (int g1 = 1; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1 && g2 - g1 <= W3; g2++) for (int g3 = g2; g3 <= m + 1 && g3 - g1 <= W3; g3++) {
        G[0] = g1; G[1] = g2; G[2] = g3; if (!kcheck(m, 3, G, f)) continue;
        short X[3] = {(short)g1, (short)(g2 + 1), (short)(g3 + 2)}; int M = m + 3;
        int perm[3] = {0, 1, 2};
        do { for (int sg = 0; sg < 8; sg++) { int u[3]; bool ok = true;
                for (int i = 0; i < 3 && ok; i++) { int q = X[i] + ((sg >> i & 1) ? f[perm[i]] : -f[perm[i]]);
                    if (q < 0 || q > M || q == X[0] || q == X[1] || q == X[2]) { ok = false; break; } u[i] = s.vert[oldOf(q, 3, X)]; if (s.rem[u[i]] <= 0) ok = false; }
                if (!ok) continue;
                for (int a : adj[u[0]]) if (s.lab[a] < 0) for (int b : adj[u[1]]) if (s.lab[b] < 0 && b != a) for (int c : adj[u[2]]) if (s.lab[c] < 0 && c != a && c != b) {
                    Mv mv{'T', 3, {X[0], X[1], X[2]}, {(short)a, (short)b, (short)c}}; out.push_back(mv); } }
        } while (next_permutation(perm, perm + 3));
    }
}
long potential(const St &s) {   // sum over open vertices of label distance to the nearest L-receiver label
    int m = s.m; static long cnt[NM], sum[NM]; static int near_[NM];
    for (int g = 0; g <= m + 2; g++) cnt[g] = sum[g] = 0;
    brackets(s);
    for (int d = 1; d <= m; d++) { cnt[lo_[d] + 1]++; cnt[hi_[d] + 1]--; sum[lo_[d] + 1] += d; sum[hi_[d] + 1] -= d; }
    for (int z = 0; z <= m; z++) near_[z] = 1 << 20;
    long c = 0, sm = 0;
    for (int g = 0; g <= m + 1; g++) { c += cnt[g]; sm += sum[g]; if (g == 0 || sm != c * (2 * m - c + 1) / 2) continue; int r = m + 1 - c;
        if (g - r >= 0) near_[g - r] = 0; if (g + r - 1 <= m) near_[g + r - 1] = 0; }
    for (int z = 1; z <= m; z++) near_[z] = min(near_[z], near_[z - 1] + 1);
    for (int z = m - 1; z >= 0; z--) near_[z] = min(near_[z], near_[z + 1] + 1);
    long tot = 0; for (int z = 0; z <= m; z++) if (s.rem[s.vert[z]] > 0) tot += near_[z];
    return tot;
}
unordered_set<ull> dead; vector<Mv> chain; St deepest; int deepM = 0; long deepCnt = 0;
string CURTAG; int TREENO = 0, TREETOT = 0; double lastEmit = -1; bool LIVE = false;
void emitState(const St &s, const char *end_) {
    string e = "["; bool first = true;
    for (int v = 0; v < n; v++) if (s.lab[v] >= 0) for (int y : adj[v]) if (y > v && s.lab[y] >= 0) {
        int hl = 0; if (!chain.empty()) { const Mv &x = chain.back(); for (int i = 0; i < x.k; i++) if (x.w[i] == v || x.w[i] == y) hl = 1; }
        char buf[64]; snprintf(buf, 64, "%s[%d,%d,%d]", first ? "" : ",", (int)s.lab[v], (int)s.lab[y], hl); e += buf; first = false; }
    e += "]";
    fprintf(stderr, "{\"msg\":\"tree %d of %d (%d vertices): %d placed now, furthest so far %d; %ld positions tried, %.0f s\",\"done\":%d,\"total\":%d,\"edges\":%s%s%s%s}\n",
        TREENO, TREETOT, n, s.m + 1, maxm + 1, nodes, el(), s.m + 1, n, e.c_str(), end_ ? ",\"end\":\"" : "", end_ ? end_ : "", end_ ? "\"" : ""); fflush(stderr);
}
bool dfs(const St &s) {
    if (LIVE && (s.m == NT - 1 || (nodes & 31) == 0) && (s.m == NT - 1 || el() - lastEmit > 0.25)) { lastEmit = el(); emitState(s, s.m == NT - 1 ? "built" : nullptr); }
    if (s.m == NT - 1) return true;
    if (dead.count(s.h)) return false;
    nodes++; maxm = max(maxm, s.m); if (s.m > deepM) { deepM = s.m; deepest = s; deepCnt = 0; } if (s.m == deepM) deepCnt++;
    if (nodes > nodeLimit || ((nodes & 255) == 0 && el() > CAP)) { cut_ = true; return false; }
    vector<Mv> mv; if (useL) genL(s, &mv); genMulti(s, mv);
    vector<pair<long, int>> ord; St t;
    for (size_t i = 0; i < mv.size(); i++) { applyMv(s, mv[i], t);
        int mob = genL(t, nullptr); int open_ = 0; for (int v = 0; v < n; v++) if (t.lab[v] >= 0 && t.rem[v] > 0) open_++;
        long sc = -1000000L * (open_ - mob) + (long)(rng() % 1000) + (NOISE ? 1000000L * (long)(rng() % NOISE) : 0) + (PREFK ? PREFK * 1000000L * (mv[i].k - 1) : 0);
        if (HEUR == 1) sc = -1000L * potential(t) + (long)(rng() % 1000); else if (HEUR == 2) sc += -1000L * potential(t);
        ord.push_back({-sc, (int)i}); }
    sort(ord.begin(), ord.end());
    for (auto &o : ord) { const Mv &x = mv[o.second]; applyMv(s, x, t);
        if (!graceful(t)) { fprintf(stderr, "BUG: non-graceful child kind=%c\n", x.kind); exit(1); }
        chain.push_back(x); if (dfs(t)) return true; chain.pop_back(); if (cut_) return false; }
    dead.insert(s.h); return false;
}
int main(int argc, char **argv) {
    string MOVES = argv[1]; CAP = atof(argv[2]); ull seed = argc > 3 ? atoll(argv[3]) : 7; string cfile = argc > 4 ? argv[4] : "";
    useL = MOVES.find('L') != string::npos; useD = MOVES.find('D') != string::npos; useP = MOVES.find('P') != string::npos; useT = MOVES.find('T') != string::npos;
    if (getenv("W3")) W3 = atoi(getenv("W3")); RESERVE = getenv("RESERVE") != nullptr; if (getenv("HEUR")) HEUR = atoi(getenv("HEUR")); if (getenv("NOISE")) NOISE = atoi(getenv("NOISE")); if (getenv("PREFK")) PREFK = atoi(getenv("PREFK"));
    if (getenv("LIM0")) LIM0 = atol(getenv("LIM0")); if (getenv("LIMG")) LIMG = atof(getenv("LIMG"));
    rng.seed(seed); for (auto &r : zob) for (auto &x : r) x = rng();
    FILE *cf = cfile.size() ? fopen(cfile.c_str(), "a") : nullptr;
    string line;
    while (getline(cin, line)) { if (line.empty()) continue; istringstream is(line); string tag; is >> tag >> R; vector<pair<int,int>> E; int u, v; n = 0;
        while (is >> u >> v) { E.push_back({u, v}); n = max(n, max(u, v) + 1); }
        for (int i = 0; i < n; i++) adj[i].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
        // RESERVE: leaves of r are always addable last (gap m+1); if r is then a leaf with neighbour x, leaves of x are
        // addable just before them (gap 1, while r is a leaf).  Search the reduced tree, then append those L moves.
        resX.clear(); resV.clear(); NT = n;
        if (RESERVE) { auto isLeaf = [&](int w) { return adj[w].size() == 1; };
            for (int y : adj[R]) if (isLeaf(y)) resV.push_back(y);
            if (resV.size() == adj[R].size()) resV.pop_back();
            vector<int> keep; for (int y : adj[R]) if (find(resV.begin(), resV.end(), y) == resV.end()) keep.push_back(y);
            if (keep.size() == 1) { int x = keep[0]; for (int y : adj[x]) if (y != R && isLeaf(y)) resX.push_back(y); }
            vector<char> gone(n, 0); for (int w : resV) gone[w] = 1; for (int w : resX) gone[w] = 1;
            for (int i = 0; i < n; i++) { vector<int> a; for (int y : adj[i]) if (!gone[y] && !gone[i]) a.push_back(y); adj[i] = a; }
            NT = n - resV.size() - resX.size(); }
        TREENO++; lastEmit = -1; LIVE = getenv("LIVE") != nullptr; if (getenv("TREETOT")) TREETOT = atoi(getenv("TREETOT"));
        dead.clear(); deepM = 0; deepCnt = 0; T0 = chrono::steady_clock::now(); nodes = 0; maxm = 0; int restarts = 0; bool built = false, exhausted = false; long lim = LIM0;
        St s0; int startX = -1;
        while (!built && !exhausted && el() < CAP) {
            // start: r at 0, one neighbour x at 1 (each restart picks a random neighbour)
            startX = adj[R][rng() % adj[R].size()];
            s0.m = 1; for (int i = 0; i < n; i++) { s0.lab[i] = -1; s0.rem[i] = adj[i].size(); }
            s0.lab[R] = 0; s0.vert[0] = R; s0.lab[startX] = 1; s0.vert[1] = startX;
            for (int y : adj[R]) s0.rem[y]--; for (int y : adj[startX]) s0.rem[y]--;
            s0.h = zob[R][0] ^ zob[startX][1];
            chain.clear(); nodeLimit = lim; cut_ = false;
            // dead states stay valid across restarts (they do not depend on the path), so keep them
            if (dfs(s0)) built = true;
            else if (!cut_) { // that start edge is exhausted; are all start edges? try each in turn once
                bool all = true; for (int x : adj[R]) { if (x == startX) continue;
                    s0.m = 1; for (int i = 0; i < n; i++) { s0.lab[i] = -1; s0.rem[i] = adj[i].size(); }
                    s0.lab[R] = 0; s0.vert[0] = R; s0.lab[x] = 1; s0.vert[1] = x; for (int y : adj[R]) s0.rem[y]--; for (int y : adj[x]) s0.rem[y]--;
                    s0.h = zob[R][0] ^ zob[x][1]; chain.clear(); cut_ = false; nodeLimit = LONG_MAX;
                    if (dfs(s0)) { built = true; startX = x; break; } if (cut_) { all = false; break; } }
                if (!built && all) exhausted = true; }
            restarts++; lim = (long)(lim * LIMG) + (LIMG > 1 ? 100 : 0); rng.seed(seed + restarts * 7919);
        }
        if (built && RESERVE) { int m = NT - 1;
            for (int w : resX) { Mv mv{'L', 1, {1, 0, 0}, {(short)w, 0, 0}}; chain.push_back(mv); m++; }
            for (int w : resV) { Mv mv{'L', 1, {(short)(m + 1), 0, 0}, {(short)w, 0, 0}}; chain.push_back(mv); m++; } }
        if (RESERVE) { for (int i = 0; i < n; i++) adj[i].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); } }
        const char *st = built ? "built" : exhausted ? "exhausted" : "cap";
        if (LIVE && !built) { fprintf(stderr, "{\"msg\":\"tree %d of %d (%d vertices): %s after %.0f s; furthest reached %d of %d vertices\",\"done\":%d,\"total\":%d,\"end\":\"%s\"}\n", TREENO, TREETOT, n, exhausted ? "no build exists with these moves" : "undecided at the time limit", el(), maxm + 1, n, maxm + 1, n, exhausted ? "stranded" : "cap"); fflush(stderr); }
        printf("%s %d %d %s %s %.2f %ld %d %d\n", tag.c_str(), n, R, MOVES.c_str(), st, el(), nodes, restarts, built ? n - 1 : maxm); fflush(stdout);
        if (!built && getenv("DUMP")) { St &d = deepest; printf("  deepest m=%d (seen %ld states at this depth); missing:", d.m, deepCnt);
            for (int v = 0; v < n; v++) if (d.lab[v] < 0) { int p = -1; for (int y : adj[v]) if (d.lab[y] >= 0) p = y; printf(" v%d(par %d lab %d)", v, p, p >= 0 ? d.lab[p] : -1); }
            vector<Mv> L; genL(d, &L); printf("; L-gaps:"); set<int> gs; for (auto &x : L) gs.insert(x.X[0]); for (int g : gs) printf(" %d", g);
            brackets(d); printf("; receivers of every L-usable gap (any vertex):"); for (int g = 1; g <= d.m + 1; g++) { int c = 0, sm = 0; for (int e = 1; e <= d.m; e++) if (lo_[e] < g && g <= hi_[e]) { c++; sm += e; }
                if (sm == c * (2 * d.m - c + 1) / 2) { int r = d.m + 1 - c; printf(" g%d:k%d->{%d,%d}", g, r, g - r, g + r - 1); } } printf("\n"); }
        if (built && cf) { fprintf(cf, "TREE %s %d %d", tag.c_str(), n, R); for (auto &e : E) fprintf(cf, " %d %d", e.first, e.second);
            fprintf(cf, "\nSTART %d %d\n", R, startX);
            for (auto &x : chain) { fprintf(cf, "%c", x.kind); for (int i = 0; i < x.k; i++) fprintf(cf, " %d:%d", x.X[i], x.w[i]); fprintf(cf, "\n"); }
            fprintf(cf, "END\n"); fflush(cf); }
    }
}
