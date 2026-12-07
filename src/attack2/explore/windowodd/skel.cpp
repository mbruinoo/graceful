// Weighted skeleton search.  A skeleton has s classes on 2s ordered interval slots.
// Class i: outer slot o_i, d slot o_{pi(i)}, inner slot I_i, sign (sum/diff).
// Every slot of class i (outer, inner) and the d slot share width w (constant on pi-cycles).
// Centres (doubled): C_j = M + 2*sum_{slots before j} width + width_j, M = 2m+1.
// Class equation: C_I = C_O + C_D (sum) or C_O - C_D (diff).
// Output skeletons whose homogeneous system in (w_cycles, M) has nullity >= 1.
#include <bits/stdc++.h>
using namespace std;
int s, S2;
int main(int argc, char** argv) {
    s = atoi(argv[1]); S2 = 2 * s;
    long long out = 0;
    for (int mask = 0; mask < (1 << S2); mask++) {
        if (__builtin_popcount(mask) != s) continue;
        if (!(mask & 1) || (mask >> (S2 - 1) & 1)) continue;
        vector<int> O, I;
        for (int j = 0; j < S2; j++) (mask >> j & 1 ? O : I).push_back(j);
        vector<int> pi(s); iota(pi.begin(), pi.end(), 0);
        do {
            // cycles
            vector<int> cyc(s, -1); int C = 0;
            for (int i = 0; i < s; i++) if (cyc[i] < 0) { int j = i; while (cyc[j] < 0) { cyc[j] = C; j = pi[j]; } C++; }
            vector<int> ia(s); iota(ia.begin(), ia.end(), 0);
            do {
                // slot widths: var index per slot
                vector<int> wv(S2);
                for (int i = 0; i < s; i++) { wv[O[i]] = cyc[i]; wv[I[ia[i]]] = cyc[i]; }
                // linear form of C_j: coef vector over C+1 vars (last is M)
                vector<vector<int>> F(S2, vector<int>(C + 1, 0));
                vector<int> acc(C + 1, 0);
                for (int j = 0; j < S2; j++) {
                    F[j] = acc; F[j][C] += 1; F[j][wv[j]] += 1;
                    acc[wv[j]] += 2;
                }
                for (int sg = 0; sg < (1 << s); sg++) {
                    bool ok = true;
                    for (int i = 0; i < s && ok; i++) {
                        int o = O[i], d = O[pi[i]], in = I[ia[i]];
                        if (sg >> i & 1) { if (!(d < in && in < o)) ok = false; }  // diff
                        else { if (!(in > o && in > d)) ok = false; }
                    }
                    if (!ok) continue;
                    // matrix
                    vector<vector<double>> A(s, vector<double>(C + 1));
                    for (int i = 0; i < s; i++) {
                        int o = O[i], d = O[pi[i]], in = I[ia[i]];
                        int sgn = (sg >> i & 1) ? -1 : 1;
                        for (int v = 0; v <= C; v++) A[i][v] = F[in][v] - F[o][v] - sgn * F[d][v];
                    }
                    // rank
                    int r = 0; int n = C + 1;
                    for (int c = 0; c < n && r < s; c++) {
                        int p = -1; for (int i = r; i < s; i++) if (fabs(A[i][c]) > 1e-9) { p = i; break; }
                        if (p < 0) continue; swap(A[p], A[r]);
                        for (int i = 0; i < s; i++) if (i != r && fabs(A[i][c]) > 1e-9) {
                            double f = A[i][c] / A[r][c]; for (int v = 0; v < n; v++) A[i][v] -= f * A[r][v];
                        }
                        r++;
                    }
                    if (n - r >= 1) {
                        out++;
                        printf("%d %d |", n - r, C);
                        for (int i = 0; i < s; i++) printf(" %d,%d,%d,%c", O[i], O[pi[i]], I[ia[i]], (sg >> i & 1) ? '-' : '+');
                        printf("\n");
                    }
                }
            } while (next_permutation(ia.begin(), ia.end()));
        } while (next_permutation(pi.begin(), pi.end()));
    }
    fprintf(stderr, "found %lld\n", out);
}
