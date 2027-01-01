// common.h: drawings, the ready test and rooted trees, shared by exc.cpp and pairs.cpp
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
    // hash of the tree with up to three marked nodes (-1 for none)
    u64 hash(int q, int w, int w2 = -1) {
        u64 acc[MX];
        for (int i = 0; i < n; i++) acc[i] = 1;
        for (int h = n - 1; h >= 0; h--) {
            int u = ord[h];
            sub[u] = mix(acc[u] + (u == q ? 0x1234567ULL * 977 : 0) + (u == w ? 0x7654321ULL * 131 : 0) + (u == w2 ? 0x7654321ULL * 131 : 0));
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

