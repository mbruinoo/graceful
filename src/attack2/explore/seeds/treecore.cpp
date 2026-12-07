// treecore.cpp : for one tree per input line ("a-b a-b ..."), enumerate EVERY graceful labelling, reduce each to its core
// by removing removable leaves (Lemma LR; the core is unique by the diamond lemma), and report the smallest core size,
// how many labellings reach it, and one such core (as brackets sorted by length, labels 0..k).
// output: n  min-core  count-at-min  labellings  | core edges | original edges
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int n, m; vector<int> adj[40]; int ord[40], par[40], lab[40]; u64 usedL, usedD, total, atmin; int best; vector<pair<int,int>> E, bestcore;
int coreOf(vector<pair<int,int>> &C) { // C = labelled edges (lo,hi); reduce in place
    bool ch = true;
    while (ch && C.size() > 1) { ch = false; int M = C.size(); int deg[40] = {0}; for (auto &p : C) { deg[p.first]++; deg[p.second]++; }
        for (int i = 0; i < M && !ch; i++) for (int e = 0; e < 2 && !ch; e++) { int v = e ? C[i].second : C[i].first; if (deg[v] != 1) continue; int r = C[i].second - C[i].first; bool ok = true;
            for (int j = 0; j < M && ok; j++) if (j != i) ok = ((C[j].first < v && v < C[j].second) == (C[j].second - C[j].first > r));
            if (!ok) continue; C.erase(C.begin() + i); for (auto &p : C) { p.first -= p.first > v; p.second -= p.second > v; } ch = true; } }
    return C.size() + 1; }
void rec(int i) {
    if (i == n) { total++; vector<pair<int,int>> C; for (auto &e : E) C.push_back({min(lab[e.first], lab[e.second]), max(lab[e.first], lab[e.second])}); int k = coreOf(C);
        if (k < best) { best = k; atmin = 0; bestcore = C; } if (k == best) atmin++; return; }
    int u = ord[i], pl = lab[par[u]];
    for (int l = 0; l <= m; l++) { if (usedL >> l & 1) continue; int d = abs(l - pl); if (usedD >> d & 1) continue; lab[u] = l; usedL |= 1ULL << l; usedD |= 1ULL << d; rec(i + 1); usedL &= ~(1ULL << l); usedD &= ~(1ULL << d); }
}
int main() { string line;
    while (getline(cin, line)) { for (char &c : line) if (c == '-') c = ' '; istringstream is(line); E.clear(); int a, b, mx = 0; while (is >> a >> b) { E.push_back({a, b}); mx = max(mx, max(a, b)); } if (E.empty()) continue;
        n = mx + 1; m = n - 1; for (int i = 0; i < n; i++) adj[i].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
        // order: start at a vertex of largest degree, BFS
        int s = 0; for (int i = 0; i < n; i++) if (adj[i].size() > adj[s].size()) s = i; vector<int> q = {s}; vector<bool> seen(n, false); seen[s] = true; par[s] = -1;
        for (size_t h = 0; h < q.size(); h++) { ord[h] = q[h]; for (int t : adj[q[h]]) if (!seen[t]) { seen[t] = true; par[t] = q[h]; q.push_back(t); } }
        total = atmin = 0; best = 99; for (int l = 0; l <= m; l++) { lab[s] = l; usedL = 1ULL << l; usedD = 0; rec(1); }
        sort(bestcore.begin(), bestcore.end(), [](pair<int,int> p, pair<int,int> q) { return p.second - p.first < q.second - q.first; });
        printf("%d %d %llu %llu |", n, best, atmin, total); for (auto &p : bestcore) printf(" %d-%d", p.first, p.second); printf(" | %s\n", line.c_str()); fflush(stdout); }
}
