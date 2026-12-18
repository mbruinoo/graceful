// zerograce.cpp < instances : is there ANY graceful labelling of T with label 0 on r? Backtracking over vertices in
// BFS order from r, labels and lengths as bitmasks; time cap per instance (argv[1] seconds). Output: tag yes|no|cap
#include <bits/stdc++.h>
using namespace std;
int n, m; vector<int> adj[64]; vector<pair<int,int>> ord; int lab[64]; unsigned long long usedV, usedL; long cnt; double CAP; chrono::steady_clock::time_point T0; bool cut;
bool go(size_t i) {
    if (i == ord.size()) return true;
    if ((++cnt & 4095) == 0 && chrono::duration<double>(chrono::steady_clock::now() - T0).count() > CAP) { cut = true; return false; }
    int y = ord[i].first, p = ord[i].second, a = lab[p];
    for (int L = m; L >= 1; L--) { if (usedL >> L & 1) continue;
        for (int z : {a + L, a - L}) { if (z < 0 || z > m || (usedV >> z & 1)) continue;
            lab[y] = z; usedV |= 1ULL << z; usedL |= 1ULL << L;
            if (go(i + 1)) return true; usedV &= ~(1ULL << z); usedL &= ~(1ULL << L); if (cut) return false; } }
    return false;
}
int main(int argc, char **argv) { CAP = atof(argv[1]); string line;
    while (getline(cin, line)) { istringstream is(line); string tag; int r; is >> tag >> r; int u, v; n = 0; vector<pair<int,int>> E;
        while (is >> u >> v) { E.push_back({u, v}); n = max(n, max(u, v) + 1); } m = n - 1;
        for (int i = 0; i < n; i++) adj[i].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
        ord.clear(); vector<int> seen(n, 0), q{r}; seen[r] = 1; for (size_t h = 0; h < q.size(); h++) for (int y : adj[q[h]]) if (!seen[y]) { seen[y] = 1; q.push_back(y); ord.push_back({y, q[h]}); }
        lab[r] = 0; usedV = 1; usedL = 1; cnt = 0; cut = false; T0 = chrono::steady_clock::now();
        bool ok = go(0); printf("%s %s\n", tag.c_str(), ok ? "yes" : cut ? "cap" : "no"); fflush(stdout); } }
