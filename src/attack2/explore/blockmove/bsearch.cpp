// bsearch.cpp : ldsearch.cpp (search2) plus block moves B / B* with path blocks (item 4 of blockmove).
//   B at gap g with block size b: the lengths NOT crossing g must be {b, 2b, ..., kb} (k >= 0; k = 0 is Move B, k >= 1
//   is B*), the block is an L+D-buildable graceful path (paths_all.txt from pathgrow.py) laid along unplaced vertices
//   starting at a child w of a placed vertex u, and the connector u-w has length (k+1)b. env BSTAR=0 allows k = 0 only;
//   BMAX = largest block (default 40); BFIRST=1 tries B moves before L/D. Every child is re-checked from the definition.
// ldsearch.cpp : fast randomised search for a build of a given tree from one edge by L moves (one-leaf insertion,
// Lemma IC) and D moves (two-leaf insertion, Lemma IC2) of width g2-g1 <= W.
// L moves are generated in O(m) per state: gap g is usable iff the lengths crossing it are the top c ones, tested by
// count and sum (difference arrays). Every placement reached is re-checked from the definition (all lengths distinct).
// Usage: ./ldsearch CAP_SECONDS W HEUR [SEED] [CHAINDIR] < trees      (lines "tag u v u v ...")
//   W = -1: L only.  HEUR: 0 random order, 1 mobility order, 2 mobility + L before D.
// Output: tag n status=built|cap|exhausted time nodes restarts maxdepth
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
const int NM = 420;
int n, W, HEUR; double CAP; vector<int> adj[NM]; int sub_[NM];
mt19937_64 rng;
chrono::steady_clock::time_point T0; long nodes, nodeLimit; bool cut_; int maxdepth;
double el() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
ull zob[NM][NM];
struct St { int m; short lab[NM], vert[NM], rem[NM]; ull h; };
struct Mv { char kind; short g1, g2, pa, wa, pb, wb; int score; vector<short> bv, bq; };
string curtag; vector<vector<int>> PATHS[64][64]; int BMAX = 40, BSTAR = 1, BFIRST = 0, PATHLIM = 6, SEQLIM = 2; long nB = 0;
unordered_set<ull> dead; struct St; 
vector<Mv> chain; St deepest; int deepM = 0; double wt[NM]; double wmax = 1; int chainLast = -1; int ENDK = -1; bool COUNT = false; unordered_set<ull> finals; int PCAP = 1000;

