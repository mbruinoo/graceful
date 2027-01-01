// count.cpp: for every tree shape on n nodes, the number of graceful drawings D and of growth drawings G.
// A drawing is an edge set on 0..n-1 with one edge of each length 1..n-1 forming a tree.
// Then, for every tree T with n nodes and every leaf y, compare with T - y (counts for n-1).
//   LAB=1 ./count N      the same with labellings (drawings times the number of symmetries)
//   ./count N            tables for n = 3..N, failures of "every leaf" and "some leaf"
// Build: g++ -O2 -std=c++17 -o count count.cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef vector<vector<int>> Adj;

static string rooted(const Adj& g, int v, int p) {
    vector<string> c;
    for (int u : g[v]) if (u != p) c.push_back(rooted(g, u, v));
    sort(c.begin(), c.end());
    string s = "(";
    for (auto& x : c) s += x;
    return s + ")";
}
static string canon(const Adj& g) {
    int n = g.size();
    vector<int> deg(n), layer;
    for (int i = 0; i < n; i++) { deg[i] = g[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    int left = n;
    while (left > 2) {
        left -= layer.size();
        vector<int> nx;
        for (int v : layer) for (int u : g[v]) if (--deg[u] == 1) nx.push_back(u);
        layer = nx;
    }
    string best;
    for (int c : layer) { string s = rooted(g, c, -1); if (best.empty() || s < best) best = s; }
    return best;
}
// fast 64-bit tree hash (rooted at the centre) on fixed arrays, used inside the enumeration
static inline u64 mix(u64 x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }
struct Graph { int n; int deg[24]; int nb[24][24]; };
static u64 hroot(const Graph& g, int v, int p) {
    u64 s = 1;
    for (int i = 0; i < g.deg[v]; i++) { int u = g.nb[v][i]; if (u != p) s += mix(hroot(g, u, v)); }
    return mix(s);
}
static u64 thash(const Graph& g) {
    int deg[24], q[24], h = 0, t = 0, left = g.n;
    for (int i = 0; i < g.n; i++) { deg[i] = g.deg[i]; if (deg[i] <= 1) q[t++] = i; }
    while (left > 2) {
        int e = t; left -= e - h;
        for (; h < e; h++) { int v = q[h]; for (int i = 0; i < g.deg[v]; i++) { int u = g.nb[v][i]; if (--deg[u] == 1) q[t++] = u; } }
    }
    if (t - h == 2) { u64 a = hroot(g, q[h], q[h+1]), b = hroot(g, q[h+1], q[h]); return mix(min(a,b)) + mix(max(a,b)) * 3; }
    return hroot(g, q[h], -1);
}
static u64 hashAdj(const Adj& a) { Graph g; g.n = a.size(); for (int i = 0; i < g.n; i++) { g.deg[i] = a[i].size(); for (int j = 0; j < g.deg[i]; j++) g.nb[i][j] = a[i][j]; } return thash(g); }

typedef unordered_map<u64, pair<u64,u64>> Tab;  // hash -> (D, G)
static int N; static Graph G; static int par[24], sz[24]; static char touched[24];
static Tab tab;
static int findr(int x) { while (par[x] != x) x = par[x]; return x; }

static void rec_all(int d) {
    if (d == 0) { tab[thash(G)].first++; return; }
    for (int a = 0; a + d < N; a++) {
        int b = a + d, x = findr(a), y = findr(b);
        if (x == y) continue;
        if (sz[x] < sz[y]) swap(x, y);
        par[y] = x; sz[x] += sz[y];
        G.nb[a][G.deg[a]++] = b; G.nb[b][G.deg[b]++] = a;
        rec_all(d - 1);
        G.deg[a]--; G.deg[b]--; sz[x] -= sz[y]; par[y] = y;
    }
}
static void rec_grow(int d) {
    if (d == 0) { tab[thash(G)].second++; return; }
    for (int a = 0; a + d < N; a++) {
        int b = a + d;
        if (touched[a] == touched[b]) continue;
        int nw = touched[a] ? b : a;
        touched[nw] = 1; G.nb[a][G.deg[a]++] = b; G.nb[b][G.deg[b]++] = a;
        rec_grow(d - 1);
        G.deg[a]--; G.deg[b]--; touched[nw] = 0;
    }
}
static void enumerate(int n) {
    N = n; tab.clear(); G.n = n;
    memset(G.deg, 0, sizeof G.deg); memset(touched, 0, sizeof touched);
    for (int i = 0; i < n; i++) { par[i] = i; sz[i] = 1; }
    rec_all(n - 1);
    G.nb[0][G.deg[0]++] = n - 1; G.nb[n-1][G.deg[n-1]++] = 0; touched[0] = touched[n-1] = 1;
    rec_grow(n - 2);
}
static double autRooted(const Adj& g,int v,int p){ map<string,int> m; double r=1; for(int u:g[v]) if(u!=p){ r*=autRooted(g,u,v); r*=++m[rooted(g,u,v)]; } return r; }
static double autSize(const Adj& g){ // |Aut| via centre
    int n=g.size(); vector<int> deg(n),layer; for(int i=0;i<n;i++){deg[i]=g[i].size(); if(deg[i]<=1) layer.push_back(i);} int left=n;
    while(left>2){left-=layer.size(); vector<int> nx; for(int v:layer) for(int u:g[v]) if(--deg[u]==1) nx.push_back(u); layer=nx;}
    if(layer.size()==1) return autRooted(g,layer[0],-1);
    int a=layer[0],b=layer[1]; double r=autRooted(g,a,b)*autRooted(g,b,a); return rooted(g,a,b)==rooted(g,b,a)?2*r:r; }
static Adj removeLeaf(const Adj& g, int y) {
    Adj h;
    auto id = [&](int v) { return v > y ? v - 1 : v; };
    for (int v = 0; v < (int)g.size(); v++) if (v != y) { h.push_back({}); for (int u : g[v]) if (u != y) h.back().push_back(id(u)); }
    return h;
}
static bool LAB;
int main(int argc, char** argv) {
    LAB = getenv("LAB") != nullptr;
    int top = argc > 1 ? atoi(argv[1]) : 11;
    // all tree shapes by adding leaves
    map<string, Adj> shapes; Adj e = {{1},{0}}; shapes[canon(e)] = e;
    enumerate(2); Tab prev = tab;
    printf("n trees | min D | min G | every-leaf fails D,G (trees) | some-leaf fails D,G | least best ratio D,G\n");
    for (int n = 3; n <= top; n++) {
        map<string, Adj> nxt;
        for (auto& kv : shapes) for (int w = 0; w < n - 1; w++) {
            Adj g = kv.second; g[w].push_back(n - 1); g.push_back({w});
            nxt.emplace(canon(g), g);
        }
        shapes = nxt;
        enumerate(n);
        u64 minD = ~0ULL, minG = ~0ULL; int ev[2] = {0,0}, so[2] = {0,0}; double least[2] = {1e18,1e18};
        string evx[2], sox[2], lx[2];
        set<u64> seen;
        for (auto& kv : shapes) {
            const Adj& g = kv.second; u64 h = hashAdj(g);
            if (!seen.insert(h).second) { fprintf(stderr, "hash clash\n"); return 1; }
            u64 A = llround(autSize(g)); u64 c[2] = { tab[h].first*(LAB?A:1), tab[h].second*(LAB?A:1) };
            minD = min(minD, c[0]); minG = min(minG, c[1]);
            for (int k = 0; k < 2; k++) {
                bool every = true, some = false; double best = 0;
                for (int y = 0; y < n; y++) if (g[y].size() == 1) {
                    u64 hh = hashAdj(removeLeaf(g, y));
                    u64 p = k ? prev[hh].second : prev[hh].first; if (LAB) p *= llround(autSize(removeLeaf(g, y)));
                    if (c[k] >= p) some = true; else every = false;
                    best = max(best, p ? (double)c[k] / p : 1e9);
                }
                if (!every) { ev[k]++; if (evx[k].empty()) evx[k] = kv.first; }
                if (!some) { so[k]++; if (sox[k].empty()) sox[k] = kv.first; }
                if (best < least[k]) { least[k] = best; lx[k] = kv.first; }
            }
        }
        if ((size_t)tab.size() > shapes.size()) { fprintf(stderr, "unknown shapes\n"); return 1; }
        printf("%d %zu | %llu | %llu | %d %d | %d %d | %.3f %.3f\n", n, shapes.size(), minD, minG, ev[0], ev[1], so[0], so[1], least[0], least[1]);
        for (int k = 0; k < 2; k++) {
            const char* nm = k ? "G" : "D";
            if (!evx[k].empty()) printf("   %s every-leaf e.g. %s\n", nm, evx[k].c_str());
            if (!sox[k].empty()) printf("   %s some-leaf e.g. %s\n", nm, sox[k].c_str());
            printf("   %s least ratio at %s\n", nm, lx[k].c_str());
        }
        fflush(stdout);
        prev = tab;
    }
}
