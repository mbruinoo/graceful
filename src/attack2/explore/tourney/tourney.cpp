// tourney.cpp : existential chain test for (peeling rule R, class C, moves) on every tree of a file.
// For each tree: is there a chain of placements (every one graceful, every step an L or D move as allowed)
// whose order of vertex arrival, read backwards, obeys the peeling rule R, with every placement in class C?
// Exhaustive DFS with a memo of dead states; every step is checked directly from the definition of graceful.
//
// Usage: ./tourney RULE MOVES CLASS ROOTQ < trees     (trees: "u v u v ..." per line, as gentrees.py)
//   RULE : ANY LPE DPE DEEP BFSF DFS DFSH DFSL SPINE SIBF SIBP COUSIN
//   MOVES: L D LD
//   CLASS: ALL ROOT0 ROOTEND ALPHA ONESIDE TPROOT TPWALK
//   ROOTQ: N (unrooted) E (some root) A (every root) C (centre root(s), some)
// Output: one line per failing tree ("FAIL n=.. edges [root info]"), then "SUM n=.. trees=.. pass=.. time=..".
#include <bits/stdc++.h>
using namespace std;
typedef unsigned int U;
int n; vector<pair<int,int>> E; vector<int> adj[32];
string RULE, MOVES, CLS, RQ; bool useL, useD;
int root; int par[32], dep[32]; U sub[32], pathm[32]; // rooted data
int ord_[32]; int rk[32]; // fixed order
int spineDist[32]; U spineMask;
int maxdepAll;

struct St { signed char lab[32]; U mask; int m; int last; int prevpar; };

// ---------- tree utilities on induced subsets ----------
int bfsFar(U S, int s, int *dist) { // distances inside S from s; returns ecc
    for (int i = 0; i < n; i++) dist[i] = -1;
    int q[32], h = 0, t = 0; q[t++] = s; dist[s] = 0; int ecc = 0;
    while (h < t) { int x = q[h++]; ecc = max(ecc, dist[x]);
        for (int y : adj[x]) if ((S >> y & 1) && dist[y] < 0) { dist[y] = dist[x] + 1; q[t++] = y; } }
    return ecc;
}
int diamOf(U S) { int d[32]; int s = __builtin_ctz(S); bfsFar(S, s, d); int far = s;
    for (int i = 0; i < n; i++) if ((S >> i & 1) && d[i] > d[far]) far = i; return bfsFar(S, far, d); }
int degIn(U S, int v) { int c = 0; for (int y : adj[v]) if (S >> y & 1) c++; return c; }

