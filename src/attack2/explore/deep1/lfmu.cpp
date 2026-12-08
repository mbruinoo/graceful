// lfind.cpp : witness finder for builds of a target tree T by several MOVE TYPES (generalises
// ../large2/wfind.cpp, which has leaf insertion only).  Randomised DFS with restarts, memo of dead states,
// wall-clock cap.  Every intermediate placement is graceful; every step is checked directly.
//
// Moves (flags in MOVES, e.g. "L", "LS", "LP", "LD", "LPD", "LSPD"):
//   L  leaf insertion (README §15 Lemma IC): one new point at gap g, one new edge to an old vertex.
//   S  subdivision: one new point x at gap g, an old edge u-v replaced by u-x, x-v.
//      (Lemma SUB in REPORT.md: only x outside the bracket u..v can work.)
//   P  pendant 2-path: two new points x, y at once, edges t-x, x-y (t old).
//   D  double leaf: two new points x, y at once, edges t1-x, t2-y (t1, t2 old, possibly equal).
// Embedding.  The current tree S is mapped into T: vertices to vertices, each edge of S to a path of T
// whose interior vertices have degree 2 in T and are not images (a "bare" segment).  With S off every
// edge maps to an edge, as in wfind.  The build is complete when all n vertices are images.
//
// Usage: ./lfind MOVES CAP [SEEDFILE] < trees   (lines "<tag> a-b a-b ..."; SEEDFILE as in wfind: start from
//        each seed placement, embedded edge-to-edge in every way, seeds in file order, time shared).
// Output: "<tag> n=.. status=found|notfound|exhausted-none time=.. nL=.. nS=.. nP=.. nD=.. start=.. steps=.."
//   steps: one per move, "K:g1[/g2]:e1;e2[;-r]" with new-label edges e = a-b and removed old edge r.
#include <bits/stdc++.h>
using namespace std;
const int NM = 136;
int n; vector<int> adjT[NM]; int degT[NM]; int cls[NM][NM]; int distT[NM][NM]; int nxtT[NM][NM];
mt19937_64 rng(1);
chrono::steady_clock::time_point T0; double CAP;
double elapsed() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
bool FL, FS, FP, FD; int MAXMU = 1000; int MUEND = 0;

struct St { int m; int lo[NM]; int mp[NM]; int dp[NM]; bitset<NM> used; int lp1 = -1, lp2 = -1; };
int WALK = 0, WALKEND = 0, D1COMB = 0;
// comb gap: crossing set = {r, r+2, ..., s-2} u {s..m}, s - r even >= 0 (empty set counts)
static bool isComb(const St &s, int g) {
    int m = s.m; static int in[NM]; int any = 0;
    for (int d = 1; d <= m; d++) { in[d] = (s.lo[d] < g && g <= s.lo[d] + d); any |= in[d]; }
    if (!any) return true;
    if (!in[m]) return false;
    int t = m; while (t - 1 >= 1 && in[t - 1]) t--;
    // below t: alternate 0,1,0,1,... (t-1 is 0), then all 0
    int d = t - 1; bool ok = true;
    while (d >= 2 && !in[d] && in[d - 1]) d -= 2;
    for (int e = 1; e <= d; e++) if (in[e]) ok = false;
    return ok;
}
static inline bool allowed(const St &s, int g) { if (!WALK || s.lp1 < 0) return true; if (WALKEND && (g == 0 || g == s.m + 1)) return true; return g == s.lp1 || g == s.lp1 + 1 || (s.lp2 >= 0 && (g == s.lp2 || g == s.lp2 + 1)); }
struct Mv { char k; int g1, g2; int ea[3], eb[3]; int ne; int rem; int w1, w2; double sc; };
// ea/eb: new edges in NEW labels; rem = length of removed old edge (S) or 0; w1,w2 = T images of new points
long nodes, budget; bool aborted;
unordered_set<string> dead;
vector<Mv> path;

static inline int SH(int z, int g) { return z >= g ? z + 1 : z; }
static inline int SH2(int z, int g1, int g2) { return z + (z >= g1) + (z >= g2); }