bool graceful(const St &s) {
    static char seen[NM]; memset(seen, 0, s.m + 2);
    for (int v = 0; v < n; v++) if (s.lab[v] >= 0) for (int y : adj[v]) if (y > v && s.lab[y] >= 0) {
        int L = abs(s.lab[v] - s.lab[y]); if (L < 1 || L > s.m || seen[L]) return false; seen[L] = 1; }
    return true;
}
void finish(St &t) { t.h = 0; for (int z = 0; z <= t.m; z++) t.h ^= zob[t.vert[z]][z]; }
void applyMv(const St &s, const Mv &mv, St &t) {
    if (mv.kind == 2) { int b = mv.bv.size(); t.m = s.m + b;
        for (int v = 0; v < n; v++) { t.lab[v] = -1; t.rem[v] = s.rem[v]; }
        for (int z = 0; z <= s.m; z++) { int nz = z + (z >= mv.g1 ? b : 0); t.vert[nz] = s.vert[z]; t.lab[s.vert[z]] = nz; }
        for (int i = 0; i < b; i++) { int v = mv.bv[i], X = mv.g1 + mv.bq[i]; t.vert[X] = v; t.lab[v] = X; for (int y : adj[v]) t.rem[y]--; }
        finish(t); return; }
    int add = mv.kind ? 2 : 1; t.m = s.m + add;
    for (int v = 0; v < n; v++) { t.lab[v] = -1; t.rem[v] = s.rem[v]; }
    for (int z = 0; z <= s.m; z++) { int nz = z + (z >= mv.g1) + (mv.kind && z >= mv.g2); t.vert[nz] = s.vert[z]; t.lab[s.vert[z]] = nz; }
    int X = mv.g1; t.vert[X] = mv.wa; t.lab[mv.wa] = X;
    for (int y : adj[mv.wa]) t.rem[y]--;
    if (mv.kind) { int Y = mv.g2 + 1; t.vert[Y] = mv.wb; t.lab[mv.wb] = Y; for (int y : adj[mv.wb]) t.rem[y]--; }
    finish(t);
}
// lo/hi of each length
static int lo_[NM], hi_[NM];
void brackets(const St &s) {
    for (int v = 0; v < n; v++) if (s.lab[v] >= 0) for (int y : adj[v]) if (y > v && s.lab[y] >= 0) {
        int a = s.lab[v], b = s.lab[y]; if (a > b) swap(a, b); lo_[b - a] = a; hi_[b - a] = b; }
}
// receivers: list of (gap, old label). Returns via out as moves when emit, else counts distinct needy receiver vertices.
int genL(const St &s, vector<Mv> *out) {
    int m = s.m; static long cnt[NM], sum[NM]; static char mark[NM];
    for (int g = 0; g <= m + 2; g++) cnt[g] = sum[g] = 0;
    brackets(s);
    for (int d = 1; d <= m; d++) { cnt[lo_[d] + 1]++; cnt[hi_[d] + 1]--; sum[lo_[d] + 1] += d; sum[hi_[d] + 1] -= d; }
    int mob = 0; if (!out) memset(mark, 0, n);
    long c = 0, sm = 0;
    for (int g = 0; g <= m + 1; g++) { c += cnt[g]; sm += sum[g];
        if (sm != c * (2 * m - c + 1) / 2) continue; int r = m + 1 - c;
        for (int side = 0; side < 2; side++) { int p = side ? g + r - 1 : g - r; if (p < 0 || p > m) continue; int u = s.vert[p]; if (s.rem[u] <= 0) continue;
            if (!out) { if (!mark[u]) { mark[u] = 1; mob++; } continue; }
            for (int w : adj[u]) if (s.lab[w] < 0) out->push_back({0, (short)g, (short)g, (short)p, (short)w, -1, -1, 0}); } }
    return mob;
}
void genD(const St &s, vector<Mv> &out) {
    int m = s.m; static int c[NM]; brackets(s);
    int Wd = (n - 1 - m <= ENDK) ? m : W;
    for (int g1 = 1; g1 <= m; g1++) for (int g2 = g1; g2 <= m && g2 - g1 <= Wd; g2++) {
        for (int d = 1; d <= m; d++) c[d] = (lo_[d] < g1 && g1 <= hi_[d]) + (lo_[d] < g2 && g2 <= hi_[d]);
        int a = 0; while (a < m && c[a + 1] == 0) a++;
        int i = a + 1, b = 0; bool ok = true;
        while (i <= m) { if (c[i] == 1) i++; else if (c[i] == 2 && i + 1 <= m && c[i + 1] == 0) i += 2;
            else if (c[i] == 2) { for (int j = i; j <= m; j++) if (c[j] != 2) ok = false; b = m - i + 1; break; } else { ok = false; break; } }
        if (!ok) continue; int f1 = a + 1, f2 = m - b + 2; if (f1 == f2) continue;
        int X = g1, Y = g2 + 1;
        for (int sw = 0; sw < 2; sw++) { int fx = sw ? f2 : f1, fy = sw ? f1 : f2;
            for (int sx = -1; sx <= 1; sx += 2) for (int sy = -1; sy <= 1; sy += 2) {
                int nx = X + sx * fx, ny = Y + sy * fy; if (nx < 0 || nx > m + 2 || ny < 0 || ny > m + 2 || nx == Y || ny == X || nx == X || ny == Y) continue;
                int px = nx < X ? nx : (nx < Y ? nx - 1 : nx - 2), py = ny < X ? ny : (ny < Y ? ny - 1 : ny - 2);
                int u = s.vert[px], v = s.vert[py]; if (s.rem[u] <= 0 || s.rem[v] <= 0 || (u == v && s.rem[u] < 2)) continue;
                for (int wa : adj[u]) if (s.lab[wa] < 0) for (int wb : adj[v]) if (s.lab[wb] < 0 && wb != wa)
                    out.push_back({1, (short)g1, (short)g2, (short)px, (short)wa, (short)py, (short)wb, 0}); } } }
}
// block moves with path blocks
void pathsFrom(const St &s, int prev, int v, int b, vector<int> &cur, vector<vector<int>> &out) {
    cur.push_back(v);
    if ((int)cur.size() == b) out.push_back(cur);
    else { vector<int> nb; for (int y : adj[v]) if (y != prev && s.lab[y] < 0) nb.push_back(y);
        shuffle(nb.begin(), nb.end(), rng);
        for (int y : nb) { if ((int)out.size() >= PATHLIM) break; pathsFrom(s, v, y, b, cur, out); } }
    cur.pop_back();
}
void genB(const St &s, vector<Mv> &out) {
    int m = s.m; brackets(s); int left = n - 1 - m; static int N[NM];
    for (int g = 0; g <= m + 1; g++) {
        int k = 0; for (int d = 1; d <= m; d++) if (!(lo_[d] < g && g <= hi_[d])) N[k++] = d;
        int bl = 2, bh = min(BMAX, left);
        if (k > 0) { if (!BSTAR) continue; int b = N[0]; bool ok = b >= 2; for (int j = 0; j < k && ok; j++) if (N[j] != (j + 1) * b) ok = false; if (!ok) continue; bl = bh = b; if (b > min(BMAX, left)) continue; }
        for (int b = bl; b <= bh; b++) { int L = (k + 1) * b;
            for (int X = 0; X <= m; X++) { int u = s.vert[X]; if (s.rem[u] <= 0) continue;
                int y = X <= g - 1 ? X + L - g : X - g - k * b; if (y < 0 || y >= b) continue;
                if (X <= g - 1 && g + y - X != L) continue; if (X >= g && X + b - (g + y) != L) continue;
                auto &seqs = PATHS[b][y]; if (seqs.empty()) continue;
                for (int w : adj[u]) if (s.lab[w] < 0) { vector<vector<int>> ps; vector<int> cur; pathsFrom(s, u, w, b, cur, ps);
                    for (auto &p : ps) for (int r = 0; r < SEQLIM && r < (int)seqs.size(); r++) { auto &q = seqs[rng() % seqs.size()];
                        Mv mv{2, (short)g, (short)y, (short)X, (short)w, (short)X, (short)w, 0};
                        for (int i = 0; i < b; i++) { mv.bv.push_back(p[i]); mv.bq.push_back(q[i]); } out.push_back(mv); } } } } }
}
// sum over needy placed vertices of the label distance to the nearest receiver position (0 if it is a receiver)
long potential(const St &s) {
    int m = s.m; static long cnt[NM], sum[NM]; static int near_[NM];
    for (int g = 0; g <= m + 2; g++) cnt[g] = sum[g] = 0;
    brackets(s);
    for (int d = 1; d <= m; d++) { cnt[lo_[d] + 1]++; cnt[hi_[d] + 1]--; sum[lo_[d] + 1] += d; sum[hi_[d] + 1] -= d; }
    for (int z = 0; z <= m; z++) near_[z] = 1 << 20;
    long c = 0, sm = 0;
    for (int g = 0; g <= m + 1; g++) { c += cnt[g]; sm += sum[g]; if (sm != c * (2 * m - c + 1) / 2) continue; int r = m + 1 - c;
        if (g - r >= 0) near_[g - r] = 0; if (g + r - 1 <= m) near_[g + r - 1] = 0; }
    for (int z = 1; z <= m; z++) near_[z] = min(near_[z], near_[z - 1] + 1);
    for (int z = m - 1; z >= 0; z--) near_[z] = min(near_[z], near_[z + 1] + 1);
    long tot = 0; for (int z = 0; z <= m; z++) if (s.rem[s.vert[z]] > 0) tot += min(near_[z], PCAP);
    return tot;
}
bool dfs(const St &s, int depth) {
    if (s.m == n - 1) { if (COUNT) { finals.insert(s.h); return false; } return true; }
    if (dead.count(s.h)) return false;
    nodes++; maxdepth = max(maxdepth, depth); if (s.m > deepM) { deepM = s.m; deepest = s; }
    if (nodes > nodeLimit || ((nodes & 1023) == 0 && el() > CAP)) { cut_ = true; return false; }
    vector<Mv> mv; genL(s, &mv);
    size_t nL = mv.size();
    #define BUMP { for (int v = 0; v < n; v++) if (s.lab[v] >= 0 && s.rem[v] > 0) { wt[v] += 1; wmax = max(wmax, wt[v]); } }
    if (W >= 0 && !(HEUR == 3 && nL > 0)) genD(s, mv);
    size_t nLD = mv.size(); genB(s, mv);
    if (mv.empty()) BUMP
    vector<pair<long, int>> ord; St t;
    for (size_t i = 0; i < mv.size(); i++) { long sc = rng() % 1000;
        if (HEUR >= 1) { applyMv(s, mv[i], t); int mob = genL(t, nullptr); int steps = mv[i].kind ? 2 : 1;
            int open_ = 0; for (int v = 0; v < n; v++) if (t.lab[v] >= 0 && t.rem[v] > 0) open_++;
            if (HEUR <= 3) { sc += 1000L * (100 * mob + sub_[mv[i].wa] + (mv[i].kind ? sub_[mv[i].wb] : 0)); if (HEUR == 2 && mv[i].kind) sc -= 1000000; }
            else if (HEUR == 4) sc += -1000000L * (open_ - mob);            // fewest orphans (open vertices that are not receivers)
            else if (HEUR == 5) sc += -1000000L * (open_ - mob) - 1000L * open_; // then fewest open vertices
            else if (HEUR == 6) sc += -1000000L * (open_ - mob) + 1000L * mob;
            else if (HEUR >= 7) { int u = s.vert[mv[i].pa]; double w = wt[u]; if (mv[i].kind) w = max(w, wt[s.vert[mv[i].pb]]); long wr = (long)(999 * w / wmax);
                if (HEUR == 7) sc += -1000000L * (open_ - mob) + 1000L * wr; else if (HEUR == 8) sc += 1000000L * wr - 1000L * (open_ - mob); else sc += 1000L * wr; }
            if (HEUR == 14) sc += -1000L * potential(t); else if (HEUR == 15) sc += -1000000L * (open_ - mob) - 1000L * potential(t);
            if (HEUR >= 10 && HEUR <= 13) { int last = chain.empty() ? -1 : s.vert[0] * 0 + chainLast; int u = s.vert[mv[i].pa]; bool same = (u == last) || (mv[i].kind && s.vert[mv[i].pb] == last);
                bool leafchild = adj[mv[i].wa].size() == 1 && (!mv[i].kind || adj[mv[i].wb].size() == 1);
                if (HEUR == 10) sc += -1000000L * (open_ - mob) + (same ? 500000 : 0);
                else if (HEUR == 11) sc += (same ? 100000000L : 0) - 1000000L * (open_ - mob);
                else if (HEUR == 12) sc += (leafchild ? 100000000L : 0) - 1000000L * (open_ - mob);
                else if (HEUR == 13) sc += (leafchild ? 100000000L : 0) + (same ? 50000000L : 0) - 1000000L * (open_ - mob); }
            (void)steps; }
        if (BFIRST && mv[i].kind == 2) sc += 1000000000000L; (void)nLD;
        ord.push_back({-sc, (int)i}); }
    sort(ord.begin(), ord.end());
    for (auto &o : ord) { const Mv &x = mv[o.second]; applyMv(s, x, t);
        if (!graceful(t)) { fprintf(stderr, "BUG: non-graceful child kind=%d\n", x.kind); exit(1); }
        if (getenv("PROG") && (nodes % 4000) == 0) { printf("{\"msg\": \"blockmove bsearch %s m=%d B-moves-in-chain=%ld\", \"done\": %d, \"total\": %d, \"edges\": [", curtag.c_str(), t.m, nB, t.m, n - 1);
            bool first = true; for (int v = 0; v < n; v++) if (t.lab[v] >= 0) for (int yy : adj[v]) if (yy > v && t.lab[yy] >= 0) { printf("%s[%d,%d,%d]", first ? "" : ",", t.lab[v], t.lab[yy], (x.kind == 2 && find(x.bv.begin(), x.bv.end(), v) != x.bv.end() && find(x.bv.begin(), x.bv.end(), yy) != x.bv.end()) ? 1 : 0); first = false; }
            printf("]}\n"); fflush(stdout); }
        chain.push_back(x); nB += x.kind == 2; int saveLast = chainLast; chainLast = s.vert[x.pa]; if (dfs(t, depth + 1)) return true; chainLast = saveLast; nB -= chain.back().kind == 2; chain.pop_back(); if (cut_) return false; }
    dead.insert(s.h); return false;
}
int main(int argc, char **argv) {
    if (getenv("BMAX")) BMAX = atoi(getenv("BMAX")); if (getenv("BSTAR")) BSTAR = atoi(getenv("BSTAR")); if (getenv("BFIRST")) BFIRST = atoi(getenv("BFIRST"));
    { FILE *pf = fopen(getenv("PATHS") ? getenv("PATHS") : "paths_all.txt", "r"); char buf[4096];
      while (pf && fgets(buf, sizeof buf, pf)) { istringstream is(buf); int c; is >> c; vector<int> q; int z; while (is >> z) q.push_back(z); if (c < 64) PATHS[c][q[0]].push_back(q); } if (pf) fclose(pf); }
    CAP = atof(argv[1]); W = atoi(argv[2]); HEUR = atoi(argv[3]); ull seed = argc > 4 ? atoll(argv[4]) : 7; string cdir = argc > 5 ? argv[5] : "";
    if (getenv("ENDK")) ENDK = atoi(getenv("ENDK")); if (getenv("PCAP")) PCAP = atoi(getenv("PCAP")); COUNT = getenv("COUNT") != nullptr; rng.seed(seed); for (auto &r : zob) for (auto &x : r) x = rng();
    string line;
    while (getline(cin, line)) { istringstream is(line); string tag; is >> tag; vector<pair<int,int>> E; int u, v; n = 0;
        curtag = tag; while (is >> u >> v) { E.push_back({u, v}); n = max(n, max(u, v) + 1); }
        for (int i = 0; i < n; i++) adj[i].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
        dead.clear(); finals.clear(); deepM = 0; for (int i = 0; i < n; i++) wt[i] = 0; wmax = 1; T0 = chrono::steady_clock::now(); nodes = 0; maxdepth = 0; long total = 0; int restarts = 0; bool built = false, exhausted = false; long lim = 2000;
        St s0; pair<int,int> se;
        bool EXACT = getenv("EXACT") != nullptr; size_t ei = 0;
        while (el() < CAP) { if (EXACT) { if (ei == 2 * E.size()) { exhausted = true; break; } se = E[ei / 2]; if (ei & 1) swap(se.first, se.second); ei++; lim = LONG_MAX / 4; } else { se = E[rng() % E.size()]; if (rng() & 1) swap(se.first, se.second); }
            // subtree sizes seen from the seed edge (used only for ordering)
            { vector<int> par(n, -1), order; order.push_back(se.first); par[se.first] = se.first; for (size_t i = 0; i < order.size(); i++) for (int y : adj[order[i]]) if (par[y] < 0) { par[y] = order[i]; order.push_back(y); }
              for (int i = 0; i < n; i++) sub_[i] = 1; for (int i = n - 1; i > 0; i--) sub_[par[order[i]]] += sub_[order[i]]; }
            s0.m = 1; for (int x = 0; x < n; x++) { s0.lab[x] = -1; s0.rem[x] = adj[x].size(); }
            s0.lab[se.first] = 0; s0.lab[se.second] = 1; s0.vert[0] = se.first; s0.vert[1] = se.second; s0.rem[se.first]--; s0.rem[se.second]--; finish(s0);
            chain.clear(); chainLast = -1; cut_ = false; nodes = 0; nodeLimit = lim;
            bool r = dfs(s0, 1); total += nodes; restarts++;
            if (r) { built = true; break; }
            if (EXACT && cut_) break;
            lim = lim + lim / 4; }
        if (COUNT) printf("%s finals=%zu\n", tag.c_str(), finals.size());
        printf("%s n=%d W=%d H=%d status=%s time=%.2f nodes=%ld restarts=%d maxdepth=%d Bmoves=%d deepest_m=%d\n", tag.c_str(), n, W, HEUR, built ? "built" : (exhausted ? "exhausted" : "cap"), el(), total, restarts, maxdepth, built ? (int)count_if(chain.begin(), chain.end(), [](const Mv &x) { return x.kind == 2; }) : -1, deepM); fflush(stdout);
        if (!built && getenv("DUMP")) { const St &d = deepest; int m = d.m; brackets(d); printf("  deepest m=%d\n  labels(vertex:rem):", m);
            for (int z = 0; z <= m; z++) printf(" %d%s", d.rem[d.vert[z]], ""); printf("\n  usable gaps (g,r,recvL rem,recvR rem):");
            for (int g = 0; g <= m + 1; g++) { long c = 0, sm = 0; for (int dd = 1; dd <= m; dd++) if (lo_[dd] < g && g <= hi_[dd]) { c++; sm += dd; }
                if (sm != c * (2 * m - c + 1) / 2) continue; int r = m + 1 - c; int p1 = g - r, p2 = g + r - 1;
                printf(" (%d,%d,%d,%d)", g, r, p1 >= 0 ? d.rem[d.vert[p1]] : -1, p2 <= m ? d.rem[d.vert[p2]] : -1); } printf("\n"); }
        if (built && cdir.size()) { FILE *f = fopen((cdir + "/" + tag + ".chain").c_str(), "w"); fprintf(f, "tree"); for (auto &e : E) fprintf(f, " %d %d", e.first, e.second); fprintf(f, "\nseed %d %d\n", se.first, se.second);
            for (auto &x : chain) { if (x.kind == 2) { fprintf(f, "B %d %d %d", x.g1, x.pa, x.g2); for (size_t i = 0; i < x.bv.size(); i++) fprintf(f, " %d %d", x.bv[i], x.bq[i]); fprintf(f, "\n"); } else if (x.kind) fprintf(f, "D %d %d %d %d %d %d\n", x.g1, x.g2, x.pa, x.wa, x.pb, x.wb); else fprintf(f, "L %d %d %d\n", x.g1, x.pa, x.wa); } fclose(f); } }
}
