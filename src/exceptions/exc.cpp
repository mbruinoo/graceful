// exc.cpp: requests (T, v, p) of rule R and the small steps that reach them.
//
// A drawing is a graceful labelling of a tree: nodes are the numbers 0..n-1, one edge of each length 1..n-1.
// v is the node on 0. A drawing is ready at p if a new leaf on p fits (numbers at or above its place move up one).
//
//   ./exc steps n part parts    for every request on n nodes: which removals S leave a ready drawing of T - S
//                               writes lines "key mask structural name" for merging
//   ./exc share n               single-leaf step only: share of ready drawings of T - z into which z goes back
//
// Build: g++ -O2 -std=c++17 -o exc exc.cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
const int MX = 20;

static inline u64 mix(u64 x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }

// positions s in which a new leaf fits: returns the mask of nodes p that can carry it
static unsigned ready(int m, const int (*E)[2], int ne) {
    int mn[MX + 2], cnt[MX + 2];
    for (int s = 0; s <= m; s++) { mn[s] = 1000; cnt[s] = 0; }
    for (int e = 0; e < ne; e++) {
        int a = E[e][0], b = E[e][1]; if (a > b) swap(a, b);
        for (int s = a + 1; s <= b; s++) { cnt[s]++; if (b - a < mn[s]) mn[s] = b - a; }
    }
    unsigned out = 0;
    for (int s = 1; s <= m; s++) {
        int l = m - cnt[s];
        if (cnt[s] && mn[s] != l) continue;
        if (s - l >= 0) out |= 1u << (s - l);
        if (s + l - 1 <= m - 1) out |= 1u << (s + l - 1);
    }
    return out;
}

// a tree rooted at node 0
struct Tree {
    int n, deg[MX], nb[MX][MX], par[MX], ord[MX]; u64 sub[MX], key[MX];
    void build(int n_, const int (*E)[2]) {
        n = n_;
        for (int i = 0; i < n; i++) deg[i] = 0;
        for (int e = 0; e < n - 1; e++) { int a = E[e][0], b = E[e][1]; nb[a][deg[a]++] = b; nb[b][deg[b]++] = a; }
        ord[0] = 0; par[0] = -1;
        for (int h = 0, t = 1; h < t; h++) { int u = ord[h]; for (int i = 0; i < deg[u]; i++) { int w = nb[u][i]; if (w != par[u]) { par[w] = u; ord[t++] = w; } } }
    }
    // hash of the tree with two marked nodes (-1 for none)
    u64 hash(int q, int w) {
        u64 acc[MX];
        for (int i = 0; i < n; i++) acc[i] = 1;
        for (int h = n - 1; h >= 0; h--) {
            int u = ord[h];
            sub[u] = mix(acc[u] + (u == q ? 0x1234567ULL * 977 : 0) + (u == w ? 0x7654321ULL * 131 : 0));
            if (par[u] >= 0) acc[par[u]] += mix(sub[u]);
        }
        return sub[0];
    }
    // key[p] = the tree with p marked, equal for nodes that a symmetry swaps
    void keys() {
        hash(-1, -1); key[0] = sub[0];
        for (int h = 1; h < n; h++) { int u = ord[h]; key[u] = mix(key[par[u]] * 31 + sub[u]); }
    }
    string name(int v, int from, int p) {
        vector<string> c; for (int i = 0; i < deg[v]; i++) if (nb[v][i] != from) c.push_back(name(nb[v][i], v, p));
        sort(c.begin(), c.end()); string s = v == p ? "[" : "(";
        for (auto& x : c) s += x;
        return s + (v == p ? "]" : ")");
    }
};

// ---------------------------------------------------------------- enumeration of drawings
static int N, E[MX][2], par_[MX], sz_[MX], PART = 0, PARTS = 1;
static long leafno;
static int findr(int x) { while (par_[x] != x) x = par_[x]; return x; }
template <class F> static void rec(int d, F&& f) {
    if (d == 0) { f(); return; }
    for (int a = 0; a + d < N; a++) {
        if (d == N - 5 && (a + 5 * E[3][0] + 17 * E[2][0] + 41 * E[1][0]) % PARTS != PART) continue;   // split by the longest edges
        int x = findr(a), y = findr(a + d);
        if (x == y) continue;
        if (sz_[x] < sz_[y]) swap(x, y);
        par_[y] = x; sz_[x] += sz_[y];
        E[N - 1 - d][0] = a; E[N - 1 - d][1] = a + d;
        rec(d - 1, f);
        sz_[x] -= sz_[y]; par_[y] = y;
    }
}
template <class F> static void drawings(int n, F&& f) {
    N = n; for (int i = 0; i < n; i++) { par_[i] = i; sz_[i] = 1; }
    rec(n - 1, f);
}

