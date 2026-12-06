// Enumerate combinatorial types of folded designs with K blocks and report those whose
// linear system leaves both p and q free (2-parameter families).
// Unknowns: l_0..l_{K-1}, p, q ; constant column last.
// Block i: source start u_i = 1 + sum_{j<i} l_j; target start w_i = 1 + sum_{j before i in tgt} l_j.
// kind: 0 = D+ (centre = w-u), 1 = D- (centre = u-w), 2 = A (centre = 2p+2q+1 - (u+w+l-1)).
// chunk centre = s + l - 1, s = 1 (odd) or 2 (even) + 2*sum of earlier chunk lengths in that parity.
// Equations: centre_i = chunkcentre_i ; sum odd l = q ; sum even l = p.
#include <bits/stdc++.h>
using namespace std;
int K;
typedef vector<double> Row;
int rankOf(vector<Row> A, int ncols, bool &consistent, vector<int> &pivcols) {
    int r = 0; int m = A.size(); pivcols.clear();
    for (int c = 0; c < ncols && r < m; c++) {
        int pr = -1; double best = 1e-9;
        for (int i = r; i < m; i++) if (fabs(A[i][c]) > best) { best = fabs(A[i][c]); pr = i; }
        if (pr < 0) continue;
        swap(A[r], A[pr]);
        for (int i = 0; i < m; i++) if (i != r && fabs(A[i][c]) > 1e-12) {
            double f = A[i][c] / A[r][c];
            for (int k = 0; k <= ncols; k++) A[i][k] -= f * A[r][k];
        }
        pivcols.push_back(c); r++;
    }
    consistent = true;
    for (int i = r; i < m; i++) if (fabs(A[i][ncols]) > 1e-9) consistent = false;
    return r;
}
int main(int argc, char **argv) {
    K = atoi(argv[1]);
    int nv = K + 2; // unknowns
    vector<int> tgt(K); iota(tgt.begin(), tgt.end(), 0);
    long long found = 0, tried = 0;
    int shard = argc > 2 ? atoi(argv[2]) : -1;
    do {
        if (shard >= 0 && tgt[0] != shard) continue;
        // target position prefix sums: w_i = 1 + sum of l_j for j before i in tgt
        vector<vector<int>> before(K);
        for (int t = 0; t < K; t++) for (int s = 0; s < t; s++) before[tgt[t]].push_back(tgt[s]);
        int nk = 1; for (int i = 0; i < K; i++) nk *= 3;
        for (int kc = 0; kc < nk; kc++) {
            vector<int> kind(K); int t = kc; for (int i = 0; i < K; i++) { kind[i] = t % 3; t /= 3; }
            for (int par = 0; par < (1 << K); par++) {
                vector<int> odd, even;
                for (int i = 0; i < K; i++) ((par >> i) & 1 ? odd : even).push_back(i);
                if (odd.empty()) continue;
                sort(odd.begin(), odd.end());
                do {
                    sort(even.begin(), even.end());
                    do {
                        tried++;
                        vector<Row> A;
                        for (int i = 0; i < K; i++) {
                            Row r(nv + 1, 0.0);
                            // lhs centre
                            Row U(nv + 1, 0.0), Wv(nv + 1, 0.0);
                            U[nv] = 1; for (int j = 0; j < i; j++) U[j] += 1;
                            Wv[nv] = 1; for (int j : before[i]) Wv[j] += 1;
                            if (kind[i] == 0) for (int k = 0; k <= nv; k++) r[k] = Wv[k] - U[k];
                            else if (kind[i] == 1) for (int k = 0; k <= nv; k++) r[k] = U[k] - Wv[k];
                            else {
                                r[K] += 2; r[K + 1] += 2; r[nv] += 1;
                                for (int k = 0; k <= nv; k++) r[k] -= U[k] + Wv[k];
                                r[i] -= 1; r[nv] += 1;
                            }
                            // minus chunk centre
                            bool isodd = (par >> i) & 1;
                            vector<int> &lst = isodd ? odd : even;
                            r[nv] -= isodd ? 1 : 2;
                            for (int j : lst) { if (j == i) break; r[j] -= 2; }
                            r[i] -= 1; r[nv] += 1;
                            A.push_back(r);
                        }
                        Row r1(nv + 1, 0.0), r2(nv + 1, 0.0);
                        for (int j : odd) r1[j] += 1; r1[K + 1] -= 1;
                        for (int j : even) r2[j] += 1; r2[K] -= 1;
                        A.push_back(r1); A.push_back(r2);
                        // move constant to rhs: rows are lhs - rhs = 0 with const in column nv => A x = -const
                        for (auto &row : A) row[nv] = -row[nv];
                        bool cons; vector<int> piv;
                        int rk = rankOf(A, nv, cons, piv);
                        if (!cons) continue;
                        // p, q both free <=> after elimination ordering l's first, p and q are non-pivot
                        bool pfree = find(piv.begin(), piv.end(), K) == piv.end();
                        bool qfree = find(piv.begin(), piv.end(), K + 1) == piv.end();
                        if (pfree && qfree) {
                            found++;
                            printf("T %d", K);
                            for (int i = 0; i < K; i++) printf(" %d", tgt[i]);
                            printf(" |");
                            for (int i = 0; i < K; i++) printf(" %d", kind[i]);
                            printf(" | o");
                            for (int j : odd) printf(" %d", j);
                            printf(" | e");
                            for (int j : even) printf(" %d", j);
                            printf(" | rank %d\n", rk);
                        }
                    } while (next_permutation(even.begin(), even.end()));
                } while (next_permutation(odd.begin(), odd.end()));
            }
        }
    } while (next_permutation(tgt.begin(), tgt.end()));
    fprintf(stderr, "K=%d tried %lld found %lld\n", K, tried, found);
}
