// profile.cpp: as onebranch.cpp (read that first); also the average of (x+y-(n-1))^2 over all those labellings, length by length,
// and the forecast (n-l) + sum over nodes of (degree-2)(|x'|-l)+ , averaged in the same way.
// ./profile n b   (b = -1: paths; else three-leg spiders with b at the centre, paths included when b has 2 neighbours)
// graceful labellings of ALL trees in which every node has at most 2 neighbours, except that the node with number b may have 3:
// so the path and every spider with three legs.  Lengths n-1, n-2, ..., 1 are placed one after another; the state is the set of pieces so far
// (for every number not yet full: which piece it is in).  Counts are of labelled trees (the path once, not twice; a spider once per symmetry class).
// Pruning: for every convex even f, the sum of f(x')+f(y') over edges still to come is at least 2 f(length) (x' = 2x-(n-1)); used with f = (|.|-t)+ .
// Build: g++ -O2 -std=c++17 -o profile profile.cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 K; struct D { double c = 0; array<double, 32> v{}; };
struct Hs { size_t operator()(const K& k) const { uint64_t a = k, b = k >> 64; a ^= b * 0x9E3779B97F4A7C15ULL; a ^= a >> 31; a *= 0xBF58476D1CE4E5B9ULL; return a ^ a >> 29; } };
int n; size_t peak;
// cell values: 0 untouched, 1..13 piece, 15 full.  bd = neighbours of b so far (kept in the top bits: n <= 31)
void run(int b) {                                                   // b < 0: paths only
    unordered_map<K, D, Hs> cur, nxt; cur[0].c = 1; peak = 0;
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
                D& z = nxt[key]; z.c += kv.second.c; for (int i = d + 1; i < n; i++) z.v[i] += kv.second.v[i]; z.v[d] += kv.second.c * (x + y - n + 1) * (x + y - n + 1);
            }
        }
        swap(cur, nxt); peak = max(peak, cur.size());
    }
    double N = 0; vector<double> v(n), f(n);
    for (auto& kv : cur) { int bd = (int)(kv.first >> 124) & 3; if (b >= 0 && bd != 3) continue; double c = kv.second.c; N += c;
        for (int l = 1; l < n; l++) { v[l] += kv.second.v[l]; double w = n - l + (b >= 0 ? max(0, M[b] - l) : 0);
            for (int i = 0; i < n; i++) if (((int)(kv.first >> (4 * i)) & 15) != 15) w -= max(0, M[i] - l); f[l] += c * w; } }
    printf("n %d b %d labellings %.0f\n", n, b, N); double s = 0; for (int l = 1; l < n; l++) { printf("%d %.3f %.3f\n", l, v[l] / N, f[l] / N); s += v[l] / N; }
    printf("sum %.3f, n(n-1)/2 = %d\n", s, n * (n - 1) / 2);
}
int main(int, char** a) { n = atoi(a[1]); run(atoi(a[2])); }
