// ordsearch.cpp (core shared with ldsearch.cpp) : fast randomised search for a build of a given tree from one edge by L moves (one-leaf insertion,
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
struct Mv { char kind; short g1, g2, pa, wa, pb, wb; int score; };
unordered_set<ull> dead; struct St; 
vector<Mv> chain; St deepest; int deepM = 0; vector<Mv> deepChain; double wt[NM]; double wmax = 1; int chainLast = -1; int ENDK = -1; int PCAP = 1000;

bool graceful(const St &s) {
    static char seen[NM]; memset(seen, 0, s.m + 2);
    for (int v = 0; v < n; v++) if (s.lab[v] >= 0) for (int y : adj[v]) if (y > v && s.lab[y] >= 0) {
        int L = abs(s.lab[v] - s.lab[y]); if (L < 1 || L > s.m || seen[L]) return false; seen[L] = 1; }
    return true;
}
void finish(St &t) { t.h = 0; for (int z = 0; z <= t.m; z++) t.h ^= zob[t.vert[z]][z]; }
void applyMv(const St &s, const Mv &mv, St &t) {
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
    if (s.m == n - 1) return true;
    if (dead.count(s.h)) return false;
    nodes++; maxdepth = max(maxdepth, depth); if (s.m > deepM) { deepM = s.m; deepest = s; deepChain = chain; }
    if (nodes > nodeLimit || ((nodes & 1023) == 0 && el() > CAP)) { cut_ = true; return false; }
    vector<Mv> mv; genL(s, &mv);
    size_t nL = mv.size();
    #define BUMP { for (int v = 0; v < n; v++) if (s.lab[v] >= 0 && s.rem[v] > 0) { wt[v] += 1; wmax = max(wmax, wt[v]); } }
    if (W >= 0 && !(HEUR == 3 && nL > 0)) genD(s, mv);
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
        ord.push_back({-sc, (int)i}); }
    sort(ord.begin(), ord.end());
    for (auto &o : ord) { const Mv &x = mv[o.second]; applyMv(s, x, t);
        if (!graceful(t)) { fprintf(stderr, "BUG: non-graceful child kind=%d\n", x.kind); exit(1); }
        chain.push_back(x); int saveLast = chainLast; chainLast = s.vert[x.pa]; if (dfs(t, depth + 1)) return true; chainLast = saveLast; chain.pop_back(); if (cut_) return false; }
    dead.insert(s.h); return false;
}
// ---- order search: a full arrival order is kept; the inner search only chooses gaps; a stranded vertex is moved earlier ----
vector<int> ord_; int par_[NM], pos_[NM]; int bestK; long inodes, ilimit; vector<Mv> bestChain; unordered_set<ull> idead;
bool inner(const St &s, int k) {
    int N = ord_.size(); if (k > bestK) { bestK = k; } if (k == N) return true;
    ull key = s.h * 1000003ULL + k; if (idead.count(key)) return false;
    if (++inodes > ilimit) return false;
    int w = ord_[k]; vector<Mv> all, mv; genL(s, &all); for (auto &x : all) if (x.wa == w) mv.push_back(x);
    if (W >= 0 && k + 1 < N && par_[ord_[k + 1]] != w) { int w2 = ord_[k + 1]; if (s.rem[par_[w]] > 0 && s.lab[par_[w2]] >= 0) { all.clear(); genD(s, all);
        for (auto &x : all) if ((x.wa == w && x.wb == w2) || (x.wa == w2 && x.wb == w)) mv.push_back(x); } }
    shuffle(mv.begin(), mv.end(), rng); St t;
    for (auto &x : mv) { applyMv(s, x, t); if (!graceful(t)) { fprintf(stderr, "BUG\n"); exit(1); }
        chain.push_back(x); if (inner(t, k + (x.kind ? 2 : 1))) return true; chain.pop_back(); if (inodes > ilimit) return false; }
    idead.insert(key); return false;
}
int main(int argc, char **argv) {
    CAP = atof(argv[1]); W = atoi(argv[2]); long ILIM = atol(argv[3]); HEUR = 4; long P1N = getenv("P1N") ? atol(getenv("P1N")) : 20000; int STALL = getenv("STALL") ? atoi(getenv("STALL")) : 400; ull seed = argc > 4 ? atoll(argv[4]) : 7; string cdir = argc > 5 ? argv[5] : "";
    rng.seed(seed); for (auto &r : zob) for (auto &x : r) x = rng();
    string line;
    while (getline(cin, line)) { istringstream is(line); string tag; is >> tag; vector<pair<int,int>> E; int u, v; n = 0;
        while (is >> u >> v) { E.push_back({u, v}); n = max(n, max(u, v) + 1); }
        for (int i = 0; i < n; i++) adj[i].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
        T0 = chrono::steady_clock::now(); long evals = 0; int restarts = 0, best = 0; bool built = false; pair<int,int> se;
        while (el() < CAP && !built) { restarts++;
            se = E[rng() % E.size()]; if (rng() & 1) swap(se.first, se.second);
            // phase 1: free-order search for P1 seconds; its deepest chain gives the arrival order, the rest is appended
            { vector<int> par(n, -1), order; order.push_back(se.first); par[se.first] = se.first; for (size_t i = 0; i < order.size(); i++) for (int y : adj[order[i]]) if (par[y] < 0) { par[y] = order[i]; order.push_back(y); }
              for (int i = 0; i < n; i++) sub_[i] = 1; for (int i = n - 1; i > 0; i--) sub_[par[order[i]]] += sub_[order[i]]; }
            ord_.clear(); vector<char> in(n, 0); in[se.first] = in[se.second] = 1; par_[se.first] = se.second; par_[se.second] = se.first;
            { St q; q.m = 1; for (int x = 0; x < n; x++) { q.lab[x] = -1; q.rem[x] = adj[x].size(); } q.lab[se.first] = 0; q.lab[se.second] = 1; q.vert[0] = se.first; q.vert[1] = se.second; q.rem[se.first]--; q.rem[se.second]--; finish(q);
              dead.clear(); deepM = 0; deepChain.clear(); chain.clear(); chainLast = -1; cut_ = false; nodes = 0; nodeLimit = P1N; double capSave = CAP; dfs(q, 1); CAP = capSave;
              if (q.m == 0) {} 
              if (!cut_ && deepM < n - 1 && false) {}
              if (deepM == 0) deepChain.clear();
              if ((int)chain.size() > 0 && deepM < n - 1 && !cut_) {}
              vector<Mv> src = chain.size() && !cut_ ? chain : deepChain; // chain is complete only when dfs returned true
              for (auto &x : src) { ord_.push_back(x.wa); in[x.wa] = 1; if (x.kind) { ord_.push_back(x.wb); in[x.wb] = 1; } } }
            { vector<int> fr; for (int a = 0; a < n; a++) if (in[a]) for (int y : adj[a]) if (!in[y]) fr.push_back(y);
              for (int a = 0; a < n; a++) if (in[a]) for (int y : adj[a]) if (in[y] && a != se.first && a != se.second) {}
              // parents
              vector<int> q2; q2.push_back(se.first); vector<char> seen(n, 0); seen[se.first] = 1; par_[se.first] = se.second; for (size_t i = 0; i < q2.size(); i++) for (int y : adj[q2[i]]) if (!seen[y]) { seen[y] = 1; if (!(q2[i] == se.first && y == se.second)) par_[y] = q2[i]; q2.push_back(y); }
              par_[se.second] = se.first;
              while (!fr.empty()) { size_t i = rng() % fr.size(); int x = fr[i]; fr[i] = fr.back(); fr.pop_back(); if (in[x]) continue; in[x] = 1; ord_.push_back(x); for (int y : adj[x]) if (!in[y]) fr.push_back(y); } }
            St s0; s0.m = 1; for (int x = 0; x < n; x++) { s0.lab[x] = -1; s0.rem[x] = adj[x].size(); }
            s0.lab[se.first] = 0; s0.lab[se.second] = 1; s0.vert[0] = se.first; s0.vert[1] = se.second; s0.rem[se.first]--; s0.rem[se.second]--; finish(s0);
            int cur = -1, stall = 0; int N = ord_.size();
            while (el() < CAP && stall < STALL) { vector<int> save = ord_;
                if (cur >= 0 && cur < N) { // move the stranded vertex (or a random one at/after the wall) earlier, not before its parent
                    int k = cur; if (rng() % 4 == 0) k = cur + rng() % min(3, N - cur);
                    int w = ord_[k]; int lo = 0; for (int i = 0; i < k; i++) if (ord_[i] == par_[w]) lo = i + 1;
                    if (lo < k) { int j = lo + rng() % (k - lo); if (rng() % 3 == 0) j = lo; ord_.erase(ord_.begin() + k); ord_.insert(ord_.begin() + j, w); } }
                bestK = 0; inodes = 0; ilimit = ILIM; idead.clear(); chain.clear(); evals++;
                bool r = inner(s0, 0);
                if (r) { built = true; break; }
                if (bestK >= cur) { if (bestK > cur) stall = 0; else stall++; cur = bestK; } else { ord_ = save; stall++; }
                best = max(best, cur); } }
        printf("%s n=%d W=%d ILIM=%ld status=%s time=%.2f evals=%ld restarts=%d best=%d/%d\n", tag.c_str(), n, W, ILIM, built ? "built" : "cap", el(), evals, restarts, built ? n - 2 : best, n - 2); fflush(stdout);
        if (built && cdir.size()) { FILE *f = fopen((cdir + "/" + tag + ".chain").c_str(), "w"); fprintf(f, "tree"); for (auto &e : E) fprintf(f, " %d %d", e.first, e.second); fprintf(f, "\nseed %d %d\n", se.first, se.second);
            for (auto &x : chain) { if (x.kind) fprintf(f, "D %d %d %d %d %d %d\n", x.g1, x.g2, x.pa, x.wa, x.pb, x.wb); else fprintf(f, "L %d %d %d\n", x.g1, x.pa, x.wa); } fclose(f); } }
}
