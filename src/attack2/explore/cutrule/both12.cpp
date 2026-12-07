// How much of the one-gap move happens at clean cuts?  For all graceful labellings on m edges, all vertex labels x,
// k = 1..K: count working (g,x,p); those with p clean; (g,x) that work at some p; those that work at some clean p.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "legs.h"
int m, K; int ea[40], eb[40], comp[40];
vector<array<long long,4>> cnt;
int wk[40][40]; long long both12 = 0, only1 = 0, only2 = 0;
void test() { memset(wk, 0, sizeof wk);
    vector<char> clean(m+1);
    for (int p = 1; p <= m; p++) { int c = 0; for (int L = 1; L <= m; L++) if (ea[L] < p && eb[L] >= p) c++; int t = m - c; bool cl = true;
        for (int L = 1; L <= m; L++) if ((ea[L] < p && eb[L] >= p) != (L > t)) cl = false; clean[p] = cl; }
    for (int k = 1; k <= K; k++) { int w = 2*k, n = m + w; vector<char> any(m+1, 0), anyc(m+1, 0);
        for (int p = 1; p <= m; p++) {
            U D = 0; bool good = true;
            for (int L = 1; L <= m; L++) { int a = ea[L], b = eb[L]; if (a >= p) a += w; if (b >= p) b += w; int d = b - a; if (D >> d & 1) { good = false; break; } D |= 1ULL << d; }
            if (!good) continue; U R = ((1ULL << (n+1)) - 2) & ~D;
            for (int x = 0; x <= m; x++) { int xx = x >= p ? x + w : x; if (solveLegs(xx, p, w, R)) { wk[x][p] |= 1 << k; cnt[k][0]++; if (clean[p]) { cnt[k][1]++; anyc[x] = 1; } any[x] = 1; } }
        }
        for (int x = 0; x <= m; x++) { cnt[k][2] += any[x]; cnt[k][3] += anyc[x]; }
    }
}
void post() { for (int x = 0; x <= m; x++) for (int p = 1; p <= m; p++) { int b = wk[x][p] & 6; if (b == 6) both12++; else if (b == 2) only1++; else if (b == 4) only2++; } }
void rec(int L) {
    if (L == 0) { test(); post(); return; }
    for (int a = 0; a + L <= m; a++) { int b = a + L; if (comp[a] == comp[b]) continue;
        int save[40]; memcpy(save, comp, sizeof comp); int cb = comp[b], ca = comp[a];
        for (int i = 0; i <= m; i++) if (comp[i] == cb) comp[i] = ca;
        ea[L] = a; eb[L] = b; rec(L-1); memcpy(comp, save, sizeof comp); }
}
int main(int argc, char **argv) {
    m = atoi(argv[1]); K = atoi(argv[2]); cnt.assign(K+1, {0,0,0,0});
    for (int i = 0; i <= m; i++) comp[i] = i; rec(m);
    printf("k=1 and k=2 at the same (g,x,p): both %lld, only k=1 %lld, only k=2 %lld\n", both12, only1, only2);
    for (int k = 1; k <= K; k++) printf("m=%d k=%d: working (g,x,p) %lld, at clean p %lld | (g,x) working %lld, at some clean p %lld\n", m, k, cnt[k][0], cnt[k][1], cnt[k][2], cnt[k][3]);
}
