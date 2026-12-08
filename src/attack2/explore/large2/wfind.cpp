// wfind.cpp : fast WITNESS finder for buildable placements of a given tree (README §15, Lemma IC),
// for trees of 25..60 vertices.  Randomised depth-first search with restarts and a wall-clock cap.
//
// A build starts from a start placement (one edge, or a seed placement embedded in the target tree T)
// and adds one vertex at a time by a gap insertion (Lemma IC: gap g usable iff the brackets crossing it
// are exactly the lengths r..m; the new leaf hangs on old label g-r or g+r-1).  Every new point is mapped
// into T as it is created (as in leafy3/cvsearch.cpp), so the build ends in a placement of T itself.
//
// RUNS (the measured quantity).  Walk the build in order and keep the "conveyor gap" (Lemma C): after an
// interior insertion at gap g with length r fed on the left receiver the conveyor gap is g, on the right
// receiver g+1, still with length r.  An end insertion (gap 0 or m+1) keeps the conveyor gap (shifted by 1
// after a bottom insertion), with the same r (Lemma C, last sentence).  An interior insertion that is not
// at the current conveyor gap with its length starts a new run.  runs = number of run starts.  Because end
// insertions commute to the front (Lemma E, argument of README §15), this is exactly the README count
// "caterpillar seed (end insertions) followed by `runs` conveyor runs" for that build.  The finder reports
// the least runs it FOUND: an upper bound for the true least number, never a lower bound (except when it
// prints "exhausted", meaning a complete search with that run budget finished; see below).
//
// Usage: ./wfind MODE CAP_SECONDS [SEEDFILE] < trees     (one tree per line: "<tag> a-b a-b ...")
//   MODE = runs : find any build, then try to lower the run count (K-limited searches, ascending K)
//          any  : find any build (no run budget), report its run count
//          seed : as 'any', starting from each seed placement in SEEDFILE (lines "<name> a-b a-b ..."
//                 with labels as given), embedded in T in every way; seeds tried in file order, the first
//                 seed name that gives a build is reported.
// Env: WSEED (rng seed, default 1), WBASE (restart unit in nodes, default 4000).
// Output: "<tag> n=.. status=found|notfound runs=R exK=k time=.. start=<edges> map=<T vertices of start
//          labels> moves=<g.t.w,...>"   (g = gap, t = old label of receiver, w = new T vertex)
//   exK = the largest K for which a COMPLETE search with run budget K found nothing (-1 if none).
#include <bits/stdc++.h>
using namespace std;
const int NM = 136;
int n; vector<int> adjT[NM]; int degT[NM]; int cls[NM][NM];   // cls[v][w] = isomorphism class of branch w seen from v
mt19937_64 rng(1);
chrono::steady_clock::time_point T0; double CAP;
double elapsed() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }

struct St {
    int m; int lo[NM]; int mp[NM]; int dp[NM]; bitset<NM> used; int cnt, cg, cr;
};
struct Mv { int g, t, r, w, kind; double sc; };   // kind 0 continuation, 1 end, 2 new run
int K;                    // run budget (INT_MAX = none)
bool GENERAL; bool ENDFIRST = false; double WLA = 0;  // end insertions only before the first interior one (complete: they commute to the front)
            // memo key ignores run bookkeeping
long nodes, budget; bool aborted; bool timeout;
unordered_set<string> dead;   // states proven to have no completion (complete exploration)
vector<array<int,3>> path;    // moves g,t,w

