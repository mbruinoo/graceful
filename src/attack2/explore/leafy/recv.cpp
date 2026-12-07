// Which vertices of a buildable placement can receive a new leaf (some insertion of the catalogue hangs on them)?
// Classes: E = label 0 or m; T = has a removable leaf as neighbour; RL = removable leaf; NL = other leaf;
// NB = nbr of 0 or m (not in E,T); I = other internal.  Counts receivable / total per class, n <= NMAX.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
static inline int dig(u64 x, int d) { return (x >> (4 * (d - 1))) & 15; }
static inline u64 setd(u64 x, int d, int v) { x &= ~(15ULL << (4 * (d - 1))); return x | ((u64)v << (4 * (d - 1))); }
template <class F> void insertions(u64 x, int m, F f) {
    int lo[20], hi[20];
    for (int d = 1; d <= m; d++) { lo[d] = dig(x, d); hi[d] = lo[d] + d; }
    for (int g = 0; g <= m + 1; g++) {
        int k = 0, mn = 99;
        for (int d = 1; d <= m; d++) if (lo[d] <= g - 1 && hi[d] >= g) { k++; mn = min(mn, d); }
        int r = m + 1 - k; if (k > 0 && mn != r) continue;
        for (int side = 0; side < 2; side++) {
            int t = side ? g + r - 1 : g - r; if (t < 0 || t > m) continue;
            u64 y = 0;
            for (int d = 1; d <= m; d++) { int L = d >= r ? d + 1 : d; int a = lo[d] >= g ? lo[d] + 1 : lo[d]; y = setd(y, L, a); }
            int tn = t >= g ? t + 1 : t; y = setd(y, r, min(tn, g)); f(y, g, r, t);
        }
    }
}
void removable(u64 x, int m, bool *isleaf, bool *rem) {
    int deg[20] = {0}; for (int d = 1; d <= m; d++) { deg[dig(x, d)]++; deg[dig(x, d) + d]++; }
    for (int v = 0; v <= m; v++) { isleaf[v] = deg[v] == 1; rem[v] = false; }
    for (int d = 1; d <= m; d++) for (int e = 0; e < 2; e++) {
        int v = dig(x, d) + e * d; if (deg[v] != 1) continue; bool ok = true;
        for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((dig(x, f) < v && v < dig(x, f) + f) == (f > d));
        rem[v] = ok;
    }
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); vector<u64> cur = {0};
    const char *nm[6] = {"E(0 or m)", "T(has removable leaf)", "RL(removable leaf)", "NL(other leaf)", "NB(nbr of 0/m)", "I(other internal)"};
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1;
        if (n >= 4) {
            long tot[6] = {0}, ok[6] = {0}; long allrecv = 0;
            for (u64 x : cur) {
                bool rc[20] = {0}; insertions(x, m, [&](u64, int, int, int t) { rc[t] = 1; });
                bool L[20], R[20]; removable(x, m, L, R);
                vector<int> nb[20]; for (int d = 1; d <= m; d++) { nb[dig(x, d)].push_back(dig(x, d) + d); nb[dig(x, d) + d].push_back(dig(x, d)); }
                bool all = true;
                for (int v = 0; v <= m; v++) {
                    int c; bool T = false, NB = false; for (int w : nb[v]) { if (R[w]) T = true; if (w == 0 || w == m) NB = true; }
                    if (v == 0 || v == m) c = 0; else if (T) c = 1; else if (R[v]) c = 2; else if (L[v]) c = 3; else if (NB) c = 4; else c = 5;
                    tot[c]++; ok[c] += rc[v]; all &= rc[v];
                }
                allrecv += all;
            }
            printf("n=%d buildable %zu, every vertex receivable in %ld\n", n, cur.size(), allrecv);
            for (int c = 0; c < 6; c++) printf("   %-24s %9ld / %9ld\n", nm[c], ok[c], tot[c]);
            fflush(stdout);
        }
        if (n == NMAX) break;
        unordered_set<u64> nxt; for (u64 x : cur) insertions(x, m, [&](u64 y, int, int, int) { nxt.insert(y); });
        cur.assign(nxt.begin(), nxt.end());
    }
}
