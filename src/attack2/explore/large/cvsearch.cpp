// Targeted search: is tree T built by a caterpillar seed (end insertions) followed by at most K
// conveyor runs (README §15, Lemma C / Lemma E)?  Every new point is mapped into T as it is created.
// Input lines: "<tag> a-b a-b ..." (edges of T, vertices 0..n-1).  Usage: ./cvsearch K [maxstates]
// Output per tree: "<tag> runs=<least k <= K or -1> seed=<edges> | gap g r | word ... | final=<edges>"
// A run = insertions at one gap that persists by Lemma C: letter 'a' feeds the left receiver g-r
// (gap stays g), 'b' feeds the right receiver g+r-1 (gap becomes g+1).
// Pruning (exact): in the last run, a vertex outside the window [g-r, g+r-1] can never be fed again,
// so it must already have its full degree.
#include <bits/stdc++.h>
using namespace std;
int n, K; long MAXST = 20000000;
vector<int> adjT[64]; int degT[64]; string dcode[64][64];
string rcode(int v, int p) { vector<string> c; for (int w : adjT[v]) if (w != p) c.push_back(rcode(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
struct St { int m; vector<int> lo; vector<int> mp; int cnt, g; int let = 0; };
bool SINGLE = false;
unordered_set<string> seen; long nstates;
vector<string> moves;
string key(const St &s) {
    string k; k.reserve(2 * s.m + 8);
    k += char(s.cnt); k += char(s.g + 1); k += char(s.let);
    for (int d = 1; d <= s.m; d++) k += char(s.lo[d]);
    for (int x = 0; x <= s.m; x++) { int v = s.mp[x]; k += char(degT[v] == 1 ? 100 + adjT[v][0] : v); }
    return k;
}
int usable(const St &s, int g) {
    int k = 0, mn = 999;
    for (int d = 1; d <= s.m; d++) { int a = s.lo[d], b = a + d; if (a <= g - 1 && b >= g) { k++; mn = min(mn, d); } }
    int r = s.m + 1 - k; if (k > 0 && mn != r) return -1; return r;
}
St ins(const St &s, int g, int t, int r, int newv) {
    St y; y.m = s.m + 1; y.lo.assign(y.m + 1, 0); y.mp.assign(y.m + 1, 0); y.cnt = s.cnt; y.g = s.g;
    for (int d = 1; d <= s.m; d++) { int L = d >= r ? d + 1 : d; int a = s.lo[d] >= g ? s.lo[d] + 1 : s.lo[d]; y.lo[L] = a; }
    int tn = t >= g ? t + 1 : t; y.lo[r] = min(tn, g);
    for (int x = 0; x <= s.m; x++) y.mp[x >= g ? x + 1 : x] = s.mp[x];
    y.mp[g] = newv; return y;
}
// candidate new T-vertices to hang on T-vertex v (one per isomorphism class of unused neighbour)
vector<int> cands(const St &s, int v) {
    vector<char> used(n, 0); for (int x = 0; x <= s.m; x++) used[s.mp[x]] = 1;
    vector<int> out; set<string> cls;
    for (int w : adjT[v]) if (!used[w] && cls.insert(dcode[v][w]).second) out.push_back(w);
    return out;
}
bool okprune(const St &s) {
    if (s.cnt < K || s.g < 0) return true;
    int r = usable(s, s.g); int lo = s.g - r, hi = s.g + r - 1;
    vector<int> dp(s.m + 1, 0); for (int d = 1; d <= s.m; d++) { dp[s.lo[d]]++; dp[s.lo[d] + d]++; }
    for (int x = 0; x <= s.m; x++) if ((x < lo || x > hi) && dp[x] != degT[s.mp[x]]) return false;
    return true;
}
bool dfs(const St &s) {
    if (s.m + 1 == n) return true;
    if (!okprune(s)) return false;
    if (!seen.insert(key(s)).second) return false;
    if (++nstates > MAXST) return false;
    // conveyor feeds
    if (s.g >= 0) {
        int g = s.g, r = usable(s, g);
        for (int side = 0; side < 2; side++) {
            int t = side ? g + r - 1 : g - r; if (t < 0 || t > s.m) continue;
            if (SINGLE && s.let && s.let != side + 1) continue;
            for (int w : cands(s, s.mp[t])) {
                St y = ins(s, g, t, r, w); y.g = side ? g + 1 : g; y.let = side + 1;
                moves.push_back(side ? "b" : "a");
                if (dfs(y)) return true; moves.pop_back();
            }
        }
    }
    // start a new run
    if (s.cnt < K) {
        for (int g = 1; g <= s.m; g++) {
            if (g == s.g) continue; if (usable(s, g) < 0) continue;
            St y = s; y.cnt = s.cnt + 1; y.g = g; y.let = 0;
            // record seed/placement at run start
            string rec = "|run" + to_string(y.cnt) + " placement=";
            for (int d = 1; d <= s.m; d++) rec += to_string(s.lo[d]) + "-" + to_string(s.lo[d] + d) + " ";
            rec += "gap=" + to_string(g) + " r=" + to_string(usable(s, g)) + " word=";
            moves.push_back(rec);
            if (dfs(y)) return true; moves.pop_back();
        }
    }
    // end insertions (seed phase only, Lemma E)
    if (s.cnt == 0) {
        for (int side = 0; side < 2; side++) {
            int t = side ? 0 : s.m, g = side ? s.m + 1 : 0;
            for (int w : cands(s, s.mp[t])) {
                St y = ins(s, g, t, s.m + 1, w); y.g = -1;
                moves.push_back(side ? "T" : "B");
                if (dfs(y)) return true; moves.pop_back();
            }
        }
    }
    return false;
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); if (argc > 2) MAXST = atol(argv[2]); SINGLE = getenv("SINGLE") != nullptr;
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; for (int i = 0; i < n; i++) { adjT[i].clear(); degT[i] = 0; }
        for (auto [a, b] : E) { adjT[a].push_back(b); adjT[b].push_back(a); degT[a]++; degT[b]++; }
        for (int v = 0; v < n; v++) for (int w : adjT[v]) dcode[v][w] = rcode(w, v);
        int found = -1; string wit; long tot = 0; bool capped = false;
        for (int k = 0; k <= K && found < 0; k++) {
            int saveK = K; K = k; seen.clear(); nstates = 0; moves.clear();
            set<string> tried;
            for (auto [a, b] : E) for (int o = 0; o < 2 && found < 0; o++) {
                int x = o ? b : a, y = o ? a : b;
                St s; s.m = 1; s.lo = {0, 0}; s.mp = {x, y}; s.cnt = 0; s.g = -1;
                if (dfs(s)) { found = k; for (auto &mv : moves) wit += mv; }
            }
            tot += nstates; if (nstates > MAXST) capped = true; K = saveK;
        }
        printf("%s runs=%d%s states=%ld %s\n", tag.c_str(), found, (found < 0 && capped) ? "(capped)" : "", tot, wit.c_str());
        fflush(stdout);
    }
}