int usable(const St &s, int g) {
    int k = 0, mn = 1 << 30;
    for (int d = 1; d <= s.m; d++) { int a = s.lo[d], b = a + d; if (a <= g - 1 && b >= g) { k++; if (d < mn) mn = d; } }
    int r = s.m + 1 - k; if (k > 0 && mn != r) return -1; return r;
}
void ins(const St &s, St &y, int g, int t, int r, int w) {
    y.m = s.m + 1;
    for (int d = 1; d <= s.m; d++) { int L = d >= r ? d + 1 : d; y.lo[L] = s.lo[d] >= g ? s.lo[d] + 1 : s.lo[d]; }
    int tn = t >= g ? t + 1 : t; y.lo[r] = min(tn, g);
    for (int x = 0; x <= s.m; x++) { int xx = x >= g ? x + 1 : x; y.mp[xx] = s.mp[x]; y.dp[xx] = s.dp[x]; }
    y.mp[g] = w; y.dp[g] = 1; y.dp[tn]++; y.used = s.used; y.used.set(w);
    y.cnt = s.cnt; y.cg = s.cg; y.cr = s.cr;
    bool end = (g == 0 || g == s.m + 1);
    if (end) { if (s.cg >= 0 && g == 0) y.cg = s.cg + 1; }
    else {
        bool cont = (s.cg == g && s.cr == r);
        if (!cont) y.cnt = s.cnt + 1;
        y.cg = (t < g) ? g : g + 1; y.cr = r;
    }
}
string key(const St &s) {
    string k; k.reserve(2 * s.m + 8);
    if (!GENERAL) { k += char(s.cnt); k += char(s.cg + 1); k += char(s.cr); } else k += char(s.cnt > 0);
    for (int d = 1; d <= s.m; d++) k += char(s.lo[d]);
    for (int x = 0; x <= s.m; x++) { int v = s.mp[x]; k += char(degT[v] == 1 ? 128 + adjT[v][0] : v); }
    return k;
}
bool prune(const St &s) {   // exact for the run budget K (end insertions allowed at any time)
    if (s.cnt < K) return false;
    int lo = 1, hi = 0; if (s.cg >= 0) { lo = s.cg - s.cr; hi = s.cg + s.cr - 1; }
    int a = (s.cnt > 0 && ENDFIRST) ? 0 : 1, b = (s.cnt > 0 && ENDFIRST) ? s.m : s.m - 1;   // ends are fed only in the seed phase
    for (int x = a; x <= b; x++) if ((x < lo || x > hi) && s.dp[x] < degT[s.mp[x]]) return true;
    return false;
}
double WC = 3, WE = 1.5, WN = 0, NOISE = 2.5, WDEF = 0.3;
void addmoves(const St &s, int g, int r, int kind, vector<Mv> &out) {
    for (int side = 0; side < 2; side++) {
        int t = side ? g + r - 1 : g - r; if (t < 0 || t > s.m) continue;
        int v = s.mp[t]; if (s.dp[t] >= degT[v]) continue;
        int seenc[NM]; int ns = 0;
        for (int w : adjT[v]) {
            if (s.used[w]) continue; int c = cls[v][w]; bool dup = false;
            for (int i = 0; i < ns; i++) if (seenc[i] == c) dup = true; if (dup) continue; seenc[ns++] = c;
            double base = kind == 0 ? WC : kind == 1 ? WE : WN;
            out.push_back({g, t, r, w, kind, base + WDEF * (degT[v] - s.dp[t]) + NOISE * (rng() % 10000) / 10000.0});
        }
    }
}
// lookahead: number of vertices still short of children that are not a receiver of any usable gap now
int stranded(const St &y) {
    static char rec[NM]; for (int x = 0; x <= y.m; x++) rec[x] = 0;
    bool ends = !ENDFIRST || y.cnt == 0;
    if (ends) { rec[0] = rec[y.m] = 1; }
    for (int g = 1; g <= y.m; g++) { int r = usable(y, g); if (r < 0) continue; if (g - r >= 0) rec[g - r] = 1; if (g + r - 1 <= y.m) rec[g + r - 1] = 1; }
    int c = 0; for (int x = 0; x <= y.m; x++) if (!rec[x] && y.dp[x] < degT[y.mp[x]]) c++;
    return c;
}
bool dfs(const St &s) {
    if (s.m + 1 == n) return true;
    if (prune(s)) return false;
    string k = key(s);
    if (dead.count(k)) return false;
    if (++nodes > budget) { aborted = true; return false; }
    if ((nodes & 1023) == 0 && elapsed() > CAP) { timeout = aborted = true; return false; }
    vector<Mv> mv;
    if (s.cg >= 0) addmoves(s, s.cg, s.cr, 0, mv);
    if (s.cnt == 0 || !ENDFIRST) { addmoves(s, 0, s.m + 1, 1, mv); addmoves(s, s.m + 1, s.m + 1, 1, mv); }
    if (s.cnt < K) for (int g = 1; g <= s.m; g++) {
        if (g == s.cg) continue; int r = usable(s, g); if (r < 0) continue; addmoves(s, g, r, 2, mv);
    }
    if (WLA > 0) for (auto &q : mv) { St y; ins(s, y, q.g, q.t, q.r, q.w); q.sc -= WLA * stranded(y); }
    sort(mv.begin(), mv.end(), [](const Mv &a, const Mv &b) { return a.sc > b.sc; });
    bool ab0 = aborted;
    for (auto &q : mv) {
        St y; ins(s, y, q.g, q.t, q.r, q.w);
        path.push_back({q.g, q.t, q.w});
        if (dfs(y)) return true;
        path.pop_back();
        if (aborted) return false;
    }
    if (!ab0 && !aborted && dead.size() < 4000000) dead.insert(k);
    return false;
}
long luby(long i) { long k = 1; while ((1L << k) - 1 < i) k++; if ((1L << k) - 1 == i) return 1L << (k - 1); return luby(i - (1L << (k - 1)) + 1); }

