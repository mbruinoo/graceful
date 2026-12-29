// Reader B (letters 0123abcde). Written from the text of the proof file; no program of the authors or of referee A was used.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using std::string; using std::vector;
const int NL = 9;
const char LET[] = "edabc0123";
const vector<int> BR[NL] = {{}, {0}, {1}, {2}, {3}, {0,0}, {0,1}, {0,2}, {0,3}};   // branches, by number of leaves
inline int lid(char c) { for (int i = 0; i < NL; i++) if (LET[i] == c) return i; fprintf(stderr, "letter %c\n", c); exit(1); }
inline int nodes(int l) { int s = 1; for (int x : BR[l]) s += 1 + x; return s; }
inline int addl(int a, int b) {                       // the letter whose branch list is the union, or -1
    vector<int> u = BR[a]; u.insert(u.end(), BR[b].begin(), BR[b].end()); std::sort(u.begin(), u.end());
    for (int i = 0; i < NL; i++) if (BR[i] == u) return i;
    return -1;
}
struct Tree { vector<int> par, col; vector<int> spine; };          // node i>0 has the edge to par[i]; colour = depth mod 2
inline Tree treeOf(const string &w, bool cap) {                    // sites: (cap,) then spine node, each branch node and its leaves
    Tree t;
    auto add = [&](int p) { t.par.push_back(p); t.col.push_back(p < 0 ? 0 : 1 - t.col[p]); return (int)t.par.size() - 1; };
    int last = -1;
    if (cap) { last = add(-1); t.spine.push_back(last); }
    for (char c : w) {
        last = add(last); t.spine.push_back(last);
        for (int k : BR[lid(c)]) { int b = add(last); for (int j = 0; j < k; j++) add(b); }
    }
    return t;
}
// from the definition: each colour numbered 0..size-1, edge sums 0..m-1 once each
inline bool isSum(const Tree &t, const vector<int> &own) {
    int n = t.par.size(); if ((int)own.size() != n) return false;
    int sz[2] = {0, 0}; for (int c : t.col) sz[c]++;
    vector<char> seen[2] = {vector<char>(sz[0], 0), vector<char>(sz[1], 0)}, s(n, 0);
    for (int i = 0; i < n; i++) { int c = t.col[i]; if (own[i] < 0 || own[i] >= sz[c] || seen[c][own[i]]) return false; seen[c][own[i]] = 1; }
    for (int i = 0; i < n; i++) if (t.par[i] >= 0) { int v = own[i] + own[t.par[i]]; if (v < 0 || v >= n - 1 || s[v]) return false; s[v] = 1; }
    return true;
}
// the alpha-labelling obtained from it, tested from its own definition
inline bool isAlpha(const Tree &t, const vector<int> &own) {
    int n = t.par.size(), m = n - 1, k = -1; for (int c : t.col) if (c == 0) k++;
    vector<int> f(n); vector<char> used(n, 0), d(n, 0);
    for (int i = 0; i < n; i++) { f[i] = t.col[i] == 0 ? k - own[i] : k + 1 + own[i]; if (f[i] < 0 || f[i] > m || used[f[i]]) return false; used[f[i]] = 1; }
    for (int i = 0; i < n; i++) if (t.par[i] >= 0) {
        int a = f[i], b = f[t.par[i]], x = abs(a - b); if (x < 1 || x > m || d[x]) return false; d[x] = 1;
        if (!(std::min(a, b) <= k && std::max(a, b) > k)) return false;
    }
    return true;
}
struct Row { bool T; int p, q; string w; vector<int> num; };       // p: entry of a B row
inline vector<Row> readRows(const char *f) {
    std::ifstream in(f); if (!in) { perror(f); exit(1); }
    vector<Row> R; string line;
    while (std::getline(in, line)) {
        std::istringstream s(line); string k, a; Row r; int one, x;
        s >> k >> a >> r.w >> r.q >> one; while (s >> x) r.num.push_back(x);
        if (k == "B") { r.T = false; r.p = std::stoi(a); } else if (k == "T" && a == "S") { r.T = true; r.p = -1; } else { fprintf(stderr, "bad row: %s\n", line.c_str()); exit(1); }
        if (one != 1 || r.w.empty()) { fprintf(stderr, "bad row: %s\n", line.c_str()); exit(1); }
        R.push_back(r);
    }
    return R;
}
// definition of a row: a sum labelling of its tree; B: first spine number p, last spine node q from the top; T: q likewise
inline bool rowOk(const Row &r) {
    Tree t = treeOf(r.w, r.T);
    if (!isSum(t, r.num)) return false;
    int last = t.spine.back(), sz = 0; for (int c : t.col) if (c == t.col[last]) sz++;
    if (sz - 1 - r.num[last] != r.q) return false;
    return r.T || r.num[t.spine[0]] == r.p;
}
