// univ.cpp : "universally insertable leaf".  For each tree T: is there a leaf v (MODE L) such that EVERY graceful
// labelling of T - v extends to a graceful labelling of T by one L move (new leaf v on its parent)?  MODE LD: a leaf v
// as before, or two non-adjacent leaves {v, w} such that every graceful labelling of T - v - w extends by one D move.
// If every tree had one, induction on n would prove the Graceful Tree Conjecture with no class at all.
// Also prints, per tree, the best leaf's fraction of extendable labellings.
// Usage: ./univ MODE < trees
#include <bits/stdc++.h>
using namespace std;
int n; vector<pair<int,int>> E; vector<int> adj[32];
vector<vector<int>> LABS; // labellings of current subtree (vertex -> label, -1 absent)
// enumerate graceful labellings of the subtree on mask
void enumLabs(unsigned mask) {
    LABS.clear(); vector<int> vs; for (int i = 0; i < n; i++) if (mask >> i & 1) vs.push_back(i);
    int m = vs.size() - 1; // BFS order inside mask
    vector<int> order = {vs[0]}, pr(n, -1); vector<bool> seen(n); seen[vs[0]] = true;
    for (size_t h = 0; h < order.size(); h++) for (int y : adj[order[h]]) if ((mask >> y & 1) && !seen[y]) { seen[y] = true; pr[y] = order[h]; order.push_back(y); }
    vector<int> lab(n, -1); vector<bool> ul(m + 1), uL(m + 1);
    function<void(int)> go = [&](int i) {
        if (i == (int)order.size()) { LABS.push_back(lab); return; }
        int v = order[i];
        for (int x = 0; x <= m; x++) if (!ul[x]) { if (i > 0) { int L = abs(x - lab[pr[v]]); if (L == 0 || uL[L]) continue; uL[L] = true; }
            ul[x] = true; lab[v] = x; go(i + 1); ul[x] = false; lab[v] = -1; if (i > 0) uL[abs(x - lab[pr[v]])] = false; }
    };
    go(0);
}
// backward buildability by L or D (Lemma 0 of dmove3/PROOF.txt): remove one leaf, or two non-adjacent leaves, close up
map<pair<unsigned, vector<int>>, bool> bmemo;
bool closeUpGraceful(const vector<int> &lab, unsigned S, vector<int> &out) {
    int m = __builtin_popcount(S) - 1; vector<int> used(m + 2, -1); vector<int> labsS; for (int i = 0; i < n; i++) if (S >> i & 1) labsS.push_back(lab[i]);
    sort(labsS.begin(), labsS.end()); out.assign(n, -1); for (int i = 0; i < n; i++) if (S >> i & 1) out[i] = lower_bound(labsS.begin(), labsS.end(), lab[i]) - labsS.begin();
    vector<bool> seen(m + 1); for (auto &e : E) if ((S >> e.first & 1) && (S >> e.second & 1)) { int L = abs(out[e.first] - out[e.second]); if (L < 1 || L > m || seen[L]) return false; seen[L] = true; } return true; }
