// Direct search for a peelable line. Input: m, then m-1 edges; the LAST vertex (m-1) is the leaf to peel.
// Looks for a labelling of the m dots that is graceful AND stays graceful when the leaf is lifted out and
// the gap closed. Annealing with label swaps; cost = missing bracket lengths before + after.
// Usage: leafpeelsa ITERS RESTARTS SEED < instance   -> prints "ok" and the line, or "none".
#include <bits/stdc++.h>
using namespace std;
int m; vector<int> ea, eb, lab; int leaf;
int cost() {
    static vector<int> c1, c2; c1.assign(m, 0); c2.assign(m, 0);
    int x = lab[leaf], miss = 0;
    for (size_t i = 0; i < ea.size(); i++) {
        int a = lab[ea[i]], b = lab[eb[i]];
        if (!c1[abs(a - b)]++) miss--;
        if (ea[i] != leaf && eb[i] != leaf) { a -= a > x; b -= b > x; if (!c2[abs(a - b)]++) miss--; }
    }
    return miss + (m - 1) + (m - 2);
}
int main(int argc, char** argv) {
    long iters = atol(argv[1]); int rs = atoi(argv[2]); unsigned seed = atoi(argv[3]);
    scanf("%d", &m); ea.resize(m - 1); eb.resize(m - 1);
    for (int i = 0; i < m - 1; i++) scanf("%d %d", &ea[i], &eb[i]);
    leaf = m - 1; mt19937 rng(seed); lab.resize(m);
    for (int r = 0; r < rs; r++) {
        iota(lab.begin(), lab.end(), 0); shuffle(lab.begin(), lab.end(), rng);
        int c = cost(); double T = 1.0;
        for (long it = 0; it < iters && c; it++) {
            int i = rng() % m, j = rng() % m; if (i == j) continue;
            swap(lab[i], lab[j]); int d = cost();
            if (d <= c || (rng() % 1000000) < 1e6 * exp((c - d) / T)) c = d; else swap(lab[i], lab[j]);
            T = 0.25 + 0.75 * (1.0 - (double)it / iters);
            if (c == 0) break;
        }
        if (!c) { printf("ok\n"); for (int v = 0; v < m; v++) printf("%d ", lab[v]); printf("\n"); return 0; }
    }
    printf("none\n");
}
