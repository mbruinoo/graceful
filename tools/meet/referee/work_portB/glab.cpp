// Referee port_B: print every graceful labelling of a tree (labels 0..n-1, edge differences 1..n-1).
// stdin: n, then n-1 edges "u v" (0-based). stdout: one line per labelling, label of vertex 0..n-1.
#include <cstdio>
#include <vector>
using namespace std;
int n; vector<vector<int>> adj; vector<int> ord, par, lab; vector<char> usedL, usedD;
void rec(int i) {
    if (i == n) { for (int v = 0; v < n; v++) printf("%d%c", lab[v], v + 1 < n ? ' ' : '\n'); return; }
    int v = ord[i], p = par[v];
    for (int d = 1; d < n; d++) if (!usedD[d]) for (int s = -1; s <= 1; s += 2) {
        int l = lab[p] + s * d; if (l < 0 || l >= n || usedL[l]) continue;
        usedL[l] = usedD[d] = 1; lab[v] = l; rec(i + 1); usedL[l] = usedD[d] = 0;
    }
}
int main() {
    scanf("%d", &n); adj.assign(n, {}); for (int i = 0; i < n - 1; i++) { int a, b; scanf("%d %d", &a, &b); adj[a].push_back(b); adj[b].push_back(a); }
    par.assign(n, -1); vector<char> seen(n, 0); ord.push_back(0); seen[0] = 1;
    for (size_t i = 0; i < ord.size(); i++) for (int w : adj[ord[i]]) if (!seen[w]) { seen[w] = 1; par[w] = ord[i]; ord.push_back(w); }
    lab.assign(n, -1); usedL.assign(n, 0); usedD.assign(n, 0);
    for (int l = 0; l < n; l++) { lab[0] = l; usedL[l] = 1; rec(1); usedL[l] = 0; }
}