void rootAt(int r) {
    root = r; for (int i = 0; i < n; i++) par[i] = -1;
    int q[32], h = 0, t = 0; q[t++] = r; dep[r] = 0; vector<int> order;
    vector<bool> seen(n); seen[r] = true;
    while (h < t) { int x = q[h++]; order.push_back(x);
        for (int y : adj[x]) if (!seen[y]) { seen[y] = true; par[y] = x; dep[y] = dep[x] + 1; q[t++] = y; } }
    for (int i = n - 1; i >= 0; i--) { int x = order[i]; sub[x] |= 0; }
    for (int i = 0; i < n; i++) sub[i] = 1u << i;
    for (int i = n - 1; i >= 1; i--) { int x = order[i]; sub[par[x]] |= sub[x]; }
    for (int i = 0; i < n; i++) { U p = 0; int x = i; while (x >= 0) { p |= 1u << x; x = par[x]; } pathm[i] = p; }
    maxdepAll = 0; for (int i = 0; i < n; i++) maxdepAll = max(maxdepAll, dep[i]);
}
// canonical string of rooted subtree (AHU)
string canon(int x) { vector<string> c; for (int y : adj[x]) if (y != par[x]) c.push_back(canon(y));
    sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
int subsz(int x) { return __builtin_popcount(sub[x]); }
void fixedOrder(const string &kind) { // BFSF, DFSH, DFSL
    vector<vector<int>> ch(n);
    for (int x = 0; x < n; x++) { for (int y : adj[x]) if (y != par[x]) ch[x].push_back(y);
        bool heavy = (kind != "DFSL");
        sort(ch[x].begin(), ch[x].end(), [&](int a, int b) { int sa = subsz(a), sb = subsz(b);
            if (sa != sb) return heavy ? sa > sb : sa < sb; return canon(a) < canon(b); }); }
    int k = 0;
    if (kind == "BFSF") { int q[32], h = 0, t = 0; q[t++] = root; while (h < t) { int x = q[h++]; ord_[k++] = x; for (int y : ch[x]) q[t++] = y; } }
    else { function<void(int)> go = [&](int x) { ord_[k++] = x; for (int y : ch[x]) go(y); }; go(root); }
    for (int i = 0; i < n; i++) rk[ord_[i]] = i;
}

// ---------- the rule: may v be the last arrival of T = S + v (given the previous last)? ----------
bool ruleAllows(U S, int v, int last) {
    U T = S | (1u << v);
    if (RULE == "ANY" || RULE == "SIBP") return true;
    if (RULE == "LPE") { int d[32]; return bfsFar(T, v, d) == diamOf(T); }
    if (RULE == "DEEP" || RULE == "COUSIN") { // all vertices shallower than v already present, none deeper
        for (int i = 0; i < n; i++) { if ((T >> i & 1) && dep[i] > dep[v]) return false;
            if (!(T >> i & 1) && dep[i] < dep[v]) return false; } return true; }
    if (RULE == "BFSF" || RULE == "DFSH" || RULE == "DFSL") { int k = __builtin_popcount(S); return ord_[k] == v && (S == ((k == 0) ? 0u : S)) && [&]{ for (int i = 0; i < k; i++) if (!(S >> ord_[i] & 1)) return false; return true; }(); }
    if (RULE == "DFS") { if (!(pathm[last] >> par[v] & 1)) return false;
        U off = T & ~pathm[v]; for (int w = 0; w < n; w++) if (off >> w & 1) if ((sub[w] & T) != sub[w]) return false; return true; }
    if (RULE == "SPINE") { bool spineDone = (S & spineMask) == spineMask;
        if (!spineDone) return (spineMask >> v & 1) && (S & ~spineMask) == 0;
        for (int i = 0; i < n; i++) if (!(T >> i & 1) && spineDist[i] < spineDist[v]) return false; return true; }
    if (RULE == "SIBF") { // forced: if T has a vertex with >=2 leaf neighbours, single steps not allowed
        for (int x = 0; x < n; x++) if (T >> x & 1) { int c = 0; for (int y : adj[x]) if ((T >> y & 1) && degIn(T, y) == 1) c++; if (c >= 2) return false; }
        return true; }
    if (RULE == "DPE") return false; // D only
    return true;
}
bool pairAllows(U S, int a, int b, int last, int &newlast) { // a then b, both hang on S
    U T = S | (1u << a) | (1u << b);
    if (RULE == "SIBF" || RULE == "SIBP") { // sibling leaves of the same parent
        int pa = -1, pb = -1; for (int y : adj[a]) if (S >> y & 1) pa = y; for (int y : adj[b]) if (S >> y & 1) pb = y;
        newlast = b; return pa == pb; }
    if (RULE == "DPE") { int d[32]; bfsFar(T, a, d); newlast = b; return d[b] == diamOf(T); }
    if (RULE == "COUSIN") { if (!(ruleAllows(S | (1u << a), b, last) && ruleAllows(S, a, last))) return false;
        newlast = b; return par[a] != par[b] && par[par[a]] == par[par[b]]; }
    if (!ruleAllows(S | (1u << a), b, a) ) return false; // b is the last arrival of T
    if (!ruleAllows(S, a, last)) return false;           // a is the last arrival of T - b
    newlast = b; return true;
}

// ---------- classes ----------
bool inClass(const St &s) {
    if (CLS == "ALL" || CLS == "TPROOT" || CLS == "TPWALK") return true;
    if (CLS == "ROOT0") return s.lab[root] == 0;
    if (CLS == "ROOTEND") return s.lab[root] == 0 || s.lab[root] == s.m;
    if (CLS == "ALPHA") { // exists k: every edge joins <=k and >k
        for (int k = 0; k < s.m; k++) { bool ok = true;
            for (auto &e : E) if ((s.mask >> e.first & 1) && (s.mask >> e.second & 1)) { int a = s.lab[e.first], b = s.lab[e.second]; if ((a <= k) == (b <= k)) { ok = false; break; } }
            if (ok) return true; } return false; }
    if (CLS == "ONESIDE") { for (int u = 0; u < n; u++) if (s.mask >> u & 1) { int lo = 0, hi = 0;
            for (int w = 0; w < n; w++) if (w != u && (s.mask >> w & 1) && (sub[u] >> w & 1)) { if (s.lab[w] < s.lab[u]) lo++; else hi++; }
            if (lo && hi) return false; } return true; }
    return true;
}

// ---------- search ----------
unordered_set<string> dead; long nodes; long NODECAP = 20000000; bool capped;
string key(const St &s) { string k(n + 1, 0); for (int i = 0; i < n; i++) k[i] = s.lab[i]; k[n] = (RULE == "DFS") ? s.last : (CLS == "TPWALK" ? s.prevpar : 0); return k; }
int parentIn(U S, int v) { for (int y : adj[v]) if (S >> y & 1) return y; return -1; }

bool dfs(const St &s) {
    if (s.mask == (n >= 32 ? ~0u : (1u << n) - 1)) return true;
    if (++nodes > NODECAP) { capped = true; return false; }
    string k = key(s); if (dead.count(k)) return false;
    int m = s.m; int at[34]; for (int i = 0; i <= m; i++) at[i] = -1; for (int v = 0; v < n; v++) if (s.mask >> v & 1) at[s.lab[v]] = v;
    vector<int> fr; for (int v = 0; v < n; v++) if (!(s.mask >> v & 1) && parentIn(s.mask, v) >= 0) fr.push_back(v);
    if (useL) for (int v : fr) { if (!ruleAllows(s.mask, v, s.last)) continue; int p = parentIn(s.mask, v);
        for (int g = 0; g <= m + 1; g++) {
            U bits = 0; bool ok = true;
            for (auto &e : E) if ((s.mask >> e.first & 1) && (s.mask >> e.second & 1)) { int a = s.lab[e.first], b = s.lab[e.second]; a += a >= g; b += b >= g; int L = abs(a - b); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
            if (!ok) continue; int pl = s.lab[p] + (s.lab[p] >= g); int L = abs(g - pl); if (bits >> L & 1) continue;
            if (CLS == "TPROOT" || CLS == "TPWALK") { int r = L; int lr = g - r, rr = g + r - 1; if (lr < 0 || rr > m) continue;
                int other = (at[lr] == p) ? at[rr] : (at[rr] == p ? at[lr] : -2); if (other == -2) continue;
                if (CLS == "TPROOT" && other != root && p != root) continue;
                if (CLS == "TPWALK" && s.prevpar >= 0 && other != s.prevpar && p != s.prevpar) continue; }
            St t; t.mask = s.mask | (1u << v); t.m = m + 1; t.last = v; t.prevpar = p;
            for (int i = 0; i < n; i++) t.lab[i] = -1; for (int i = 0; i < n; i++) if (s.mask >> i & 1) t.lab[i] = s.lab[i] + (s.lab[i] >= g); t.lab[v] = g;
            if (!inClass(t)) continue; if (dfs(t)) return true; if (capped) return false; } }
    if (useD && fr.size() >= 2) {
        // valid gap pairs with their two free lengths
        struct GP { int g1, g2, f1, f2; }; vector<GP> gps;
        for (int g1 = 0; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1; g2++) { U bits = 0; bool ok = true;
            for (auto &e : E) if ((s.mask >> e.first & 1) && (s.mask >> e.second & 1)) { int a = s.lab[e.first], b = s.lab[e.second]; a += (a >= g1) + (a >= g2); b += (b >= g1) + (b >= g2); int L = abs(a - b); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
            if (!ok) continue; int f[2], c = 0; for (int L = 1; L <= m + 2; L++) if (!(bits >> L & 1)) { if (c < 2) f[c] = L; c++; } if (c != 2) continue; gps.push_back({g1, g2, f[0], f[1]}); }
        for (int ia = 0; ia < (int)fr.size(); ia++) for (int ib = 0; ib < (int)fr.size(); ib++) if (ia != ib) {
            int a = fr[ia], b = fr[ib]; int nl; if (!pairAllows(s.mask, a, b, s.last, nl)) continue;
            int pa = parentIn(s.mask, a), pb = parentIn(s.mask, b);
            for (auto &q : gps) { int X = q.g1, Y = q.g2 + 1; int la = s.lab[pa] + (s.lab[pa] >= q.g1) + (s.lab[pa] >= q.g2), lb = s.lab[pb] + (s.lab[pb] >= q.g1) + (s.lab[pb] >= q.g2);
                for (int sw = 0; sw < 2; sw++) { int xa = sw ? Y : X, xb = sw ? X : Y; int A = abs(xa - la), B = abs(xb - lb);
                    if (!((A == q.f1 && B == q.f2) || (A == q.f2 && B == q.f1))) continue;
                    St t; t.mask = s.mask | (1u << a) | (1u << b); t.m = m + 2; t.last = nl; t.prevpar = pb;
                    for (int i = 0; i < n; i++) t.lab[i] = -1; for (int i = 0; i < n; i++) if (s.mask >> i & 1) t.lab[i] = s.lab[i] + (s.lab[i] >= q.g1) + (s.lab[i] >= q.g2); t.lab[a] = xa; t.lab[b] = xb;
                    if (!inClass(t)) continue; if (dfs(t)) return true; if (capped) return false; } } }
    }
    dead.insert(k); return false;
}

// bases: edge (2 vertices) or P3, added in a rule-legal order from the first vertex
bool tryAll(bool rooted) {
    dead.clear(); nodes = 0; capped = false;
    vector<vector<int>> seqs; // ordered base sequences
    bool needOdd = (MOVES == "D") && (n % 2 == 1);
    for (auto &e : E) for (int sw = 0; sw < 2; sw++) { int a = sw ? e.second : e.first, b = sw ? e.first : e.second;
        if (rooted && a != root) continue;
        if (!needOdd) { if (RULE == "DPE" || RULE == "SIBF" || ruleAllows(1u << a, b, a)) seqs.push_back({a, b}); }
        else for (int c : adj[a]) if (c != b) { if (RULE == "DPE" || RULE == "SIBF" || (ruleAllows(1u << a, b, a) && ruleAllows((1u << a) | (1u << b), c, b))) seqs.push_back({a, b, c}); }
        if (needOdd) for (int c : adj[b]) if (c != a) { if (RULE == "DPE" || RULE == "SIBF" || (ruleAllows(1u << a, b, a) && ruleAllows((1u << a) | (1u << b), c, b))) seqs.push_back({a, b, c}); } }
    for (auto &q : seqs) {
        vector<vector<int>> labs; // placements of the base
        if (q.size() == 2) { labs.push_back({0, 1}); labs.push_back({1, 0}); }
        else { // path q0-q1-q2 or star centre: find centre
            int c = -1; for (int i = 0; i < 3; i++) { int d = 0; for (int j = 0; j < 3; j++) if (i != j) for (int y : adj[q[i]]) if (y == q[j]) d++; if (d == 2) c = i; }
            for (int cl : {0, 2}) for (int sw = 0; sw < 2; sw++) { vector<int> L(3); L[c] = cl; int o1 = (c + 1) % 3, o2 = (c + 2) % 3; if (sw) swap(o1, o2);
                if (cl == 0) { L[o1] = 1; L[o2] = 2; } else { L[o1] = 0; L[o2] = 1; } labs.push_back(L); } }
        for (auto &L : labs) { St s; s.mask = 0; for (int i = 0; i < n; i++) s.lab[i] = -1;
            for (size_t i = 0; i < q.size(); i++) { s.lab[q[i]] = L[i]; s.mask |= 1u << q[i]; } s.m = q.size() - 1; s.last = q.back(); s.prevpar = -1;
            if (!inClass(s)) continue; if (dfs(s)) return true; if (capped) return false; } }
    return false;
}

int main(int argc, char **argv) {
    RULE = argv[1]; MOVES = argv[2]; CLS = argv[3]; RQ = argv[4];
    useL = MOVES.find('L') != string::npos; useD = MOVES.find('D') != string::npos;
    if (getenv("NODECAP")) NODECAP = atol(getenv("NODECAP"));
    string line; int cnt = 0, pass = 0, capc = 0; int nn = -1; auto T0 = chrono::steady_clock::now();
    int maxfail = getenv("MAXFAIL") ? atoi(getenv("MAXFAIL")) : 3; int nfail = 0;
    while (getline(cin, line)) { istringstream is(line); vector<int> v; int x; while (is >> x) v.push_back(x); if (v.empty()) continue;
        E.clear(); n = v.size() / 2 + 1; nn = n; for (int i = 0; i < n; i++) adj[i].clear();
        for (size_t i = 0; i < v.size(); i += 2) { E.push_back({v[i], v[i + 1]}); adj[v[i]].push_back(v[i + 1]); adj[v[i + 1]].push_back(v[i]); }
        cnt++; bool ok; string info;
        vector<int> roots; bool rooted = !(RQ == "N");
        if (RQ == "N") roots = {-1};
        else if (RQ == "C") { U all = (1u << n) - 1; int best = 99; int d[32]; for (int i = 0; i < n; i++) best = min(best, bfsFar(all, i, d)); for (int i = 0; i < n; i++) if (bfsFar(all, i, d) == best) roots.push_back(i); }
        else for (int i = 0; i < n; i++) roots.push_back(i);
        bool any = false, all = true; bool cap = false; vector<int> badroots;
        bool needRoot = (RULE == "DEEP" || RULE == "DFS" || RULE == "BFSF" || RULE == "DFSH" || RULE == "DFSL" || RULE == "COUSIN" || CLS == "ROOT0" || CLS == "ROOTEND" || CLS == "ONESIDE" || CLS == "TPROOT");
        for (int r : roots) {
            if (r >= 0) rootAt(r); else rootAt(0);
            if (RULE == "BFSF" || RULE == "DFSH" || RULE == "DFSL") fixedOrder(RULE);
            bool okr = false;
            if (RULE == "SPINE") { // some longest path as spine
                U all = (1u << n) - 1; int D = diamOf(all); int d[32];
                for (int a = 0; a < n && !okr; a++) { bfsFar(all, a, d); for (int b = a + 1; b < n && !okr; b++) if (d[b] == D) {
                    rootAt(a); spineMask = pathm[b]; // path a..b
                    int dd[32]; for (int i = 0; i < n; i++) { spineDist[i] = 99; } for (int i = 0; i < n; i++) if (spineMask >> i & 1) { bfsFar(all, i, dd); for (int j = 0; j < n; j++) spineDist[j] = min(spineDist[j], dd[j]); }
                    okr = tryAll(false); if (capped) cap = true; } }
            } else { okr = tryAll(needRoot && r >= 0); if (capped) cap = true; }
            if (okr) any = true; else { all = false; badroots.push_back(r); }
            if (RQ == "E" || RQ == "C" || RQ == "N") { if (any) break; }
            else if (!all) break;
        }
        ok = (RQ == "A") ? all : any;
        if (cap) capc++;
        if (ok) pass++; else if (nfail < maxfail) { nfail++; cout << "FAIL n=" << n << " edges " << line; if (RQ == "A") cout << " badroot " << badroots[0]; if (cap) cout << " (CAP)"; cout << endl; }
    }
    double el = chrono::duration<double>(chrono::steady_clock::now() - T0).count();
    cout << "SUM n=" << nn << " trees=" << cnt << " pass=" << pass << " capped=" << capc << " time=" << el << endl;
}
