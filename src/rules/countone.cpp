// countone.cpp: number of graceful labellings of given trees, and for each leaf y that of T - y.
// Input: one tree per line, "name : p1 p2 ... p_{n-1}" (parent of node i, node 0 the start).
// Prints for each tree N(T), the best leaf's ratio N(T)/N(T-y) and the worst one.
// Build: g++ -O2 -std=c++17 -o countone countone.cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef long double ld;
static int n; static int par[40], ord_[40], prevSib[40], lab[40];
static bool usedL[64], usedD[64]; static u64 cnt; static double deadline;
static double now() { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
static u64 ticks; static bool out_;
static void rec(int i) {
    if (i == n) { cnt++; return; }
    if ((++ticks & 0xfffff) == 0 && now() > deadline) out_ = true;
    if (out_) return;
    int v = ord_[i], p = lab[par[v]];
    int lo = prevSib[v] >= 0 ? lab[prevSib[v]] + 1 : 0;
    for (int a = lo; a < n; a++) {
        if (usedL[a]) continue;
        int d = abs(a - p);
        if (usedD[d]) continue;
        usedL[a] = usedD[d] = true; lab[v] = a;
        rec(i + 1);
        usedL[a] = usedD[d] = false;
    }
}
// count labellings of the tree given by adjacency, as bijections
static ld countTree(const vector<vector<int>>& g) {
    n = g.size();
    int root = 0; for (int i = 0; i < n; i++) if (g[i].size() > g[root].size()) root = i;
    // breadth first order, sibling leaves next to each other
    vector<int> order = {root}, pa(n, -1);
    for (size_t h = 0; h < order.size(); h++) {
        int v = order[h]; vector<int> kids; for (int u : g[v]) if (u != pa[v]) kids.push_back(u);
        stable_sort(kids.begin(), kids.end(), [&](int a, int b) { return g[a].size() > g[b].size(); });
        for (int u : kids) { pa[u] = v; order.push_back(u); }
    }
    ld mult = 1;
    for (int i = 0; i < n; i++) { ord_[i] = order[i]; prevSib[i] = -1; }
    for (int v = 0; v < n; v++) par[v] = pa[v];
    vector<int> lastLeaf(n, -1), nleaf(n, 0);
    for (int v : order) if (v != root && g[v].size() == 1) { int p = pa[v]; prevSib[v] = lastLeaf[p]; lastLeaf[p] = v; mult *= ++nleaf[p]; }
    memset(usedL, 0, sizeof usedL); memset(usedD, 0, sizeof usedD); cnt = 0; usedD[0] = true;
    // start node on the lower half; the mirror image a -> n-1-a gives the rest
    ld total = 0;
    for (int a = 0; 2 * a <= n - 1; a++) {
        u64 before = cnt; lab[root] = a; usedL[a] = true; rec(1); usedL[a] = false;
        total += (ld)(cnt - before) * (2 * a == n - 1 ? 1 : 2);
    }
    return total * mult;
}
static string key(const vector<vector<int>>& g, int v, int p) {
    vector<string> c; for (int u : g[v]) if (u != p) c.push_back(key(g, u, v));
    sort(c.begin(), c.end()); string s = "("; for (auto& x : c) s += x; return s + ")";
}
int main(int argc, char** argv) {
    double budget = argc > 1 ? atof(argv[1]) : 400;
    string line;
    while (getline(cin, line)) {
        size_t c = line.find(':'); if (c == string::npos) continue;
        string name = line.substr(0, c); istringstream is(line.substr(c + 1));
        vector<vector<int>> g(1); int p;
        while (is >> p) { int i = g.size(); g.push_back({p}); g[p].push_back(i); }
        deadline = now() + budget; out_ = false; double t0 = now();
        ld N = countTree(g);
        if (out_) { printf("%s n=%zu timeout\n", name.c_str(), g.size()); continue; }
        ld best = 0, worst = 1e30; set<string> seen; bool to = false;
        for (int y = 0; y < (int)g.size(); y++) if (g[y].size() == 1) {
            vector<vector<int>> h; auto id = [&](int v) { return v > y ? v - 1 : v; };
            for (int v = 0; v < (int)g.size(); v++) if (v != y) { h.push_back({}); for (int u : g[v]) if (u != y) h.back().push_back(id(u)); }
            // one leaf for each place up to symmetry
            if (!seen.insert(key(g, y, -1)).second) continue;
            deadline = now() + budget; out_ = false;
            ld M = countTree(h);
            if (out_) { to = true; continue; }
            best = max(best, N / M); worst = min(worst, N / M);
        }
        printf("%s n=%zu N=%.6Lg best=%.3Lf worst=%.3Lf%s (%.0fs)\n", name.c_str(), g.size(), N, best, worst, to ? " (some leaf timed out)" : "", now() - t0);
        fflush(stdout);
    }
}
