// Gap at p (default p = m), u at label 0.  The leg problem depends only on C = set of old lengths crossing p.
// For p = m, C = lengths at the vertex labelled m, any subset of [1,m] containing m.
// argv: m K [p]. For each k: how many C (m in C, plus |C| <= deg bound none) are solvable; list a few failures.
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
int main(int argc, char **argv) {
    int m = atoi(argv[1]), K = atoi(argv[2]); int p = argc > 3 ? atoi(argv[3]) : m;
    for (int k = 1; k <= K; k++) {
        int w = 2*k, n = m + w; long long tot = 0, ok = 0; vector<U> bad;
        for (U C = 0; C < (1ULL << (m+1)); C += 2) {
            if (p == m && !(C >> m & 1)) continue;
            bool valid = true; for (int c = 1; c + w <= m; c++) if ((C >> c & 1) && !(C >> (c+w) & 1)) valid = false;
            if (!valid) continue; tot++;
            U R = 0; for (int c = 1; c <= m; c++) if ((C >> c & 1) && !(c > w && (C >> (c-w) & 1))) R |= 1ULL << c;
            for (int r = m+1; r <= n; r++) if (!(r - w >= 1 && (C >> (r-w) & 1))) R |= 1ULL << r;
            gX = 0; gP = p; gW = w; memo.clear();
            if (legsR(((1ULL << w) - 1) << p, R)) ok++; else bad.push_back(C);
        }
        printf("m=%d p=%d k=%d: crossing sets C (valid) %lld, solvable %lld", m, p, k, tot, ok);
        int shown = 0; for (U C : bad) { if (shown++ >= 4) break; printf(" | C="); for (int c = 1; c <= m; c++) if (C >> c & 1) printf("%d,", c); }
        printf("\n");
    }
}
