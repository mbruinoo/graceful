// C++ version of check.py (same lemmas IC, END, CH, AL, ST, GP, RC) for every tree placement on n vertices.
#include <bits/stdc++.h>
using namespace std;
int n, m; int A[20];   // A[d] = lower end of bracket d
long cnt = 0, chains = 0, nST = 0, nGP = 0; map<string, long> bad;
struct Ins { int g, t, r; };
vector<Ins> catalogue(const int *a, int mm) {
    vector<Ins> out;
    for (int g = 0; g <= mm + 1; g++) {
        int k = 0, mn = 99; for (int d = 1; d <= mm; d++) if (a[d] <= g - 1 && g <= a[d] + d) { k++; mn = min(mn, d); }
        int r = mm + 1 - k; if (k && mn != r) continue;
        if (g - r >= 0) out.push_back({g, g - r, r});
        if (g + r - 1 <= mm) out.push_back({g, g + r - 1, r});
    }
    return out;
}
// insert new point at gap g joined to old label t; returns false if lengths not 1..mm+1; fills b
bool insert(const int *a, int mm, int g, int t, int *b) {
    bool seen[40] = {0}; auto sh = [&](int x) { return x >= g ? x + 1 : x; };
    for (int d = 1; d <= mm; d++) { int lo = sh(a[d]), hi = sh(a[d] + d), L = hi - lo; if (seen[L]) return false; seen[L] = 1; b[L] = lo; }
    int x = sh(t), lo = min(x, g), hi = max(x, g), L = hi - lo; if (L < 1 || L > mm + 1 || seen[L]) return false; b[L] = lo; return true;
}
map<int, pair<int, int>> removable(const int *a, int mm) {   // leaf -> (parent, length)
    int deg[40] = {0}; for (int d = 1; d <= mm; d++) { deg[a[d]]++; deg[a[d] + d]++; }
    map<int, pair<int, int>> R;
    for (int d = 1; d <= mm; d++) for (int e = 0; e < 2; e++) {
        int v = a[d] + e * d; if (deg[v] != 1) continue; bool ok = true;
        for (int f = 1; f <= mm && ok; f++) if (f != d) ok = ((a[f] < v && v < a[f] + f) == (f > d));
        if (ok) R[v] = {a[d] + (1 - e) * d, d};
    }
    return R;
}
bool isCat(const int *a, int mm) {
    int nn = mm + 1; vector<int> adj[40]; for (int d = 1; d <= mm; d++) { adj[a[d]].push_back(a[d] + d); adj[a[d] + d].push_back(a[d]); }
    for (int v = 0; v < nn; v++) if (adj[v].size() > 1) { int c = 0; for (int w : adj[v]) c += adj[w].size() > 1; if (c > 2) return false; }
    // also no cycle-free violation: internal subgraph is a forest of max degree 2 and connected in a tree => path
    return true;
}
void test() {
    cnt++; auto cat = catalogue(A, m); set<pair<int, int>> cs; for (auto &c : cat) cs.insert({c.g, c.t});
    int b[40];
    for (int g = 0; g <= m + 1; g++) for (int t = 0; t <= m; t++) { bool ok = insert(A, m, g, t, b); if (ok != (bool)cs.count({g, t})) bad["IC"]++; }
    if (!cs.count({0, m}) || !cs.count({m + 1, 0})) bad["END"]++;
    set<int> gaps; for (auto &c : cat) gaps.insert(c.g);
    bool allg = (int)gaps.size() == m + 2, nested = true;
    for (int d = 1; d < m; d++) if (!(A[d + 1] <= A[d] && A[d + 1] + d + 1 >= A[d] + d)) nested = false;
    if (allg != nested) bad["CH"]++;
    if (nested) { chains++; if (!isCat(A, m)) bad["CH"]++; }
    bool r1 = false; for (auto &c : cat) if (c.r == 1) r1 = true;
    bool alpha = false; for (int k = 0; k < m && !alpha; k++) { bool ok = true; for (int d = 1; d <= m; d++) if (!(A[d] <= k && k < A[d] + d)) ok = false; alpha = ok; }
    if (r1 != alpha) bad["AL"]++;
    auto R = removable(A, m);
    set<int> recv; for (auto &c : cat) recv.insert(c.t);
    if (!recv.count(0) || !recv.count(m)) bad["RC"]++;
    for (auto &kv : R) if (!recv.count(kv.second.first)) bad["RC"]++;
    map<int, int> usable; for (auto &c : cat) usable[c.g] = c.r;
    for (auto &c : cat) {
        insert(A, m, c.g, c.t, b); auto R2 = removable(b, m + 1); int s = c.r;
        auto sh = [&](int x) { return x >= c.g ? x + 1 : x; }; int x = sh(c.t), lo = min(x, c.g), hi = max(x, c.g);
        for (auto &kv : R) { int v = kv.first; if (v == c.t) continue; nST++; int r = kv.second.second;
            bool pred = ((lo < sh(v) && sh(v) < hi) == (r < s)); if (pred != (bool)R2.count(sh(v))) bad["ST"]++; }
        auto cat2 = catalogue(b, m + 1); set<int> U2; for (auto &cc : cat2) U2.insert(cc.g);
        for (auto &u : usable) { int h = u.first, r = u.second; if (h == c.g) continue; int h2 = h > c.g ? h + 1 : h; nGP++;
            bool cr = lo <= h2 - 1 && h2 <= hi; bool pred = !((s < r && cr) || (s > r && !cr)); if (pred != (bool)U2.count(h2)) bad["GP"]++; }
    }
}
int uf[40]; int fnd(int x) { while (uf[x] != x) x = uf[x]; return x; }
void rec(int d) {
    if (d == 0) { test(); return; }
    for (int lo = 0; lo + d <= m; lo++) { int x = fnd(lo), y = fnd(lo + d); if (x == y) continue; uf[x] = y; A[d] = lo; rec(d - 1); uf[x] = x; }
}
int main(int argc, char **argv) {
    for (n = atoi(argv[1]); n <= atoi(argv[2]); n++) {
        m = n - 1; cnt = chains = nST = nGP = 0; bad.clear(); bad["IC"] = bad["END"] = bad["CH"] = bad["AL"] = bad["ST"] = bad["GP"] = bad["RC"] = 0;
        for (int i = 0; i < n; i++) uf[i] = i; rec(m);
        printf("n=%d placements %ld nested chains %ld (2^(m-1)=%ld) ST cases %ld GP cases %ld failures:", n, cnt, chains, 1L << (m - 1), nST, nGP);
        for (auto &kv : bad) printf(" %s=%ld", kv.first.c_str(), kv.second); printf("\n"); fflush(stdout);
    }
}
