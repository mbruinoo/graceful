// How much of the one-gap move happens at clean cuts?  For all graceful labellings on m edges, all vertex labels x,
// k = 1..K: count working (g,x,p); those with p clean; (g,x) that work at some p; those that work at some clean p.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "legs.h"
int m, K; int ea[40], eb[40], comp[40];
vector<array<long long,4>> cnt;
void test() {
    vector<char> clean(m+1), par(m+1); vector<int> e2v(m+1);
    for (int p = 1; p <= m; p++) { int c = 0; for (int L = 1; L <= m; L++) if (ea[L] < p && eb[L] >= p) c++; int t = m - c; bool cl = true;
        for (int L = 1; L <= m; L++) if ((ea[L] < p && eb[L] >= p) != (L > t)) cl = false; clean[p] = cl;
        U C = 0; for (int L = 1; L <= m; L++) if (ea[L] < p && eb[L] >= p) C |= 1ULL << L; bool ok = true;
        for (int L = 1; L <= m; L += 2) if (!(C >> L & 1)) ok = false;
        int e2 = -1; for (int L = 2; L <= m; L += 2) if (C >> L & 1) { e2 = L; break; } if (e2 < 0) e2 = (m+1) % 2 == 0 ? m+1 : m+2;
        for (int L = e2; L <= m; L += 2) if (!(C >> L & 1)) ok = false; par[p] = ok; e2v[p] = e2; }
    for (int k = 1; k <= K; k++) { int w = 2*k, n = m + w; vector<char> any(m+1, 0), anyc(m+1, 0);
        for (int p = 1; p <= m; p++) {
            U D = 0; bool good = true;
            for (int L = 1; L <= m; L++) { int a = ea[L], b = eb[L]; if (a >= p) a += w; if (b >= p) b += w; int d = b - a; if (D >> d & 1) { good = false; break; } D |= 1ULL << d; }
            if (!good) continue; U R = ((1ULL << (n+1)) - 2) & ~D;
            for (int x = 0; x <= m; x++) { int xx = x >= p ? x + w : x; if (solveLegs(xx, p, w, R)) { cnt[k][0]++; if (clean[p]) { cnt[k][1]++; anyc[x] = 1; } else if (par[p]) cnt[k][2]++; else cnt[k][3]++; any[x] = 1; } }
        }
        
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
    m = atoi(argv[1]); K = atoi(argv[2]); cnt.assign(K+1, {0,0,0,0});
    for (int i = 0; i <= m; i++) comp[i] = i; rec(m);
    for (int k = 1; k <= K; k++) printf("m=%d k=%d: working (g,u,p) %lld: at a clean cut %lld, at a parity cut (not clean) %lld, at neither %lld\n", m, k, cnt[k][0], cnt[k][1], cnt[k][2], cnt[k][3]);
}
