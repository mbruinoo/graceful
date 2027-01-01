// high.cpp: the whole distribution of the number D of different lengths, by a flat-histogram walk (Wang-Landau, then a long fixed-weight run
// in 8 batches) on numberings, for one tree per input line (format of pathmin.cpp).  Path first.
// Prints for each tree log10 P(D>=k) minus the path's, with the batch spread.  ./high steps_in_millions seed [c] < trees ; with c the walk never goes above n-1-c lengths (the probabilities are then given D <= n-1-c); levels under 2n/5 are left out
// Build: g++ -O2 -std=c++17 -o high high.cpp
#include <bits/stdc++.h>
using namespace std;
int main(int c, char** a) {
    double M = atof(a[1]) * 1e6; mt19937_64 R(atoi(a[2])); int n, t = 0; vector<double> P, PE;
    while (cin >> n) {
        vector<vector<int>> g(n); for (int i = 1; i < n; i++) { int p; cin >> p; g[i].push_back(p); g[p].push_back(i); }
        vector<int> v(n), cnt(n, 0); iota(v.begin(), v.end(), 0); shuffle(v.begin(), v.end(), R); int D = 0;
        auto add = [&](int l) { if (!cnt[l]++) D++; }; auto del = [&](int l) { if (!--cnt[l]) D--; };
        for (int i = 0; i < n; i++) for (int j : g[i]) if (i < j) add(abs(v[i] - v[j]));
        vector<double> w(n, 0), H(n, 0); vector<char> seen(n, 0);
        auto flip = [&](int x, int y) {
            for (int j : g[x]) del(abs(v[x] - v[j])); for (int j : g[y]) if (j != x) del(abs(v[y] - v[j]));
            swap(v[x], v[y]);
            for (int j : g[x]) add(abs(v[x] - v[j])); for (int j : g[y]) if (j != x) add(abs(v[y] - v[j]));
        };
        int cap = c > 3 ? n - 1 - atoi(a[3]) : n - 1; int bot = 2 * n / 5;  /* below this the chance is under 1e-3 and the walk would get lost */ bool freeze = false;                                         // in the long run, levels never seen before are refused
        auto step = [&]() { int x = R() % n, y = R() % (n - 1); if (y >= x) y++; int o = D; flip(x, y);
            if ((D > cap && D > o) || (D < bot && D < o) || (freeze && !seen[D])) { flip(x, y); return; }
            if (D != o && w[o] - w[D] < 0 && (R() >> 11) * 0x1p-53 >= exp(w[o] - w[D])) flip(x, y); };
        for (double lf = 1; lf > 1e-6; lf /= 2) for (long s = 0; s < (long)(M / 20); s++) {
            step(); if (!seen[D]) { double lo = 1e300; for (int k = 0; k < n; k++) if (seen[k]) lo = min(lo, w[k]); w[D] = lo < 1e299 ? lo : 0; seen[D] = 1; }
            w[D] += lf; }
        freeze = true;
        for (int q = 0; q < 6; q++) {                                 // refine: make the walk flat
            fill(H.begin(), H.end(), 0); for (long s = 0; s < (long)(M / 10); s++) { step(); H[D]++; }
            for (int k = 0; k < n; k++) if (H[k]) w[k] += log(H[k]); }
        vector<vector<double>> T(8, vector<double>(n, -1e9));
        for (int b = 0; b < 8; b++) {
            fill(H.begin(), H.end(), 0); for (long s = 0; s < (long)(M / 8); s++) { step(); H[D]++; }
            double top = -1e18; for (int k = 0; k < n; k++) if (H[k]) top = max(top, log(H[k]) + w[k]);
            double Z = 0; vector<double> p(n, 0); for (int k = 0; k < n; k++) if (H[k]) Z += p[k] = exp(log(H[k]) + w[k] - top);
            double s = 0; for (int k = n - 1; k >= 1; k--) { s += p[k]; if (s > 0) T[b][k] = log10(s / Z); }
        }
        vector<double> m(n, 0), e(n, 0);
        for (int k = 1; k < n; k++) { for (auto& x : T) m[k] += x[k] / 8; for (auto& x : T) e[k] += (x[k] - m[k]) * (x[k] - m[k]) / 56; e[k] = sqrt(e[k]); }
        if (!t) { P = m; PE = e; printf("path log10 P(D>=k):"); for (int k = n / 2; k < n; k++) printf(" %d:%.2f", k, m[k]); puts(""); }
        else { printf("tree %d minus path (x = error):", t); int bad = 0;
            for (int k = 2 * n / 5 + 1; k < n; k++) { double s = hypot(e[k], PE[k]); if (m[k] < -1e6 || P[k] < -1e6) { printf(" %d:?", k); continue; }
                printf(" %d:%+.3f(%.3f)", k, m[k] - P[k], s); if (m[k] - P[k] < -3 * s) bad++; }
            printf(" | below path by 3 errors: %d\n", bad); }
        fflush(stdout); t++;
    }
}