// apply move: new placement y
void apply(const St &s, St &y, const Mv &q) {
    int np = (q.k == 'P' || q.k == 'D') ? 2 : 1;
    y.m = s.m + np;
    y.lp1 = q.g1; y.lp2 = np == 2 ? q.g2 + 1 : -1;
    int pos[NM];
    for (int z = 0; z <= s.m; z++) pos[z] = np == 2 ? SH2(z, q.g1, q.g2) : SH(z, q.g1);
    for (int z = 0; z <= s.m; z++) { y.mp[pos[z]] = s.mp[z]; y.dp[pos[z]] = s.dp[z]; }
    int X = q.g1, Y = np == 2 ? q.g2 + 1 : -1;
    y.mp[X] = q.w1; y.dp[X] = 0; if (np == 2) { y.mp[Y] = q.w2; y.dp[Y] = 0; }
    for (int i = 0; i <= y.m; i++) y.lo[i] = -1;
    for (int d = 1; d <= s.m; d++) {
        if (d == q.rem) continue;
        int a = pos[s.lo[d]], b = pos[s.lo[d] + d]; y.lo[b - a] = a;
    }
    if (q.rem) { y.dp[pos[s.lo[q.rem]]]--; y.dp[pos[s.lo[q.rem] + q.rem]]--; }
    for (int i = 0; i < q.ne; i++) { int a = min(q.ea[i], q.eb[i]), b = max(q.ea[i], q.eb[i]); y.lo[b - a] = a; y.dp[a]++; y.dp[b]++; }
    y.used = s.used; y.used.set(q.w1); if (np == 2) y.used.set(q.w2);
    for (int i = 0; i < q.ne; i++) {   // reserve the interior of each new edge's T path
        int A = y.mp[q.ea[i]], B = y.mp[q.eb[i]];
        for (int c = A; c != B; c = nxtT[c][B]) y.used.set(c);
    }
}
string key(const St &s) {
    string k; k.reserve(2 * s.m + 4);
    for (int d = 1; d <= s.m; d++) k += char(s.lo[d]);
    for (int x = 0; x <= s.m; x++) { int v = s.mp[x]; k += char(degT[v] == 1 ? 128 + adjT[v][0] : v); }
    if (WALK) { k += char(s.lp1 + 1); k += char(s.lp2 + 1); }
    return k;
}
double NOISE = 2.5;
double rnd() { return NOISE * (rng() % 10000) / 10000.0; }
// candidate images for a new leaf hung on old vertex with image U: list of (W). With FS, W may lie further
// along a bare path (interior vertices of degree 2 and unused).  Deduped by (branch class, distance).
void leafImages(const St &s, int U, vector<int> &out) {
    vector<pair<int,int>> seen;
    for (int w : adjT[U]) {
        if (s.used[w]) continue;
        int c = cls[U][w]; int prev = U, cur = w, dist = 1;
        while (true) {
            bool dup = false; for (auto &p : seen) if (p.first == c && p.second == dist) dup = true;
            if (!dup) { seen.push_back({c, dist}); out.push_back(cur); }
            if (!FS || degT[cur] != 2) break;
            int nx = adjT[cur][0] == prev ? adjT[cur][1] : adjT[cur][0];
            if (s.used[nx]) break;
            prev = cur; cur = nx; dist++;
        }
    }
}
void gen(const St &s, vector<Mv> &out) {
    int m = s.m;
    // ---- one-point moves: L and S, at each gap g
    if (FL || FS) for (int g = 0; g <= m + 1; g++) {
        static int cnt[NM]; for (int v = 0; v <= m + 1; v++) cnt[v] = 0;
        int shl[NM]; int dups = 0;
        for (int d = 1; d <= m; d++) { int a = s.lo[d], b = a + d; int L = d + (a < g && g <= b); shl[d] = L; if (cnt[L]++) dups++; }
        if (dups > 1) continue;
        int holes[4], nh = 0; for (int v = 1; v <= m + 1; v++) if (!cnt[v]) { if (nh < 3) holes[nh] = v; nh++; }
        if (FL && dups == 0 && nh == 1 && allowed(s, g)) {   // Lemma IC
            int r = holes[0];
            for (int t : {g - r, g + r - 1}) {
                if (t < 0 || t > m) continue; int U = s.mp[t]; if (s.dp[t] >= degT[U]) continue;
                int tn = SH(t, g); if (abs(tn - g) != r) continue;
                vector<int> W; leafImages(s, U, W);
                for (int w : W) { Mv q{}; q.k = 'L'; q.g1 = g; q.g2 = -1; q.ne = 1; q.ea[0] = tn; q.eb[0] = g; q.rem = 0; q.w1 = w; q.sc = 3 + rnd(); out.push_back(q); }
            }
        }
        if (FS) for (int d = 1; d <= m; d++) {
            int a = s.lo[d], b = a + d; if (a < g && g <= b) continue;   // inside never works
            int A = s.mp[a], B = s.mp[b]; if (distT[A][B] < 2) continue;
            int L = shl[d];
            if (dups == 1 && cnt[L] != 2) continue;
            int nhh = nh + (cnt[L] == 1 ? 1 : 0); if (nhh != 2) continue;
            int hs[2], k = 0; for (int i = 0; i < min(nh, 3); i++) hs[k++] = holes[i]; if (cnt[L] == 1) hs[k++] = L;
            if (k != 2) continue; if (hs[0] > hs[1]) swap(hs[0], hs[1]);
            int an = SH(a, g), bn = SH(b, g); int la = abs(an - g), lb = abs(bn - g);
            if (!((la == hs[0] && lb == hs[1]) || (la == hs[1] && lb == hs[0]))) continue;
            // image of x: any interior vertex of the T path A..B
            int cur = nxtT[A][B];
            while (cur != B) {
                Mv q{}; q.k = 'S'; q.g1 = g; q.g2 = -1; q.ne = 2; q.ea[0] = an; q.eb[0] = g; q.ea[1] = g; q.eb[1] = bn; q.rem = d; q.w1 = cur; q.sc = 2.5 + rnd(); out.push_back(q);
                cur = nxtT[cur][B];
            }
        }
    }
    // ---- two-point moves P and D
    if (FP || FD) for (int g1 = 0; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1; g2++) {
        if (g2 - g1 > MAXMU && !(MUEND && (g1 == 0 || g2 == m + 1))) continue;
        static int cnt[NM]; for (int v = 0; v <= m + 2; v++) cnt[v] = 0;
        bool bad = false;
        for (int d = 1; d <= m && !bad; d++) { int a = s.lo[d], b = a + d; int L = d + (a < g1 && g1 <= b) + (a < g2 && g2 <= b); if (cnt[L]++) bad = true; }
        if (bad) continue;
        int h[2], nh = 0; for (int v = 1; v <= m + 2; v++) if (!cnt[v]) { if (nh < 2) h[nh] = v; nh++; }
        if (nh != 2) continue;
        int X = g1, Y = g2 + 1, D = Y - X;
        auto oldOf = [&](int p) -> int { if (p == X || p == Y || p < 0 || p > m + 2) return -1; return p - (p > X) - (p > Y); };
        if (FP) for (int hi = 0; hi < 2; hi++) if (D == h[hi]) {
            int o = h[1 - hi];
            for (int uu = 0; uu < 2; uu++) {   // u = the point joined to old t
                int u = uu ? Y : X, w = uu ? X : Y;
                for (int T : {u - o, u + o}) {
                    int t = oldOf(T); if (t < 0) continue; int U = s.mp[t]; if (s.dp[t] >= degT[U]) continue;
                    vector<pair<int,int>> seen;
                    for (int w1 : adjT[U]) { if (s.used[w1]) continue;
                        for (int w2 : adjT[w1]) { if (w2 == U || s.used[w2]) continue;
                            pair<int,int> c = {cls[U][w1], cls[w1][w2]}; bool dup = false; for (auto &p : seen) if (p == c) dup = true; if (dup) continue; seen.push_back(c);
                            Mv q{}; q.k = 'P'; q.g1 = g1; q.g2 = g2; q.ne = 2; q.ea[0] = T; q.eb[0] = u; q.ea[1] = u; q.eb[1] = w; q.rem = 0;
                            if (u == X) { q.w1 = w1; q.w2 = w2; } else { q.w1 = w2; q.w2 = w1; }
                            q.sc = 2 + rnd(); out.push_back(q);
                        } }
                }
            }
        }
        if (FD && (allowed(s, g1) || allowed(s, g2)) && !(D1COMB && g2 == g1 + 1 && !(isComb(s, g1) && isComb(s, g2)))) for (int sw = 0; sw < 2; sw++) {
            int hx = h[sw], hy = h[1 - sw];
            for (int TX : {X - hx, X + hx}) for (int TY : {Y - hy, Y + hy}) {
                int tx = oldOf(TX), ty = oldOf(TY); if (tx < 0 || ty < 0) continue;
                int UX = s.mp[tx], UY = s.mp[ty];
                if (tx == ty) { if (s.dp[tx] + 2 > degT[UX]) continue; } else { if (s.dp[tx] >= degT[UX] || s.dp[ty] >= degT[UY]) continue; }
                vector<pair<int,int>> seen;
                for (int w1 : adjT[UX]) { if (s.used[w1]) continue;
                    for (int w2 : adjT[UY]) { if (s.used[w2] || w2 == w1) continue;
                        pair<int,int> c = {cls[UX][w1], cls[UY][w2]}; if (tx != ty) { bool dup = false; for (auto &p : seen) if (p == c) dup = true; if (dup) continue; seen.push_back(c); }
                        Mv q{}; q.k = 'D'; q.g1 = g1; q.g2 = g2; q.ne = 2; q.ea[0] = TX; q.eb[0] = X; q.ea[1] = TY; q.eb[1] = Y; q.rem = 0; q.w1 = w1; q.w2 = w2;
                        q.sc = 2 + rnd(); out.push_back(q);
                    } }
            }
        }
    }
}
bool dfs(const St &s) {
    if (s.m + 1 == n) return true;
    string k = key(s);
    if (dead.count(k)) return false;
    if (++nodes > budget) { aborted = true; return false; }
    if ((nodes & 255) == 0 && elapsed() > CAP) { aborted = true; return false; }
    vector<Mv> mv; gen(s, mv);
    sort(mv.begin(), mv.end(), [](const Mv &a, const Mv &b) { return a.sc > b.sc; });
    bool ab0 = aborted;
    for (auto &q : mv) {
        if ((q.k == 'P' || q.k == 'D') && s.m + 3 > n) continue;
        St y; apply(s, y, q); path.push_back(q);
        if (dfs(y)) return true;
        path.pop_back(); if (aborted) return false;
    }
    if (!ab0 && !aborted && dead.size() < 1000000) dead.insert(k);
    return false;
}
long luby(long i) { long k = 1; while ((1L << k) - 1 < i) k++; if ((1L << k) - 1 == i) return 1L << (k - 1); return luby(i - (1L << (k - 1)) + 1); }
struct Start { int m; int lo[NM]; int mp[NM]; string name; };
long BASE = 4000;
int search(const vector<Start> &starts, double tl, vector<Mv> &outpath, int &which) {
    dead.clear(); double save = CAP; CAP = tl;
    vector<char> complete(starts.size(), 0);
    for (long it = 1;; it++) {
        if (elapsed() > CAP) { CAP = save; return -1; }
        vector<int> idx; for (size_t i = 0; i < starts.size(); i++) if (!complete[i]) idx.push_back(i);
        if (idx.empty()) { CAP = save; return 0; }
        int i = idx[rng() % idx.size()]; const Start &S = starts[i];
        St s; s.m = S.m; s.used.reset();
        for (int d = 1; d <= S.m; d++) s.lo[d] = S.lo[d];
        for (int x = 0; x <= S.m; x++) { s.mp[x] = S.mp[x]; s.dp[x] = 0; s.used.set(S.mp[x]); }
        for (int d = 1; d <= S.m; d++) { s.dp[S.lo[d]]++; s.dp[S.lo[d] + d]++; }
        nodes = 0; budget = BASE * luby(it); aborted = false; path.clear();
        if (dfs(s)) { outpath = path; which = i; CAP = save; return 1; }
        if (!aborted) complete[i] = 1;
    }
}
map<string,int> clsid;
string rcode(int v, int p) { vector<string> c; for (int w : adjT[v]) if (w != p) c.push_back(rcode(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
void embed(vector<vector<int>> &sadj, vector<int> &ord, vector<int> &par, int i, vector<int> &f, vector<char> &usedv, vector<vector<int>> &out, size_t lim) {
    if (out.size() >= lim) return;
    if (i == (int)ord.size()) { out.push_back(f); return; }
    int u = ord[i]; vector<int> cand;
    if (par[u] < 0) { for (int v = 0; v < n; v++) cand.push_back(v); } else for (int v : adjT[f[par[u]]]) cand.push_back(v);
    for (int v : cand) { if (usedv[v]) continue; if ((int)adjT[v].size() < (int)sadj[u].size()) continue;
        f[u] = v; usedv[v] = 1; embed(sadj, ord, par, i + 1, f, usedv, out, lim); usedv[v] = 0; }
}
int main(int argc, char **argv) {
    string mv = argv[1]; double cap = atof(argv[2]);
    FL = mv.find('L') != string::npos; FS = mv.find('S') != string::npos; FP = mv.find('P') != string::npos; FD = mv.find('D') != string::npos;
    if (getenv("D1COMB")) D1COMB = atoi(getenv("D1COMB"));
    if (getenv("WALK")) WALK = atoi(getenv("WALK"));
    if (getenv("WALKEND")) WALKEND = atoi(getenv("WALKEND"));
    if (getenv("MAXMU")) MAXMU = atoi(getenv("MAXMU"));
    if (getenv("MUEND")) MUEND = atoi(getenv("MUEND"));
    if (getenv("WSEED")) rng.seed(atol(getenv("WSEED")));
    if (getenv("WBASE")) BASE = atol(getenv("WBASE"));
    vector<pair<string, vector<pair<int,int>>>> seeds;
    if (argc > 3) { ifstream f(argv[3]); string line;
        while (getline(f, line)) { if (line.empty() || line[0] == '#') continue; istringstream ss(line); string nm, tok; ss >> nm; vector<pair<int,int>> E;
            while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({min(a,b), max(a,b)}); } seeds.push_back({nm, E}); } }
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; if (n > 127) { printf("%s too big\n", tag.c_str()); continue; }
        for (int i = 0; i < n; i++) { adjT[i].clear(); degT[i] = 0; }
        for (auto [a, b] : E) { adjT[a].push_back(b); adjT[b].push_back(a); degT[a]++; degT[b]++; }
        for (int s = 0; s < n; s++) {   // BFS distances and next hop towards s
            for (int v = 0; v < n; v++) distT[v][s] = -1; distT[s][s] = 0; deque<int> Q{s};
            while (!Q.empty()) { int v = Q.front(); Q.pop_front(); for (int w : adjT[v]) if (distT[w][s] < 0) { distT[w][s] = distT[v][s] + 1; nxtT[w][s] = v; Q.push_back(w); } }
        }
        clsid.clear();
        for (int v = 0; v < n; v++) for (int w : adjT[v]) { string c = rcode(w, v); auto it = clsid.find(c); if (it == clsid.end()) it = clsid.insert({c, (int)clsid.size()}).first; cls[v][w] = it->second; }
        T0 = chrono::steady_clock::now(); CAP = cap;
        vector<vector<Start>> groups; vector<string> gname;
        if (seeds.empty()) {
            vector<Start> st; set<pair<int,int>> seenE;
            for (auto [a, b] : E) for (int o = 0; o < 2; o++) {
                Start S; S.m = 1; S.lo[1] = 0; S.mp[0] = o ? b : a; S.mp[1] = o ? a : b; S.name = "edge";
                if (!seenE.insert({cls[S.mp[0]][S.mp[1]], cls[S.mp[1]][S.mp[0]]}).second) continue; st.push_back(S);
            }
            groups.push_back(st); gname.push_back("edge");
        } else for (auto &[nm, SE] : seeds) {
            int k = SE.size(); vector<vector<int>> sadj(k + 1);
            for (auto [a, b] : SE) { sadj[a].push_back(b); sadj[b].push_back(a); }
            vector<int> ord = {0}, par(k + 1, -1); vector<char> vis(k + 1, 0); vis[0] = 1;
            for (size_t h = 0; h < ord.size(); h++) for (int w : sadj[ord[h]]) if (!vis[w]) { vis[w] = 1; par[w] = ord[h]; ord.push_back(w); }
            vector<vector<int>> emb; vector<int> f(k + 1, -1); vector<char> uv(n, 0); embed(sadj, ord, par, 0, f, uv, emb, 200000);
            vector<Start> st;
            for (auto &e : emb) { Start S; S.m = k; S.name = nm; for (auto [a, b] : SE) S.lo[b - a] = a; for (int x = 0; x <= k; x++) S.mp[x] = e[x]; st.push_back(S); }
            if (!gname.empty() && gname.back() == nm) groups.back().insert(groups.back().end(), st.begin(), st.end());
            else { groups.push_back(st); gname.push_back(nm); }
        }
        string status = "notfound", sname; vector<Mv> P; Start BS; bool any = false; bool allExh = true;
        int ng = groups.size();
        for (int gi = 0; gi < ng && !any; gi++) {
            if (groups[gi].empty()) continue;
            double tl = elapsed() + (cap - elapsed()) / (ng - gi);
            vector<Mv> p; int which; int res = search(groups[gi], tl, p, which);
            if (res == 1) { any = true; P = p; BS = groups[gi][which]; sname = gname[gi]; status = "found"; }
            else if (res != 0) allExh = false;
        }
        if (!any && allExh) status = "exhausted-none";
        int c[128] = {0}; for (auto &q : P) c[(int)q.k]++;
        printf("%s n=%d status=%s time=%.2f nL=%d nS=%d nP=%d nD=%d", tag.c_str(), n, status.c_str(), elapsed(), c['L'], c['S'], c['P'], c['D']);
        if (any) {
            printf(" start=%s:", sname.c_str());
            for (int d = 1; d <= BS.m; d++) printf("%s%d-%d", d > 1 ? "," : "", BS.lo[d], BS.lo[d] + d);
            printf(" map="); for (int x = 0; x <= BS.m; x++) printf("%s%d", x ? "," : "", BS.mp[x]);
            // replay to get the final map
            St s; s.m = BS.m; s.used.reset(); for (int d = 1; d <= BS.m; d++) s.lo[d] = BS.lo[d];
            for (int x = 0; x <= BS.m; x++) { s.mp[x] = BS.mp[x]; s.dp[x] = 0; }
            printf(" steps=");
            for (size_t i = 0; i < P.size(); i++) {
                auto &q = P[i];
                printf("%s%c:%d", i ? "," : "", q.k, q.g1); if (q.g2 >= 0) printf("/%d", q.g2);
                printf(":"); for (int j = 0; j < q.ne; j++) printf("%s%d-%d", j ? ";" : "", q.ea[j], q.eb[j]);
                if (q.rem) printf(";-%d-%d", s.lo[q.rem], s.lo[q.rem] + q.rem);
                St y; apply(s, y, q); s = y;
            }
            printf(" final="); for (int x = 0; x <= s.m; x++) printf("%s%d", x ? "," : "", s.mp[x]);
        }
        printf(" tree=%s\n", line.substr(line.find(' ') + 1).c_str()); fflush(stdout);
    }
}
