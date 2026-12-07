// One-gap move, every graceful labelling. Enumerate ALL graceful labelled trees on m edges
// (one edge {a,a+L} per length L, acyclic). For each labelling g, vertex label x, k = 1..K:
// is there p in [P0, P1] such that k legs u-a-b (u = vertex labelled x) fit in the gap [p, p+2k-1]?
// argv: m K [P0 P1]  (default P0=1, P1=m).  Prints, per k: #labellings, #(g,x) failing, failing by x,
// #labellings for which every x works.  Also: per rooted (tree, vertex) iso class, whether SOME g works.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
int m, K, P0, P1; int ea[40], eb[40];
int gX, gW, gP;  // u's new position, gap width, gap start
set<pair<U,U>> memo;
inline int cellAt(int r) { // gap cell at distance r from u on the gap side, or -1
    int c = gX < gP ? gX + r : gX - r; return (c >= gP && c < gP + gW) ? c : -1; }
bool legsR(U H, U R) {
    if (!H) return true;
    int pairs = __builtin_popcountll(H) / 2, ff = 0, fs = 0;
    for (U t = R; t; t &= t-1) { int r = __builtin_ctzll(t); int c = cellAt(r);
        bool canF = c >= 0 && (H >> c & 1), canS = r < gW;
        if (!canF && !canS) return false; if (!canS) ff++; if (!canF) fs++; }
    if (ff > pairs || fs > pairs) return false;
    // every free cell needs a role: near (its first length in R, and some free partner at an R-distance < w)
    // or far (some free partner c' that can be near, at an R-distance)
    for (U t = H; t; t &= t-1) { int c = __builtin_ctzll(t); bool role = false;
        for (U s2 = H & ~(1ULL << c); s2 && !role; s2 &= s2-1) { int o = __builtin_ctzll(s2); int d = abs(o - c);
            if (!(R >> d & 1)) continue; int dc = abs(c - gX), dn = abs(o - gX);
            if ((R >> dc & 1) && dc != d) role = true; else if ((R >> dn & 1) && dn != d) role = true; }
        if (!role) return false; }
    pair<U,U> key(H, R); if (memo.count(key)) return false;
    int h = __builtin_ctzll(H); U rest = H & (H-1);
    for (U t = rest; t; t &= t-1) {
        int o = __builtin_ctzll(t); int d = o - h;
        if (!(R >> d & 1)) continue;
        int d1 = abs(h - gX);
        if (d1 != d && (R >> d1 & 1) && legsR(rest & ~(1ULL << o), R & ~(1ULL << d) & ~(1ULL << d1))) return true;
        d1 = abs(o - gX);
        if (d1 != d && (R >> d1 & 1) && legsR(rest & ~(1ULL << o), R & ~(1ULL << d) & ~(1ULL << d1))) return true;
    }
    memo.insert(key); return false;
}
bool legs(int x, U H, U R) { gX = x; gP = __builtin_ctzll(H); gW = __builtin_popcountll(H); memo.clear(); return legsR(H, R); }
long long nlab; vector<vector<long long>> failx; vector<long long> allok;
map<string, unsigned> classSolved; // rooted canonical form -> bitmask over k solved
vector<int> adjl[40];
string canon(int v, int par) { vector<string> c; for (int y : adjl[v]) if (y != par) c.push_back(canon(y, v)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
bool doIso; vector<int> XS;
void test() {
    nlab++;
    for (int i = 0; i <= m; i++) adjl[i].clear();
    for (int L = 1; L <= m; L++) { adjl[ea[L]].push_back(eb[L]); adjl[eb[L]].push_back(ea[L]); }
    vector<string> cf(m+1); if (doIso) for (int x = 0; x <= m; x++) cf[x] = canon(x, -1);
    for (int k = 1; k <= K; k++) {
        int w = 2*k, n = m + w; vector<bool> ok(m+1, false);
        for (int p = P0; p <= P1; p++) {
            U D = 0; bool good = true;
            for (int L = 1; L <= m; L++) { int a = ea[L], b = eb[L]; if (a >= p) a += w; if (b >= p) b += w; int d = b - a; if (D >> d & 1) { good = false; break; } D |= 1ULL << d; }
            if (!good) continue;
            U R = ((1ULL << (n+1)) - 2) & ~D; U H = ((1ULL << w) - 1) << p;
            for (int x : XS) if (!ok[x]) { int xx = x >= p ? x + w : x; if (legs(xx, H, R)) ok[x] = true; }
        }
        bool all = true;
        for (int x : XS) { if (!ok[x]) { failx[k][x]++; all = false; } else if (doIso) classSolved[cf[x]] |= 1u << k; }
        if (doIso) for (int x = 0; x <= m; x++) classSolved[cf[x]] |= 0;
        if (all) allok[k]++;
    }
}
int comp[40];
void rec(int L) {
    if (L == 0) { test(); return; }
    for (int a = 0; a + L <= m; a++) {
        int b = a + L; if (comp[a] == comp[b]) continue;
        int save[40]; memcpy(save, comp, sizeof comp); int cb = comp[b], ca = comp[a];
        for (int i = 0; i <= m; i++) if (comp[i] == cb) comp[i] = ca;
        ea[L] = a; eb[L] = b; rec(L-1); memcpy(comp, save, sizeof comp);
    }
}
int main(int argc, char **argv) {
    m = atoi(argv[1]); K = atoi(argv[2]); P0 = argc > 3 ? atoi(argv[3]) : 1; P1 = argc > 4 ? atoi(argv[4]) : m;
    doIso = getenv("ISO") != nullptr;
    if (getenv("XS")) { istringstream is(getenv("XS")); int v; while (is >> v) if (v >= 0 && v <= m) XS.push_back(v); } else for (int x = 0; x <= m; x++) XS.push_back(x);
    failx.assign(K+1, vector<long long>(m+1, 0)); allok.assign(K+1, 0);
    for (int i = 0; i <= m; i++) comp[i] = i;
    rec(m);
    printf("m=%d (n=%d vertices) p in [%d,%d]: graceful labellings %lld\n", m, m+1, P0, P1, nlab);
    for (int k = 1; k <= K; k++) {
        long long f = 0; for (int x = 0; x <= m; x++) f += failx[k][x];
        printf("  k=%2d: (g,x) failing %lld of %lld; labellings with every x ok %lld; failing by label x:", k, f, nlab*(m+1), allok[k]);
        for (int x = 0; x <= m; x++) printf(" %lld", failx[k][x]); printf("\n");
    }
    if (doIso) {
        vector<long long> uns(K+1, 0);
        for (auto &e : classSolved) for (int k = 1; k <= K; k++) if (!(e.second >> k & 1)) uns[k]++;
        printf("  rooted (tree,vertex) classes %zu; unsolved by every g:", classSolved.size());
        for (int k = 1; k <= K; k++) printf(" k=%d:%lld", k, uns[k]); printf("\n");
    }
}
