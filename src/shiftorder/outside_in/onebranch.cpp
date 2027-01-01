// onebranch.cpp: graceful labellings of ALL trees in which every node has at most 2 neighbours, except that the node with number b may have 3:
// so the path and every spider with three legs.  Lengths n-1, n-2, ..., 1 are placed one after another; the state is the set of pieces so far
// (for every number not yet full: which piece it is in).  Counts are of labelled trees (the path once, not twice; a spider once per symmetry class).
// ./onebranch n        prints  n, paths, then for b = 0..n-1 the number of three-leg spiders with b at the centre
// Pruning: for every convex even f, the sum of f(x')+f(y') over edges still to come is at least 2 f(length) (x' = 2x-(n-1)); used with f = (|.|-t)+ .
// Build: g++ -O2 -std=c++17 -o onebranch onebranch.cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 K; typedef double D;
struct Hs { size_t operator()(const K& k) const { uint64_t a = k, b = k >> 64; a ^= b * 0x9E3779B97F4A7C15ULL; a ^= a >> 31; a *= 0xBF58476D1CE4E5B9ULL; return a ^ a >> 29; } };
int n; size_t peak;
// cell values: 0 untouched, 1..13 piece, 15 full.  bd = neighbours of b so far (kept in the top bits: n <= 31)
D run(int b) {                                                   // b < 0: paths only
    unordered_map<K, D, Hs> cur, nxt; cur[0] = 1; peak = 0;
    vector<int> M(n); for (int i = 0; i < n; i++) M[i] = abs(2 * i - (n - 1));
    for (int d = n - 1; d >= 1; d--) {
        nxt.clear(); vector<int> need(n + 1, 0); for (int t = 0; t <= n; t++) for (int l = 1; l < d; l++) need[t] += 2 * max(0, l - t);
        for (auto& kv : cur) {
            int c[32], bd = (int)(kv.first >> 124) & 3; for (int i = 0; i < n; i++) c[i] = (int)(kv.first >> (4 * i)) & 15;
            for (int x = 0; x + d < n; x++) {
                int y = x + d; if (c[x] == 15 || c[y] == 15 || (c[x] && c[x] == c[y])) continue;
                int e[32]; memcpy(e, c, sizeof e); int nb = bd;
                int p = c[x] ? c[x] : 14, q = c[y] ? c[y] : p == 14 ? 14 : p;  // joined piece gets name p
                if (c[y] && !c[x]) p = c[y];
                for (int i = 0; i < n; i++) if (e[i] && e[i] != 15 && (e[i] == q || e[i] == p)) e[i] = p;
                auto deg = [&](int z) { if (z == b) { nb++; return nb == 3; } return c[z] != 0; };
                e[x] = deg(x) ? 15 : p; e[y] = deg(y) ? 15 : p;
                bool ok = true;                                   // pruning
                int r[32]; for (int i = 0; i < n; i++) r[i] = e[i] == 15 ? 0 : i == b ? 3 - nb : e[i] ? 1 : 2;
                for (int t = 0; t < d && ok; t++) { int s = 0; for (int i = 0; i < n; i++) if (M[i] > t) s += r[i] * (M[i] - t); if (s < need[t]) ok = false; }
                if (!ok) continue;
                int nm[16] = {0}, k = 0; K key = (K)nb << 124;
                for (int i = 0; i < n; i++) { int v = e[i]; if (v && v != 15) { if (!nm[v]) nm[v] = ++k; v = nm[v]; } key |= (K)v << (4 * i); }
                if (k > 13) { fprintf(stderr, "too many pieces\n"); exit(1); }
                nxt[key] += kv.second;
            }
        }
        swap(cur, nxt); peak = max(peak, cur.size());
    }
    D s = 0; for (auto& kv : cur) s += kv.second; return s;
}
int main(int, char** a) {
    n = atoi(a[1]); D p = run(-1); printf("%d %.0f", n, p); size_t pk = peak; D tot = 0;
    vector<D> s(n); for (int b = 0; 2 * b <= n - 1; b++) { s[b] = s[n - 1 - b] = run(b) - p; }
    for (int b = 0; b < n; b++) { printf(" %.0f", s[b]); tot += s[b]; }
    double w = (n - 2) * (n - 3) / 2 / 6.0;                      // sum of 1/symmetries over three-leg spiders
    printf("\n  average N(spider)/N(path) %.4f   states %zu (path), %zu\n", tot / w / (2 * p), pk, peak);
}
