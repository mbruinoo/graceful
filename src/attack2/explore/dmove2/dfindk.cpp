// dfindk.cpp : copy of ../dmove/dfind.cpp with an L budget: env LMAX = most single-leaf insertions allowed
// (with MOVES=LD); the memo key includes the number of L used.  Otherwise identical.
// dfind.cpp : D-only build finder (move D: two new points on the rail at once, one new leaf on each,
// both leaves on old vertices; every placement graceful).  Successor of ../legmove/lfind.cpp (D part).
//
// Speed-up: lfind tests every gap pair (g1, g2) in O(m) => O(m^3) per search node.  Here, for each g1,
// g2 sweeps right and the straddle word c(d) in {0,1,2} (d = 1..m) is updated only at the brackets that
// start or end at label g2-1 (2m updates per sweep).  Lemma IC2 (legmove/REPORT.md) says the stretched
// lengths are distinct iff the word is 0^a (1|20)* 2^b, i.e. iff no window "10", "21", "2?0" occurs; the
// number of bad windows is kept incrementally.  So all valid gap pairs come out in O(m^2) per node.
// The holes are a+1 and m-b+2.  With CHECK=1 every valid pair is also tested directly (injectivity and
// holes) and every invalid one too (O(m^3), test only) -- this is the large-m test of IC2.
//
// Search: randomised DFS with Luby restarts, memo of dead states (64-bit hash), wall-clock cap.
// Start: one edge (n even) or the path 0-2-1 (n odd), every embedding into T up to branch classes.
// Usage: ./dfind CAP < trees   (lines "<tag> a-b a-b ...").   Env: WSEED, WBASE, CHECK, HEUR, NOISE,
//        MOVES=LD (also allow single-leaf insertion L, Lemma IC; start then always one edge), LBONUS.
// Output (same format as lfind, so ../legmove/verify.py replays it):
// "<tag> n=.. status=found|notfound|exhausted-none time=.. nodes=.. nD=.. start=..:edges map=.. steps=D:g1/g2:e1;e2,.. final=.. tree=.."
#include <bits/stdc++.h>
using namespace std;
const int NM = 520;
int n; vector<int> adjT[NM]; int degT[NM]; static int cls[NM][NM];
mt19937_64 rng(1);
chrono::steady_clock::time_point T0; double CAP;
double elapsed() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
int CHECK = 0, HEUR = 0;
long long ncheck = 0, nbadcheck = 0;

struct St { int m; short lo[NM]; short mp[NM]; short dp[NM]; bitset<NM> used; };
struct Mv { int g1, g2; int TX, TY; int w1, w2; double sc; };   // g2 < 0: move L (one point at g1, edge TX-g1)
bool FL = false; int LMAX = 1000000, lused = 0;
long nodes, budget, totnodes; bool aborted;
unordered_set<uint64_t> dead;
vector<Mv> path;
uint64_t zob[2][NM][NM];   // [0][d][lo] and [1][label][image code]