// ---------------------------------------------------------------- steps
// bits: 0 one leaf, 1 two leaves, 2 a pendant path of 2 nodes, 3 three nodes   (smaller request still in scope)
//       4 one leaf, v left with 2 neighbours    5 one leaf, p left a leaf
//       (two leaves are recorded as 6, on the same node, or 7, on different nodes)
struct Req { unsigned mask = 0; bool structural = false; bool hasready = false; string name; };
static unordered_map<u64, Req> reqs;

static void steps() {
    static Tree T;
    T.build(N, E);
    if (T.deg[0] < 3) return;
    bool any = false; for (int p = 1; p < N; p++) if (T.deg[p] >= 2) any = true;
    if (!any) return;
    T.keys();
    unsigned R = ready(N, E, N - 1);
    // sets closed under descendants, not containing the root, at most 3 nodes
    unsigned kids[MX] = {0}, desc[MX];
    for (int h = N - 1; h >= 0; h--) { int u = T.ord[h]; desc[u] = 1u << u; for (int i = 0; i < T.deg[u]; i++) { int w = T.nb[u][i]; if (w != T.par[u]) { desc[u] |= desc[w]; kids[u] |= 1u << w; } } }
    unsigned small[1400]; int ns = 0;
    {
        int c[MX], nc = 0; for (int u = 1; u < N; u++) if (__builtin_popcount(desc[u]) <= 3) c[nc++] = u;
        auto add = [&](unsigned S) { if (__builtin_popcount(S) > 3) return; for (int i = 0; i < ns; i++) if (small[i] == S) return; small[ns++] = S; };
        for (int i = 0; i < nc; i++) { add(desc[c[i]]); for (int j = i + 1; j < nc; j++) { unsigned a = desc[c[i]] | desc[c[j]]; add(a); for (int k = j + 1; k < nc; k++) add(a | desc[c[k]]); } }
    }
    Req* rq[MX];
    for (int p = 1; p < N; p++) if (T.deg[p] >= 2) {
        Req& r = reqs[T.key[p]]; rq[p] = &r;
        if (r.name.empty()) r.name = T.name(0, -1, p);
        if (R >> p & 1) r.hasready = true;
    }
    for (int i = 0; i < ns; i++) {
        unsigned S = small[i]; int k = __builtin_popcount(S), m = N - k;
        int dv = __builtin_popcount(kids[0] & ~S);
        int pos[MX]; for (int u = 0; u < N; u++) pos[u] = u - __builtin_popcount(S & ((1u << u) - 1));
        int ty = -1;
        if (k == 1) ty = 0;
        else if (k == 2) { bool leaves = true; for (int u = 1; u < N; u++) if ((S >> u & 1) && kids[u]) leaves = false; ty = leaves ? 1 : 2;
            if (leaves) { int a = __builtin_ctz(S), b = 31 - __builtin_clz(S); ty = T.par[a] == T.par[b] ? 6 : 7; } }
        else ty = 3;
        int state = 0; unsigned RM = 0;   // 0 not computed, 1 not graceful, 2 computed
        for (int p = 1; p < N; p++) {
            if (T.deg[p] < 2 || (S >> p & 1)) continue;
            bool pin = (kids[p] & ~S) != 0;
            int bit;
            if (dv >= 3 && pin) bit = ty;
            else if (k == 1 && dv == 2 && pin) bit = 4;
            else if (k == 1 && dv >= 3) bit = 5;
            else continue;
            if (k == 1 && bit == 0) rq[p]->structural = true;
            if ((rq[p]->mask >> bit & 1) || !(R >> p & 1)) continue;
            if (state == 0) {
                int F[MX][2], nf = 0; unsigned used = 0; state = 2;
                for (int e = 0; e < N - 1; e++) {
                    int a = E[e][0], b = E[e][1]; if ((S >> a & 1) || (S >> b & 1)) continue;
                    F[nf][0] = pos[a]; F[nf][1] = pos[b]; int d = pos[b] - pos[a];
                    if (used >> d & 1) { state = 1; break; }
                    used |= 1u << d; nf++;
                }
                if (state == 2) RM = ready(m, F, nf);
            }
            if (state == 2 && (RM >> pos[p] & 1)) rq[p]->mask |= 1u << bit;
        }
    }
}

