// Reader B, eleven letters: written from notes/proofs/cubic_three_steps_eleven_B.md.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <queue>
#include <random>
#include <set>
#include <string>
#include <vector>
#include <unordered_map>
using namespace std;
static const char *LET = "eabcdfghijk";
// children of v, each given by its number of leaves; "-" = there is no v
static const char *KIDS[11] = {"-", "", "0", "00", "1", "2", "01", "02", "11", "12", "22"};
static int lid(char c) { const char *p = strchr(LET, c); if (!c || !p) { fprintf(stderr, "bad letter\n"); exit(2); } return p - LET; }
static int lsize(int l) { if (l == 0) return 1; int n = 2; for (const char *k = KIDS[l]; *k; k++) n += 1 + (*k - '0'); return n; }

// tree of a stretch: nodes in the order cap, then per letter: spine, v, each child and its leaves.
// parent[i] < i, parent[0] = -1.
struct Tree { vector<int> par, spine; };
static Tree build(const string &w, bool cap) {
    Tree t; int last = -1;
    auto add = [&](int p) { t.par.push_back(p); return (int)t.par.size() - 1; };
    if (cap) last = add(-1);
    for (char c : w) {
        int l = lid(c), u = add(last); last = u; t.spine.push_back(u);
        if (l == 0) continue;
        int v = add(u);
        for (const char *k = KIDS[l]; *k; k++) { int x = add(v); for (int j = 0; j < *k - '0'; j++) add(x); }
    }
    return t;
}
static vector<int> colours(const Tree &t) {
    vector<int> c(t.par.size(), 0);
    for (size_t i = 1; i < c.size(); i++) c[i] = 1 - c[t.par[i]];
    return c;
}
// sum labelling: each colour numbered 0..size-1, edge sums 0..nodes-2, each once
static bool is_sum(const Tree &t, const vector<int> &own) {
    size_t n = t.par.size(); if (own.size() != n) return false;
    vector<int> c = colours(t); int size[2] = {0, 0};
    for (size_t i = 0; i < n; i++) size[c[i]]++;
    vector<char> used[2], sum(n, 0); used[0].assign(n, 0); used[1].assign(n, 0);
    for (size_t i = 0; i < n; i++) {
        if (own[i] < 0 || own[i] >= size[c[i]] || used[c[i]][own[i]]) return false;
        used[c[i]][own[i]] = 1;
    }
    for (size_t i = 1; i < n; i++) {
        int s = own[i] + own[t.par[i]];
        if (s < 0 || s > (int)n - 2 || sum[s]) return false;
        sum[s] = 1;
    }
    return true;
}