void applyL(const St &s, St &y, const Mv &q) {
    int m = s.m; y.m = m + 1; int g = q.g1;
    for (int z = 0; z <= m; z++) { int p = z + (z >= g); y.mp[p] = s.mp[z]; y.dp[p] = s.dp[z]; }
    y.mp[g] = q.w1; y.dp[g] = 1;
    for (int d = 1; d <= m; d++) { int a = s.lo[d], b = a + d; int A = a + (a >= g), B = b + (b >= g); y.lo[B - A] = A; }
    y.lo[abs(q.TX - g)] = min(q.TX, g); y.dp[q.TX]++;
    y.used = s.used; y.used.set(q.w1);
}
void apply(const St &s, St &y, const Mv &q) {
    if (q.g2 < 0) { applyL(s, y, q); return; }
    int m = s.m; y.m = m + 2;
    int X = q.g1, Y = q.g2 + 1;
    for (int z = 0; z <= m; z++) { int p = z + (z >= q.g1) + (z >= q.g2); y.mp[p] = s.mp[z]; y.dp[p] = s.dp[z]; }
    y.mp[X] = q.w1; y.dp[X] = 1; y.mp[Y] = q.w2; y.dp[Y] = 1;
    for (int d = 1; d <= m; d++) {
        int a = s.lo[d], b = a + d; int A = a + (a >= q.g1) + (a >= q.g2), B = b + (b >= q.g1) + (b >= q.g2);
        y.lo[B - A] = A;
    }
    y.lo[abs(q.TX - X)] = min(q.TX, X); y.lo[abs(q.TY - Y)] = min(q.TY, Y);
    y.dp[q.TX]++; y.dp[q.TY]++;
    y.used = s.used; y.used.set(q.w1); y.used.set(q.w2);
}
uint64_t key(const St &s) {
    uint64_t h = 0x9e3779b97f4a7c15ULL * s.m;
    for (int d = 1; d <= s.m; d++) h ^= zob[0][d][s.lo[d]];
    for (int x = 0; x <= s.m; x++) { int v = s.mp[x]; int c = degT[v] == 1 ? adjT[v][0] : v; h ^= zob[1][x][c] * (degT[v] == 1 ? 3 : 1); }
    return h;
}
double NOISE = 1.0, LBONUS = 0.0;
double rnd() { return NOISE * (rng() % 100000) / 100000.0; }

// direct test (CHECK): stretched lengths distinct?  returns holes
bool directOK(const St &s, int g1, int g2, int &h0, int &h1) {
    int m = s.m; vector<int> cnt(m + 3, 0);
    for (int d = 1; d <= m; d++) { int a = s.lo[d], b = a + d; int L = d + (a < g1 && g1 <= b) + (a < g2 && g2 <= b); if (cnt[L]++) return false; }
    int k = 0; for (int v = 1; v <= m + 2; v++) if (!cnt[v]) { if (k == 0) h0 = v; else h1 = v; k++; }
    return k == 2;
}