bool buildable(const vector<int> &lab, unsigned S) {
    int k = __builtin_popcount(S); if (k <= 3) return true;
    auto key = make_pair(S, lab); auto it = bmemo.find(key); if (it != bmemo.end()) return it->second;
    bool r = false; vector<int> lv; for (int i = 0; i < n; i++) if (S >> i & 1) { int d = 0; for (int y : adj[i]) if (S >> y & 1) d++; if (d == 1) lv.push_back(i); }
    vector<int> nl;
    for (int l : lv) if (!r) { unsigned T = S & ~(1u << l); if (closeUpGraceful(lab, T, nl) && buildable(nl, T)) r = true; }
    for (size_t i = 0; i < lv.size() && !r; i++) for (size_t j = i + 1; j < lv.size() && !r; j++) { bool adjc = false; for (int y : adj[lv[i]]) if (y == lv[j]) adjc = true; if (adjc) continue;
        unsigned T = S & ~(1u << lv[i]) & ~(1u << lv[j]); if (closeUpGraceful(lab, T, nl) && buildable(nl, T)) r = true; }
    bmemo[key] = r; return r;
}
bool BUILDONLY = false;
void filterBuildable(unsigned S) { if (!BUILDONLY) return; vector<vector<int>> keep; for (auto &l : LABS) if (buildable(l, S)) keep.push_back(l); LABS.swap(keep); }
int parentIn(unsigned S, int v) { for (int y : adj[v]) if (S >> y & 1) return y; return -1; }
bool extL(const vector<int> &lab, unsigned S, int v, int m) {
    int p = parentIn(S, v);
    for (int g = 0; g <= m + 1; g++) { unsigned bits = 0; bool ok = true;
        for (auto &e : E) if ((S >> e.first & 1) && (S >> e.second & 1)) { int a = lab[e.first], b = lab[e.second]; a += a >= g; b += b >= g; int L = abs(a - b); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
        if (!ok) continue; int pl = lab[p] + (lab[p] >= g); if (!(bits >> abs(g - pl) & 1)) return true; }
    return false;
}
bool extD(const vector<int> &lab, unsigned S, int a, int b, int m) {
    int pa = parentIn(S, a), pb = parentIn(S, b);
    for (int g1 = 0; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1; g2++) { auto sh = [&](int z) { return z + (z >= g1) + (z >= g2); };
        unsigned bits = 0; bool ok = true;
        for (auto &e : E) if ((S >> e.first & 1) && (S >> e.second & 1)) { int L = abs(sh(lab[e.first]) - sh(lab[e.second])); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
        if (!ok) continue; int X = g1, Y = g2 + 1;
        for (int sw = 0; sw < 2; sw++) { int A = abs((sw ? Y : X) - sh(lab[pa])), B = abs((sw ? X : Y) - sh(lab[pb])); if (A != B && !(bits >> A & 1) && !(bits >> B & 1)) return true; } }
    return false;
}
int main(int argc, char **argv) {
    string MODE = argv[1]; BUILDONLY = argc > 2; string line; int cnt = 0, pass = 0, shown = 0; int nn = 0; double worst = 1;
    while (getline(cin, line)) { istringstream is(line); vector<int> v; int x; while (is >> x) v.push_back(x); if (v.empty()) continue;
        n = v.size() / 2 + 1; nn = n; E.clear(); for (int i = 0; i < n; i++) adj[i].clear();
        for (size_t i = 0; i < v.size(); i += 2) { E.push_back({v[i], v[i + 1]}); adj[v[i]].push_back(v[i + 1]); adj[v[i + 1]].push_back(v[i]); }
        cnt++; bmemo.clear(); unsigned all = (1u << n) - 1; bool ok = false; double best = 0; string bestDesc;
        vector<int> leaves; for (int i = 0; i < n; i++) if (adj[i].size() == 1) leaves.push_back(i);
        for (int l : leaves) { unsigned S = all & ~(1u << l); enumLabs(S); filterBuildable(S); int good = 0; for (auto &lab : LABS) if (extL(lab, S, l, n - 2)) good++;
            double f = LABS.empty() ? 0 : (double)good / LABS.size(); if (f > best) { best = f; bestDesc = "leaf " + to_string(l) + " " + to_string(good) + "/" + to_string(LABS.size()); }
            if (good == (int)LABS.size()) { ok = true; break; } }
        if (!ok && MODE == "LD") for (size_t i = 0; i < leaves.size() && !ok; i++) for (size_t j = i + 1; j < leaves.size() && !ok; j++) {
            int a = leaves[i], b = leaves[j]; if (parentIn(all, a) == b) continue; unsigned S = all & ~(1u << a) & ~(1u << b); if (n - 3 < 1) continue;
            enumLabs(S); filterBuildable(S); int good = 0; for (auto &lab : LABS) if (extD(lab, S, a, b, n - 3)) good++;
            double f = LABS.empty() ? 0 : (double)good / LABS.size(); if (f > best) { best = f; bestDesc = "pair " + to_string(a) + "," + to_string(b) + " " + to_string(good) + "/" + to_string(LABS.size()); }
            if (good == (int)LABS.size()) ok = true; }
        if (ok) pass++; else { worst = min(worst, best); if (shown < 3) { shown++; cout << "FAIL n=" << n << " edges " << line << " best " << bestDesc << endl; } }
    }
    cout << "SUM " << MODE << " n=" << nn << " trees=" << cnt << " pass=" << pass << " worst-best-fraction=" << worst << endl;
}
