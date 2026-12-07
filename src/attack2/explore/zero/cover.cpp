// For given (tree, vertex u) pairs: over ALL graceful labellings g of the tree, which README theorems hang
// k legs of length 2 at u for all large k?
//   P: parity cut (Theorem P): every odd length crosses p, the even lengths crossing are exactly those >= 2e
//      (2e in {m+1, m+2} if none), and d in {2e-1, 2e}        -> every k >= 1
//   C: clean cut (Theorem C): lengths crossing p are exactly those > t, and d = t+1  -> every k >= 2t+1 (best t kept)
//   A2: every length crosses p and d = 2 (alpha-labelling, u at distance 2 from the cut; a case of P with e = 1)
//   Z: g(u) = 0 or g(u) = m (Corollary 15.5 after complementing)  -> every k >= 2m+1
// d = p - g(u) if g(u) < p, else g(u) - p + 1.  Cuts p = 1..m (p = m+1 would put the gap above everything).
// stdin lines "u n x1 y1 x2 y2 ...".  Prints, per pair: #labellings, #with P, #with C (and least t), #with Z.
#include <bits/stdc++.h>
using namespace std;
int N, m, U; vector<int> adj[32]; vector<pair<int,int>> E; int ord[32], par[32], lab[32];
long long nl, nP, nC, nZ, nA; vector<int> exA; int bestT; vector<int> exP, exC;
void test() {
    nl++;
    if (lab[U] == 0 || lab[U] == m) nZ++;
    bool anyP = false, anyC = false, anyA = false;
    for (int p = 1; p <= m; p++) {
        vector<int> cross(m + 1, 0);
        for (auto &e : E) { int a = lab[e.first], b = lab[e.second]; if (min(a, b) < p && max(a, b) >= p) cross[abs(a - b)] = 1; }
        int x = lab[U], d = x < p ? p - x : x - p + 1;
        // parity cut
        bool oddall = true; for (int l = 1; l <= m; l += 2) if (!cross[l]) oddall = false;
        if (oddall) { int lo = -1; for (int l = 2; l <= m; l += 2) if (cross[l]) { lo = l; break; }
            bool up = true; if (lo > 0) for (int l = lo; l <= m; l += 2) if (!cross[l]) up = false;
            if (up) { vector<int> es; if (lo > 0) es.push_back(lo); else { es.push_back(m + 1 + ((m + 1) & 1)); }
                for (int e2 : es) if (d == e2 - 1 || d == e2) { anyP = true; if (exP.empty()) { exP.assign(lab, lab + N); exP.push_back(p); } } } }
        // clean cut
        { bool all = true; for (int l = 1; l <= m; l++) if (!cross[l]) all = false;
          if (all && d == 2) { anyA = true; if (exA.empty()) { exA.assign(lab, lab + N); exA.push_back(p); } } }
        int t = 0; while (t < m && !cross[t + 1]) t++;
        bool clean = true; for (int l = t + 1; l <= m; l++) if (!cross[l]) clean = false;
        if (clean && d == t + 1) { anyC = true; if (t < bestT) { bestT = t; exC.assign(lab, lab + N); exC.push_back(p); } }
    }
    if (anyA) nA++; if (anyP) nP++; if (anyC) nC++;
}
void rec(int i, unsigned usedL, unsigned usedD) {
    if (i == N) { test(); return; }
    int v = ord[i];
    for (int l = 0; l <= m; l++) if (!(usedL >> l & 1)) {
        unsigned d = 0; if (i) { int dd = abs(l - lab[par[v]]); if (usedD >> dd & 1) continue; d = 1u << dd; }
        lab[v] = l; rec(i + 1, usedL | 1u << l, usedD | d);
    }
}
int main() {
    string line;
    while (getline(cin, line)) {
        istringstream is(line); is >> U >> N; m = N - 1; E.clear(); for (int i = 0; i < N; i++) adj[i].clear();
        int x, y; while (is >> x >> y) { E.push_back({x, y}); adj[x].push_back(y); adj[y].push_back(x); }
        int c = 0; vector<bool> seen(N); ord[c++] = 0; seen[0] = true; par[0] = -1;
        for (int i = 0; i < c; i++) for (int z : adj[ord[i]]) if (!seen[z]) { seen[z] = true; par[z] = ord[i]; ord[c++] = z; }
        nl = nP = nC = nZ = nA = 0; exA.clear(); bestT = 99; exP.clear(); exC.clear(); rec(0, 0, 0);
        printf("%s | labellings %lld  P %lld  C %lld (least t %d)  Z %lld  A2 %lld\n", line.c_str(), nl, nP, nC, bestT == 99 ? -1 : bestT, nZ, nA);
        if (!exA.empty()) { printf("   A2 example labels:"); for (int i = 0; i < N; i++) printf(" %d", exA[i]); printf("  cut p=%d\n", exA[N]); }
        if (!exP.empty()) { printf("   P example labels:"); for (int i = 0; i < N; i++) printf(" %d", exP[i]); printf("  cut p=%d\n", exP[N]); }
        if (!exC.empty()) { printf("   C example labels:"); for (int i = 0; i < N; i++) printf(" %d", exC[i]); printf("  cut p=%d\n", exC[N]); }
        fflush(stdout);
    }
}