void gen(const St &s, vector<Mv> &out) {
    int m = s.m;
    static vector<int> inc[NM]; for (int x = 0; x <= m; x++) inc[x].clear();
    for (int d = 1; d <= m; d++) { inc[s.lo[d]].push_back(d); inc[s.lo[d] + d].push_back(d); }
    static int c[NM + 4];
    auto bad2 = [&](int i) -> int { if (i < 1 || i + 1 > m) return 0; return (c[i] == 1 && c[i + 1] == 0) || (c[i] == 2 && c[i + 1] == 1); };
    auto bad3 = [&](int i) -> int { if (i < 1 || i + 2 > m) return 0; return c[i] == 2 && c[i + 2] == 0; };
    auto around = [&](int d) -> int { return bad2(d - 1) + bad2(d) + bad3(d - 2) + bad3(d); };
    if (FL && lused < LMAX) for (int g = 0; g <= m + 1; g++) {   // Lemma IC: word 0^a 1^b, hole a+1
        bool ok = true; for (int d = 1; d < m && ok; d++) { int a0 = s.lo[d], a1 = s.lo[d + 1];
            if ((a0 < g && g <= a0 + d) && !(a1 < g && g <= a1 + d + 1)) ok = false; }
        if (!ok) continue;
        int a = 0; while (a < m && !(s.lo[a + 1] < g && g <= s.lo[a + 1] + a + 1)) a++;
        int r = a + 1;
        for (int t : {g - r, g + r - 1}) {
            if (t < 0 || t > m) continue; int U = s.mp[t]; if (s.dp[t] >= degT[U]) continue;
            int tn = t + (t >= g); if (abs(tn - g) != r) continue;
            int seen[64]; int ns = 0;
            for (int w : adjT[U]) { if (s.used[w]) continue; int c1 = cls[U][w]; bool dup = false;
                for (int i = 0; i < ns; i++) if (seen[i] == c1) dup = true; if (dup) continue; if (ns < 64) seen[ns++] = c1;
                Mv q; q.g1 = g; q.g2 = -1; q.TX = tn; q.TY = -1; q.w1 = w; q.w2 = -1; q.sc = rnd() + LBONUS; out.push_back(q); }
        }
    }
    if (s.m + 3 <= n) for (int g1 = 0; g1 <= m + 1; g1++) {
        for (int d = 1; d <= m; d++) { int a = s.lo[d]; c[d] = 2 * (a < g1 && g1 <= a + d); }
        int viol = 0; for (int i = 1; i <= m; i++) viol += bad2(i) + bad3(i);
        for (int g2 = g1; g2 <= m + 1; g2++) {
            if (g2 > g1) {   // gap g2-1 -> g2: brackets at label g2-1 switch
                int x = g2 - 1;
                for (int d : inc[x]) { viol -= around(d); if (s.lo[d] == x) c[d]++; else c[d]--; viol += around(d); }
            }
            bool ok = viol == 0;
            int h0 = 0, h1 = 0;
            if (ok) { int a = 0; while (a < m && c[a + 1] == 0) a++; int b = 0; while (b < m && c[m - b] == 2) b++; h0 = a + 1; h1 = m - b + 2; }
            if (CHECK) {
                int e0, e1; bool dk = directOK(s, g1, g2, e0, e1); ncheck++;
                if (dk != ok || (ok && (e0 != h0 || e1 != h1))) { nbadcheck++; if (nbadcheck < 5) fprintf(stderr, "IC2 MISMATCH m=%d g=%d/%d direct=%d ic2=%d holes %d,%d vs %d,%d\n", m, g1, g2, dk, ok, e0, e1, h0, h1); }
            }
            if (!ok) continue;
            int X = g1, Y = g2 + 1;
            auto oldOf = [&](int p) -> int { if (p == X || p == Y || p < 0 || p > m + 2) return -1; return p - (p > X) - (p > Y); };
            for (int sw = 0; sw < 2; sw++) {
                int hx = sw ? h1 : h0, hy = sw ? h0 : h1;
                for (int TX : {X - hx, X + hx}) for (int TY : {Y - hy, Y + hy}) {
                    int tx = oldOf(TX), ty = oldOf(TY); if (tx < 0 || ty < 0) continue;
                    int UX = s.mp[tx], UY = s.mp[ty];
                    if (tx == ty) { if (s.dp[tx] + 2 > degT[UX]) continue; } else { if (s.dp[tx] >= degT[UX] || s.dp[ty] >= degT[UY]) continue; }
                    int seen[64][2]; int ns = 0;
                    for (int w1 : adjT[UX]) { if (s.used[w1]) continue;
                        for (int w2 : adjT[UY]) { if (s.used[w2] || w2 == w1) continue;
                            int c1 = cls[UX][w1], c2 = cls[UY][w2]; bool dup = false;
                            for (int i = 0; i < ns; i++) if (seen[i][0] == c1 && seen[i][1] == c2) dup = true;
                            if (dup) continue; if (ns < 64) { seen[ns][0] = c1; seen[ns][1] = c2; ns++; }
                            Mv q; q.g1 = g1; q.g2 = g2; q.TX = TX; q.TY = TY; q.w1 = w1; q.w2 = w2;
                            double sc = rnd();
                            if (HEUR == 1) {   // prefer feeding vertices with many unbuilt T-neighbours
                                sc += 0.3 * ((degT[UX] - s.dp[tx]) + (degT[UY] - s.dp[ty]));
                            } else if (HEUR == 2) {   // prefer end gaps (splittable steps) -- cheap moves first
                                sc += 0.5 * ((g1 == 0) + (g2 == m + 1));
                            }
                            q.sc = sc; out.push_back(q);
                        } }
                }
            }
        }
    }
}
bool dfs(const St &s) {
    if (s.m + 1 == n) return true;
    if (((n - 1 - s.m) & 1) && lused >= LMAX) return false;
    uint64_t k = key(s) ^ (0x9E3779B97F4A7C15ULL * (uint64_t)(lused + 1));
    if (dead.count(k)) return false;
    if (++nodes > budget) { aborted = true; return false; }
    totnodes++;
    if ((nodes & 63) == 0 && elapsed() > CAP) { aborted = true; return false; }
    vector<Mv> mv; gen(s, mv);
    sort(mv.begin(), mv.end(), [](const Mv &a, const Mv &b) { return a.sc > b.sc; });
    bool ab0 = aborted;
    for (auto &q : mv) {
        St y; apply(s, y, q); path.push_back(q); lused += q.g2 < 0;
        if (dfs(y)) return true;
        lused -= q.g2 < 0; path.pop_back(); if (aborted) return false;
    }
    if (!ab0 && !aborted && dead.size() < 4000000) dead.insert(k);
    return false;
}
long luby(long i) { long k = 1; while ((1L << k) - 1 < i) k++; if ((1L << k) - 1 == i) return 1L << (k - 1); return luby(i - (1L << (k - 1)) + 1); }
struct Start { int m; int lo[4]; int mp[4]; };
long BASE = 2000;
int search(const vector<Start> &starts, vector<Mv> &outpath, int &which) {
    dead.clear();
    vector<char> complete(starts.size(), 0);
    for (long it = 1;; it++) {
        if (elapsed() > CAP) return -1;
        vector<int> idx; for (size_t i = 0; i < starts.size(); i++) if (!complete[i]) idx.push_back(i);
        if (idx.empty()) return 0;
        int i = idx[rng() % idx.size()]; const Start &S = starts[i];
        static St s; s.m = S.m; s.used.reset();
        for (int d = 1; d <= S.m; d++) s.lo[d] = S.lo[d];
        for (int x = 0; x <= S.m; x++) { s.mp[x] = S.mp[x]; s.dp[x] = 0; s.used.set(S.mp[x]); }
        for (int d = 1; d <= S.m; d++) { s.dp[S.lo[d]]++; s.dp[S.lo[d] + d]++; }
        nodes = 0; budget = BASE * luby(it); aborted = false; path.clear(); lused = 0;
        if (dfs(s)) { outpath = path; which = i; return 1; }
        if (!aborted) complete[i] = 1;
    }
}
map<string,int> clsid;
string rcode(int v, int p) { vector<string> c; for (int w : adjT[v]) if (w != p) c.push_back(rcode(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
int main(int argc, char **argv) {
    double cap = atof(argv[1]);
    if (getenv("WSEED")) rng.seed(atol(getenv("WSEED")));
    if (getenv("WBASE")) BASE = atol(getenv("WBASE"));
    if (getenv("CHECK")) CHECK = atoi(getenv("CHECK"));
    if (getenv("HEUR")) HEUR = atoi(getenv("HEUR"));
    if (getenv("NOISE")) NOISE = atof(getenv("NOISE"));
    if (getenv("LBONUS")) LBONUS = atof(getenv("LBONUS"));
    if (getenv("MOVES")) FL = string(getenv("MOVES")).find('L') != string::npos;
    if (getenv("LMAX")) LMAX = atoi(getenv("LMAX"));
    { mt19937_64 z(12345); for (int a = 0; a < 2; a++) for (int i = 0; i < NM; i++) for (int j = 0; j < NM; j++) zob[a][i][j] = z(); }
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; if (n > NM - 4) { printf("%s too big\n", tag.c_str()); continue; }
        for (int i = 0; i < n; i++) { adjT[i].clear(); degT[i] = 0; }
        for (auto [a, b] : E) { adjT[a].push_back(b); adjT[b].push_back(a); degT[a]++; degT[b]++; }
        clsid.clear();
        // branch classes: memoised rooted codes (directed edges), iterative-safe for n <= 512 via recursion depth n
        {
            map<pair<int,int>, string> memo;
            function<const string&(int,int)> rc = [&](int v, int p) -> const string& {
                auto key = make_pair(v, p); auto it = memo.find(key); if (it != memo.end()) return it->second;
                vector<string> ch; for (int w : adjT[v]) if (w != p) ch.push_back(rc(w, v));
                sort(ch.begin(), ch.end()); string s = "("; for (auto &x : ch) s += x; s += ")";
                return memo[key] = s;
            };
            for (int v = 0; v < n; v++) for (int w : adjT[v]) { const string &c = rc(w, v); auto it = clsid.find(c); if (it == clsid.end()) it = clsid.insert({c, (int)clsid.size()}).first; cls[v][w] = it->second; }
        }
        T0 = chrono::steady_clock::now(); CAP = cap; totnodes = 0;
        vector<Start> st;
        if (n % 2 == 0 || FL) {
            set<pair<int,int>> seenE;
            for (auto [a, b] : E) for (int o = 0; o < 2; o++) {
                Start S; S.m = 1; S.lo[1] = 0; S.mp[0] = o ? b : a; S.mp[1] = o ? a : b;
                if (!seenE.insert({cls[S.mp[0]][S.mp[1]], cls[S.mp[1]][S.mp[0]]}).second) continue; st.push_back(S);
            }
        } else {   // path 0-2-1: lengths 1 = {1,2}, 2 = {0,2}; label 2 is the middle
            set<array<int,3>> seen3;
            for (int c = 0; c < n; c++) for (int u : adjT[c]) for (int w : adjT[c]) if (u != w) {
                array<int,3> k3 = {cls[c][u], cls[c][w], cls[u][c]};
                // cls[u][c] = class of the branch of c away from u; with the other two it pins the shape well enough
                if (!seen3.insert(k3).second) continue;
                Start S; S.m = 2; S.lo[1] = 1; S.lo[2] = 0; S.mp[2] = c; S.mp[0] = u; S.mp[1] = w; st.push_back(S);
            }
        }
        vector<Mv> P; int which = -1; int res = n <= 3 ? 2 : search(st, P, which);
        string status = res == 1 ? "found" : res == 0 ? "exhausted-none" : res == 2 ? "trivial" : "notfound";
        int nL = 0; for (auto &q : P) nL += q.g2 < 0;
        printf("%s n=%d status=%s time=%.2f nodes=%lld nL=%d nD=%d", tag.c_str(), n, status.c_str(), elapsed(), (long long)totnodes, nL, (int)P.size() - nL);
        if (res == 1) {
            const Start &BS = st[which];
            printf(" start=%s:", BS.m == 1 ? "edge" : "P3");
            for (int d = 1; d <= BS.m; d++) printf("%s%d-%d", d > 1 ? "," : "", BS.lo[d], BS.lo[d] + d);
            printf(" map="); for (int x = 0; x <= BS.m; x++) printf("%s%d", x ? "," : "", BS.mp[x]);
            static St s; s.m = BS.m; s.used.reset(); for (int d = 1; d <= BS.m; d++) s.lo[d] = BS.lo[d];
            for (int x = 0; x <= BS.m; x++) { s.mp[x] = BS.mp[x]; s.dp[x] = 0; }
            printf(" steps=");
            for (size_t i = 0; i < P.size(); i++) {
                auto &q = P[i];
                if (q.g2 < 0) printf("%sL:%d:%d-%d", i ? "," : "", q.g1, q.TX, q.g1);
                else printf("%sD:%d/%d:%d-%d;%d-%d", i ? "," : "", q.g1, q.g2, q.TX, q.g1, q.TY, q.g2 + 1);
                static St y; apply(s, y, q); s = y;
            }
            printf(" final="); for (int x = 0; x <= s.m; x++) printf("%s%d", x ? "," : "", s.mp[x]);
        }
        printf(" tree=%s\n", line.substr(line.find(' ') + 1).c_str()); fflush(stdout);
    }
    if (CHECK) fprintf(stderr, "IC2 check: %lld gap pairs tested directly, %lld mismatches\n", ncheck, nbadcheck);
}