// starts: list of (placement lo[], mapping)
struct Start { int m; int lo[NM]; int mp[NM]; string name; };
// search with run budget K from the given starts until time limit tl (absolute, seconds since T0).
// returns 1 found, 0 complete-none, -1 timed out
long BASE = 4000;
int search(const vector<Start> &starts, int Kb, double tl, vector<array<int,3>> &outpath, int &which) {
    K = Kb; dead.clear(); double saveCap = CAP; CAP = tl;
    vector<char> complete(starts.size(), 0); int ncomplete = 0;
    for (long it = 1;; it++) {
        if (elapsed() > CAP) { CAP = saveCap; return -1; }
        // pick a start not yet completely explored
        vector<int> idx; for (size_t i = 0; i < starts.size(); i++) if (!complete[i]) idx.push_back(i);
        if (idx.empty()) { CAP = saveCap; return 0; }
        int i = idx[rng() % idx.size()];
        const Start &S = starts[i];
        St s; s.m = S.m; s.used.reset(); s.cnt = 0; s.cg = -1; s.cr = 0;
        for (int d = 1; d <= S.m; d++) s.lo[d] = S.lo[d];
        for (int x = 0; x <= S.m; x++) { s.mp[x] = S.mp[x]; s.dp[x] = 0; s.used.set(S.mp[x]); }
        for (int d = 1; d <= S.m; d++) { s.dp[S.lo[d]]++; s.dp[S.lo[d] + d]++; }
        nodes = 0; budget = BASE * luby(it); aborted = timeout = false; path.clear();
        if (dfs(s)) { outpath = path; which = i; CAP = saveCap; return 1; }
        if (!aborted) { complete[i] = 1; ncomplete++; }
    }
}
int runsOf(const Start &S, const vector<array<int,3>> &p) {
    St s; s.m = S.m; s.used.reset(); s.cnt = 0; s.cg = -1; s.cr = 0;
    for (int d = 1; d <= S.m; d++) s.lo[d] = S.lo[d];
    for (int x = 0; x <= S.m; x++) { s.mp[x] = S.mp[x]; s.dp[x] = 0; }
    for (auto &q : p) { int r = usable(s, q[0]); St y; ins(s, y, q[0], q[1], r, q[2]); s = y; }
    return s.cnt;
}
// branch classes
map<string,int> clsid;
string rcode(int v, int p) { vector<string> c; for (int w : adjT[v]) if (w != p) c.push_back(rcode(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }

// embeddings of a seed tree (labels 0..k) into T: all injective maps preserving edges
void embed(int k, vector<vector<int>> &sadj, vector<int> &ord, vector<int> &par, int i, vector<int> &f, vector<char> &usedv, vector<vector<int>> &out, size_t lim) {
    if (out.size() >= lim) return;
    if (i == (int)ord.size()) { out.push_back(f); return; }
    int u = ord[i];
    vector<int> cand;
    if (par[u] < 0) { for (int v = 0; v < n; v++) cand.push_back(v); }
    else for (int v : adjT[f[par[u]]]) cand.push_back(v);
    for (int v : cand) {
        if (usedv[v]) continue;
        if ((int)adjT[v].size() < (int)sadj[u].size()) continue;
        f[u] = v; usedv[v] = 1; embed(k, sadj, ord, par, i + 1, f, usedv, out, lim); usedv[v] = 0;
    }
}
int main(int argc, char **argv) {
    string mode = argv[1]; double cap = atof(argv[2]);
    if (getenv("WSEED")) rng.seed(atol(getenv("WSEED")));
    if (getenv("WBASE")) BASE = atol(getenv("WBASE"));
    if (getenv("WC")) WC = atof(getenv("WC")); if (getenv("WE")) WE = atof(getenv("WE"));
    if (getenv("WN")) WN = atof(getenv("WN")); if (getenv("NOISE")) NOISE = atof(getenv("NOISE"));
    if (getenv("ENDFIRST")) ENDFIRST = true; if (getenv("WLA")) WLA = atof(getenv("WLA"));
    if (getenv("WDEF")) WDEF = atof(getenv("WDEF"));
    vector<pair<string, vector<pair<int,int>>>> seeds;
    if (mode == "seed") {
        ifstream f(argv[3]); string line;
        while (getline(f, line)) { if (line.empty() || line[0] == '#') continue; istringstream ss(line); string nm, tok; ss >> nm; vector<pair<int,int>> E;
            while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({min(a,b), max(a,b)}); } seeds.push_back({nm, E}); }
    }
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; if (n > 127) { printf("%s too big\n", tag.c_str()); continue; }
        for (int i = 0; i < n; i++) { adjT[i].clear(); degT[i] = 0; }
        for (auto [a, b] : E) { adjT[a].push_back(b); adjT[b].push_back(a); degT[a]++; degT[b]++; }
        clsid.clear();
        for (int v = 0; v < n; v++) for (int w : adjT[v]) { string c = rcode(w, v); auto it = clsid.find(c); if (it == clsid.end()) it = clsid.insert({c, (int)clsid.size()}).first; cls[v][w] = it->second; }
        T0 = chrono::steady_clock::now(); CAP = cap;
        // starts
        vector<vector<Start>> groups; vector<string> gname;
        if (mode != "seed") {
            vector<Start> st; set<pair<int,int>> seenE;
            for (auto [a, b] : E) for (int o = 0; o < 2; o++) {
                Start S; S.m = 1; S.lo[1] = 0; S.mp[0] = o ? b : a; S.mp[1] = o ? a : b; S.name = "edge";
                if (!seenE.insert({cls[S.mp[0]][S.mp[1]], cls[S.mp[1]][S.mp[0]]}).second) continue;
                st.push_back(S);
            }
            groups.push_back(st); gname.push_back("edge");
        } else {
            for (auto &[nm, SE] : seeds) {
                int k = SE.size(); vector<vector<int>> sadj(k + 1);
                for (auto [a, b] : SE) { sadj[a].push_back(b); sadj[b].push_back(a); }
                vector<int> ord = {0}, par(k + 1, -1); vector<char> vis(k + 1, 0); vis[0] = 1;
                for (size_t h = 0; h < ord.size(); h++) for (int w : sadj[ord[h]]) if (!vis[w]) { vis[w] = 1; par[w] = ord[h]; ord.push_back(w); }
                vector<vector<int>> emb; vector<int> f(k + 1, -1);
                vector<char> uv(n, 0); embed(k, sadj, ord, par, 0, f, uv, emb, 200000);
                vector<Start> st;
                for (auto &e : emb) { Start S; S.m = k; S.name = nm; for (auto [a, b] : SE) S.lo[b - a] = a; for (int x = 0; x <= k; x++) S.mp[x] = e[x]; st.push_back(S); }
                if (!gname.empty() && gname.back() == nm) groups.back().insert(groups.back().end(), st.begin(), st.end());
                else { groups.push_back(st); gname.push_back(nm); }   // consecutive seeds with one name = one group
            }
        }
        int bestR = -1; vector<array<int,3>> bestP; Start bestS; int exK = -1; string status = "notfound", sname = "";
        if (mode == "seed") {
            int ng = groups.size();
            // share time between seeds: each seed gets an equal slice of what is left, in file order
            for (int gi = 0; gi < ng && bestR < 0; gi++) {
                if (groups[gi].empty()) continue;
                double tl = elapsed() + (cap - elapsed()) / (ng - gi);
                GENERAL = true; vector<array<int,3>> p; int which;
                int res = search(groups[gi], INT_MAX, tl, p, which);
                if (res == 1) { bestP = p; bestS = groups[gi][which]; bestR = runsOf(bestS, p); status = "found"; sname = gname[gi]; }
            }
        } else if (mode == "konly") {
            GENERAL = false; vector<array<int,3>> q; int w2; int Kb = atoi(getenv("KONLY"));
            int r2 = search(groups[0], Kb, cap, q, w2);
            if (r2 == 1) { bestP = q; bestS = groups[0][w2]; bestR = runsOf(bestS, q); status = "found"; }
            else if (r2 == 0) { exK = Kb; status = "exhausted-none"; }
        } else if (mode == "any") {
            GENERAL = true; vector<array<int,3>> p; int which;
            int res = search(groups[0], INT_MAX, cap, p, which);
            if (res == 1) { bestP = p; bestS = groups[0][which]; bestR = runsOf(bestS, p); status = "found"; }
            else if (res == 0) status = "exhausted-none";
        } else {
            // runs mode.  Phase 1: ascending run budget K = 0..KMAX, slice frac[K] of the cap each, stop at the
            // first success (small K prunes hard, so these searches are fast and often complete).
            // Phase 2: no budget, with whatever time is left.  Phase 3: retry K = found-1 downward with the rest.
            const int KMAX = 6; double frac[KMAX + 1] = {0.03, 0.12, 0.12, 0.10, 0.08, 0.06, 0.05};
            GENERAL = false;
            for (int Kb = 0; Kb <= KMAX && bestR < 0; Kb++) {
                vector<array<int,3>> q; int w2;
                int r2 = search(groups[0], Kb, elapsed() + cap * frac[Kb], q, w2);
                if (r2 == 1) { bestP = q; bestS = groups[0][w2]; bestR = runsOf(bestS, q); status = "found"; }
                else if (r2 == 0 && exK == Kb - 1) exK = Kb;
            }
            if (bestR < 0) {
                GENERAL = true; vector<array<int,3>> p; int which;
                int res = search(groups[0], INT_MAX, cap * 0.75, p, which);
                if (res == 1) { bestP = p; bestS = groups[0][which]; bestR = runsOf(bestS, p); status = "found"; }
                else if (res == 0) status = "exhausted-none";
            }
            GENERAL = false;
            while (bestR > exK + 1 && elapsed() < cap) {
                int Kb = bestR - 1; vector<array<int,3>> q; int w2;
                int r2 = search(groups[0], Kb, cap, q, w2);
                if (r2 == 1) { bestP = q; bestS = groups[0][w2]; bestR = runsOf(bestS, q); }
                else { if (r2 == 0 && exK == Kb - 1) exK = Kb; break; }
            }
        }
        printf("%s n=%d status=%s runs=%d exK=%d time=%.2f", tag.c_str(), n, status.c_str(), bestR, exK, elapsed());
        if (bestR >= 0) {
            printf(" start=%s:", sname.empty() ? "edge" : sname.c_str());
            for (int d = 1; d <= bestS.m; d++) printf("%s%d-%d", d > 1 ? "," : "", bestS.lo[d], bestS.lo[d] + d);
            printf(" map="); for (int x = 0; x <= bestS.m; x++) printf("%s%d", x ? "," : "", bestS.mp[x]);
            printf(" moves="); for (size_t i = 0; i < bestP.size(); i++) printf("%s%d.%d.%d", i ? "," : "", bestP[i][0], bestP[i][1], bestP[i][2]);
        }
        printf(" tree=%s\n", line.substr(line.find(' ') + 1).c_str());
        fflush(stdout);
    }
}
