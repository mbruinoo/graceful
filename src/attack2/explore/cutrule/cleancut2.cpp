// Clean-cut one-gap move.  A gap position p (1..m) of a graceful labelling is a CLEAN CUT with threshold t if the
// old edges crossing p are exactly those of length > t.  Then R = {t+1..t+2k} and u at distance d from the gap
// (d = p - x if x < p, x - p + 1 if x >= p) takes k legs iff Q(d,t,k).  Q(t+1,t,k) holds for all k >= 2t+1
// (top block at offset t, README Theorem 15.1).  For every rooted (tree, vertex) class on m+1 vertices report:
//   tproved = least t over (g, clean p) with d = t+1          -> k legs for every k >= 2*tproved+1 (proved route)
//   for k = 1..K: is there (g, clean p) with Q(d,t,k)          (clean-cut route, any d)
// argv: m K
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "legs.h"
int m, K; int ea[40], eb[40]; int comp[40]; vector<int> adjl[40];
string canon(int v, int par) { vector<string> c; for (int y : adjl[v]) if (y != par) c.push_back(canon(y, v)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
struct Info { bool parity = false; int tproved = 99; unsigned kmask = 0; string ex; };
map<string, Info> cls; vector<vector<vector<char>>> Q; // Q[t][d][k]
long long nlab = 0, nclean = 0, labWithClean = 0;
void test() {
    nlab++;
    for (int i = 0; i <= m; i++) adjl[i].clear();
    for (int L = 1; L <= m; L++) { adjl[ea[L]].push_back(eb[L]); adjl[eb[L]].push_back(ea[L]); }
    vector<string> cf(m+1); for (int x = 0; x <= m; x++) { cf[x] = canon(x, -1); cls[cf[x]]; }
    bool any = false;
    for (int p = 1; p <= m; p++) {
        int c = 0; bool clean = true; for (int L = 1; L <= m; L++) if (ea[L] < p && eb[L] >= p) c++;
        int t = m - c; for (int L = 1; L <= m; L++) { bool cr = ea[L] < p && eb[L] >= p; if (cr != (L > t)) clean = false; }
        if (!clean) continue; nclean++; any = true;
        for (int x = 0; x <= m; x++) { int d = x < p ? p - x : x - p + 1; Info &I = cls[cf[x]];
            if (d == t+1 && t < I.tproved) { I.tproved = t; char buf[400]; string s; for (int L = m; L >= 1; L--) s += to_string(ea[L]) + "-" + to_string(eb[L]) + " ";
                snprintf(buf, sizeof buf, "x=%d p=%d t=%d edges %s", x, p, t, s.c_str()); I.ex = buf; }
            for (int k = 1; k <= K; k++) if (d < (int)Q[t].size() && Q[t][d][k]) I.kmask |= 1u << k; }
    }
    labWithClean += any;
    for (int p = 1; p <= m; p++) {   // parity cuts: all odd brackets cross p, crossing evens = evens >= 2e
        U C = 0; for (int L = 1; L <= m; L++) if (ea[L] < p && eb[L] >= p) C |= 1ULL << L;
        bool ok = true; for (int L = 1; L <= m; L += 2) if (!(C >> L & 1)) ok = false; if (!ok) continue;
        int e2 = -1; for (int L = 2; L <= m; L += 2) if (C >> L & 1) { e2 = L; break; }
        if (e2 < 0) e2 = (m + 1) % 2 == 0 ? m + 1 : m + 2;
        for (int L = e2; L <= m; L += 2) if (!(C >> L & 1)) ok = false; if (!ok) continue;
        for (int x = 0; x <= m; x++) { int d = x < p ? p - x : x - p + 1; if (d == e2 - 1 || d == e2) cls[cf[x]].parity = true; }
    }
}
void rec(int L) {
    if (L == 0) { test(); return; }
    for (int a = 0; a + L <= m; a++) { int b = a + L; if (comp[a] == comp[b]) continue;
        int save[40]; memcpy(save, comp, sizeof comp); int cb = comp[b], ca = comp[a];
        for (int i = 0; i <= m; i++) if (comp[i] == cb) comp[i] = ca;
        ea[L] = a; eb[L] = b; rec(L-1); memcpy(comp, save, sizeof comp); }
}
int main(int argc, char **argv) {
    m = atoi(argv[1]); K = atoi(argv[2]);
    Q.assign(m+1, vector<vector<char>>(2*m+2, vector<char>(K+1, 0)));
    for (int t = 0; t <= m; t++) for (int d = 1; d <= 2*m+1; d++) for (int k = 1; k <= K; k++) {
        if (t >= 1 && k < 2*t+1) continue;   // impossible by the sum bound
        int w = 2*k; if (t + w > 62 || d + w > 62) continue; U R = 0; for (int r = t+1; r <= t+w; r++) R |= 1ULL << r;
        Q[t][d][k] = solveLegs(0, d, w, R); }
    for (int i = 0; i <= m; i++) comp[i] = i;
    rec(m);
    printf("m=%d (n=%d): labellings %lld, with a clean cut %lld, clean cuts %lld; rooted (tree,vertex) classes %zu\n", m, m+1, nlab, labWithClean, nclean, cls.size());
    map<int,int> th; for (auto &e : cls) th[e.second.tproved]++;
    map<int,int> kk; for (auto &e : cls) kk[e.second.parity ? 1 : 2*e.second.tproved+1]++;
    printf("  proved routes (parity cut: every k >= 1; clean cut: k >= 2t+1): classes by least k0 such that every k >= k0 is proved:"); for (auto &e : kk) printf(" k0=%d:%d", e.first, e.second); printf("\n");
    printf("  least proved threshold t (k >= 2t+1 legs by the clean-cut + top-block route):"); for (auto &e : th) printf(" t=%d:%d", e.first, e.second); printf("  (99 = no clean cut at the right distance)\n");
    printf("  classes NOT reached by the clean-cut route (any d), per k:"); for (int k = 1; k <= K; k++) { int c = 0; for (auto &e : cls) if (!(e.second.kmask >> k & 1)) c++; printf(" k=%d:%d", k, c); } printf("\n");
    for (auto &e : cls) if (!e.second.parity) printf("  no parity route (k=1,2 fail): %s  clean route: %s\n", e.first.c_str(), e.second.ex.c_str());
    for (auto &e : cls) if (!(e.second.kmask >> 3 & 1)) printf("  not reached at k=3: %s  (tproved %d: %s)\n", e.first.c_str(), e.second.tproved, e.second.ex.c_str());
    int shown = 0; for (auto &e : cls) if (!e.second.parity && e.second.tproved >= 2 && shown++ < 8) printf("  t>=2: %s  %s\n", e.first.c_str(), e.second.ex.c_str());
}