// ---------------------------------------------------------------- share of the choice, single leaf
struct Sh { u64 den = 0, num = 0, den2 = 0, num2 = 0; u64 req = 0; bool lemma = false; };
static unordered_map<u64, Sh> shares;
static unordered_map<u64, string> rname;

static void share() {
    static Tree T, U;
    int m = N;
    T.build(m, E);
    if (T.deg[0] < 3) return;
    unsigned R = ready(m, E, m - 1);
    unsigned Q = 0; for (int q = 1; q < m; q++) if ((R >> q & 1) && T.deg[q] >= 2) Q |= 1u << q;
    if (!Q) return;
    unsigned ok[MX] = {0};   // ok[w] = nodes q that stay ready after some leaf on w
    for (int s = 1; s <= m; s++) {
        int k = 0, mn = 1000;
        for (int e = 0; e < m - 1; e++) if (E[e][0] < s && E[e][1] >= s) { k++; mn = min(mn, E[e][1] - E[e][0]); }
        int l = m - k;
        if (k && mn != l) continue;
        for (int side = 0; side < 2; side++) {
            int w = side ? s + l - 1 : s - l;
            if (w < 0 || w > m - 1 || (side ? w < s : w >= s)) continue;
            int F[MX][2];
            for (int e = 0; e < m - 1; e++) for (int j = 0; j < 2; j++) F[e][j] = E[e][j] + (E[e][j] >= s);
            F[m - 1][0] = w + (w >= s); F[m - 1][1] = s;
            unsigned RL = ready(m + 1, F, m);
            for (int q = 1; q < m; q++) if ((Q >> q & 1) && (RL >> (q + (q >= s)) & 1)) ok[w] |= 1u << q;
        }
    }
    for (int w = 0; w < m; w++) for (int q = 1; q < m; q++) if (Q >> q & 1) {
        u64 h = T.hash(q, w);
        Sh& x = shares[h];
        if (!x.req) {
            int F[MX][2]; memcpy(F, E, sizeof F); F[m - 1][0] = w; F[m - 1][1] = m;
            U.build(m + 1, F); U.keys(); x.req = U.key[q];
            if (!rname.count(x.req)) rname[x.req] = U.name(0, -1, q);
        }
        x.den++; x.num += ok[w] >> q & 1;
        if (R >> w & 1) { x.den2++; x.num2 += ok[w] >> q & 1; }     // also ready at w
        x.lemma = w == 0 || w == q;                                 // the leaf goes on v or on p
    }
}

int main(int argc, char** argv) {
    string mode = argv[1]; int n = atoi(argv[2]);
    if (mode == "steps") {
        PART = atoi(argv[3]); PARTS = atoi(argv[4]);
        drawings(n, steps);
        for (auto& kv : reqs) printf("%llu %u %d %d %s\n", kv.first, kv.second.mask, (int)kv.second.structural, (int)kv.second.hasready, kv.second.name.c_str());
    } else {
        drawings(n - 1, share);   // requests on n nodes, from drawings on n - 1
        struct B { double best = -1, other = -1, two = -1; bool lemma = false; };
        unordered_map<u64, B> by;
        for (auto& kv : shares) { const Sh& x = kv.second; B& b = by[x.req]; double f = (double)x.num / x.den;
            b.best = max(b.best, f); b.lemma |= x.lemma;
            if (x.den2) b.two = max(b.two, (double)x.num2 / x.den2); }
        for (auto& kv : by) printf("%.9f %.9f %d %s\n", kv.second.best, kv.second.two, (int)kv.second.lemma, rname[kv.first].c_str());
    }
}
