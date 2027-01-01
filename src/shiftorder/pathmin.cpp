// pathmin.cpp: graceful labellings counted tree by tree (independent of shift.cpp, which lists edge sets).
// Lengths are placed longest first on a given tree; equal sibling branches get increasing numbers at their
// roots and the count is multiplied by the number of symmetries; the numbering and its complement are
// counted once and doubled.
// Input, one tree per line: n  p1 p2 ... p(n-1)   (parent of node i, nodes 0..n-1, parent < child).
// Use:  ./pathmin CAP < trees      prints for each tree "N capped"  (stops once N >= CAP; CAP=0: exact)
// Build: g++ -O2 -std=c++17 -o pathmin pathmin.cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static int n; static vector<int> adj[32]; static int lab[32], at_[32]; static uint64_t committed;
static int lo[32][32], nlo[32], hi[32][32], nhi[32]; // lab[lo[v][i]] < lab[v] < lab[hi[v][i]]
static int eu[32], ev[32]; static ll found, capd;
static inline bool put(int v, int x, int d) { // give node v number x while placing length d
    for (int i = 0; i < nlo[v]; i++) { int y = lab[lo[v][i]]; if (y >= 0 && y > x) return false; }
    for (int i = 0; i < nhi[v]; i++) { int y = lab[hi[v][i]]; if (y >= 0 && y < x) return false; }
    uint64_t m = committed;
    for (int u : adj[v]) if (lab[u] >= 0) { int l = abs(lab[u] - x); if (l > d || (m >> l & 1)) return false; m |= 1ULL << l; }
    committed = m; lab[v] = x; at_[x] = v; return true;
}
static inline void unput(int v) { at_[lab[v]] = -1; lab[v] = -1; }
static bool rec(int d) {
    while (d > 0 && (committed >> d & 1)) d--;
    if (d == 0) { return ++found >= capd; }
    // complement: the length n-2 is taken as (0,n-2) only
    int top = (d == n - 2) ? 0 : n - 1 - d;
    for (int a = 0; a <= top; a++) {
        int b = a + d, u = at_[a], v = at_[b];
        if (u >= 0 && v >= 0) continue; // if adjacent, length d would be committed already
        uint64_t save = committed;
        if (u >= 0 || v >= 0) {
            int w = u >= 0 ? u : v, x = u >= 0 ? b : a;
            for (int z : adj[w]) if (lab[z] < 0) {
                if (put(z, x, d)) { bool s = rec(d - 1); unput(z); committed = save; if (s) return true; }
            }
        } else {
            for (int e = 0; e < n - 1; e++) {
                int p = eu[e], q = ev[e]; if (lab[p] >= 0 || lab[q] >= 0) continue;
                for (int o = 0; o < 2; o++) {
                    int s1 = o ? q : p, s2 = o ? p : q;
                    if (put(s1, a, d)) {
                        if (put(s2, b, d)) { bool s = rec(d - 1); unput(s2); if (s) { unput(s1); committed = save; return true; } }
                        unput(s1); committed = save;
                    }
                }
            }
        }
    }
    return false;
}
static string code(int v, int p) { vector<string> c; for (int u : adj[v]) if (u != p) c.push_back(code(u, v)); sort(c.begin(), c.end()); string s = "("; for (auto& x : c) s += x; return s + ")"; }
static double sym;
static void breaksym(int v, int p) {
    map<string, vector<int>> m; for (int u : adj[v]) if (u != p) m[code(u, v)].push_back(u);
    for (auto& kv : m) { auto& c = kv.second; for (size_t i = 0; i < c.size(); i++) { sym *= i + 1; for (size_t j = i + 1; j < c.size(); j++) { lo[c[j]][nlo[c[j]]++] = c[i]; hi[c[i]][nhi[c[i]]++] = c[j]; } } }
    for (int u : adj[v]) if (u != p) breaksym(u, v);
}
int main(int argc, char** argv) {
    ll cap = argc > 1 ? atoll(argv[1]) : 0;
    while (cin >> n) {
        for (int i = 0; i < n; i++) { adj[i].clear(); nlo[i] = nhi[i] = 0; lab[i] = at_[i] = -1; }
        for (int i = 1; i < n; i++) { int p; cin >> p; adj[i].push_back(p); adj[p].push_back(i); eu[i - 1] = p; ev[i - 1] = i; }
        // centre
        vector<int> deg(n), layer; for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
        int left = n; while (left > 2) { left -= layer.size(); vector<int> nx; for (int v : layer) for (int u : adj[v]) if (--deg[u] == 1) nx.push_back(u); layer = nx; }
        sym = 1;
        if (layer.size() == 1) breaksym(layer[0], -1);
        else { int a = layer[0], b = layer[1]; breaksym(a, b); breaksym(b, a);
            if (code(a, b) == code(b, a)) { sym *= 2; lo[b][nlo[b]++] = a; hi[a][nhi[a]++] = b; } }
        double mult = sym * 2; found = 0; committed = 0;
        capd = cap ? (ll)ceil(cap / mult) : LLONG_MAX;
        bool s = rec(n - 1);
        printf("%.0f %d\n", found * mult, (int)s); fflush(stdout);
    }
}
