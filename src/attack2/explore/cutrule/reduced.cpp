// Reduced one-gap problem for u at label 0 and w = 2k > m, at a gap position p where every
// non-crossing old length is < p.  Then R = A u [p, w-1] u (w + ([0,p-1] \ A)) with A = C n [1,p-1].
// argv: P K.  For p = 1..P and every A in [1,p-1]: which k (with 2k >= p) are solvable.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int gX, gW, gP; set<pair<U,U>> memo;
inline int cellAt(int r) { int c = gX < gP ? gX + r : gX - r; return (c >= gP && c < gP + gW) ? c : -1; }
bool legsR(U H, U R) {
    if (!H) return true;
    int pairs = __builtin_popcountll(H) / 2, ff = 0, fs = 0;
    for (U t = R; t; t &= t-1) { int r = __builtin_ctzll(t); int c = cellAt(r);
        bool canF = c >= 0 && (H >> c & 1), canS = r < gW;
        if (!canF && !canS) return false; if (!canS) ff++; if (!canF) fs++; }
    if (ff > pairs || fs > pairs) return false;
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
bool solv(int p, U A, int k) {
    int w = 2*k; U R = A;
    for (int c = p; c < w; c++) R |= 1ULL << c;
    for (int j = 0; j < p; j++) if (!(A >> j & 1)) R |= 1ULL << (w + j);
    gX = 0; gP = p; gW = w; memo.clear(); return legsR(((1ULL << w) - 1) << p, R);
}
int main(int argc, char **argv) {
    int P = atoi(argv[1]), K = atoi(argv[2]); bool verbose = argc > 3;
    for (int p = 1; p <= P; p++) {
        vector<int> nfail(K+1, 0); int worst = 0; U worstA = 0;
        for (U A = 0; A < (1ULL << p); A += 2) {
            int last = 0;   // largest failing k (with 2k >= p)
            string row;
            for (int k = (p+1)/2; k <= K; k++) { bool s = solv(p, A, k); row += s ? '#' : '.'; if (!s) { last = k; nfail[k]++; } }
            if (last > worst) { worst = last; worstA = A; }
            if (verbose) { printf("p=%d A={", p); for (int j = 1; j < p; j++) if (A >> j & 1) printf("%d,", j); printf("} k=%d..: %s\n", (p+1)/2, row.c_str()); }
        }
        printf("p=%d: largest failing k over all A = %d (A = {", p, worst); for (int j = 1; j < p; j++) if (worstA >> j & 1) printf("%d,", j);
        printf("}); #A failing per k:"); for (int k = (p+1)/2; k <= K; k++) printf(" %d:%d", k, nfail[k]); printf("\n"); fflush(stdout);
    }
}
