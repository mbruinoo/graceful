// DFS enumeration of 2-parameter families of folded designs with K blocks.
// For each target order, build the chunk sequence (odd chunks in value order, then even chunks)
// block by block, choosing kind (D+, D-, A); add the block's centre equation and prune as soon
// as the equations force a relation between p and q.
// Output format identical to enumtypes.cpp.
#include <bits/stdc++.h>
using namespace std;
int K, NV; // unknowns l_0..l_{K-1}, p (K), q (K+1); column NV = constant
typedef array<double, 12> Row;
vector<int> tgt; vector<vector<int>> before;
long long leaves = 0, found = 0;
// incremental echelon form: rows reduced, pivot columns
struct Ech { vector<Row> rows; vector<int> piv; };
bool addRow(Ech &E, Row r) {   // returns false if inconsistent or p/q becomes pivot
    for (size_t i = 0; i < E.rows.size(); i++) {
        int c = E.piv[i];
        if (fabs(r[c]) > 1e-12) { double f = r[c]; for (int k = 0; k <= NV; k++) r[k] -= f * E.rows[i][k]; }
    }
    int c = -1;
    for (int k = 0; k < NV; k++) if (fabs(r[k]) > 1e-9) { c = k; break; }
    if (c < 0) return fabs(r[NV]) < 1e-9;
    if (c >= K) return false;   // only p, q left: relation between p and q (or contradiction)
    double f = r[c]; for (int k = 0; k <= NV; k++) r[k] /= f;
    for (auto &row : E.rows) if (fabs(row[c]) > 1e-12) { double g = row[c]; for (int k = 0; k <= NV; k++) row[k] -= g * r[k]; }
    E.rows.push_back(r); E.piv.push_back(c);
    return true;
}
int kind[16], seqOdd[16], seqEven[16]; int nOdd, nEven; bool used[16];
Row centreEq(int i, int k, const vector<int> &prev, bool isodd) {
    Row r{}; Row U{}, W{};
    U[NV] = 1; for (int j = 0; j < i; j++) U[j] += 1;
    W[NV] = 1; for (int j : before[i]) W[j] += 1;
    if (k == 0) for (int t = 0; t <= NV; t++) r[t] = W[t] - U[t];
    else if (k == 1) for (int t = 0; t <= NV; t++) r[t] = U[t] - W[t];
    else {
        r[K] += 2; r[K + 1] += 2; r[NV] += 1;
        for (int t = 0; t <= NV; t++) r[t] -= U[t] + W[t];
        r[i] -= 1; r[NV] += 1;
    }
    r[NV] -= isodd ? 1 : 2;
    for (int j : prev) r[j] -= 2;
    r[i] -= 1; r[NV] += 1;
    // equation r . (x,1) = 0  -> store as A x = -const
    r[NV] = -r[NV];
    return r;
}
void output() {
    found++;
    printf("T %d", K); for (int i = 0; i < K; i++) printf(" %d", tgt[i]);
    printf(" |"); for (int i = 0; i < K; i++) printf(" %d", kind[i]);
    printf(" | o"); for (int j = 0; j < nOdd; j++) printf(" %d", seqOdd[j]);
    printf(" | e"); for (int j = 0; j < nEven; j++) printf(" %d", seqEven[j]);
    printf(" | rank 0\n");
}
void dfs(Ech E, int placed, bool inEven) {
    if (placed == K) {
        if (!inEven) return;   // need at least... (evens may be empty only if p=0: skip)
        Row r{}; for (int j = 0; j < nEven; j++) r[seqEven[j]] += 1; r[K] -= 1;
        if (!addRow(E, r)) return;
        leaves++; output(); return;
    }
    if (!inEven && nOdd > 0) {
        // option: switch to even chunks; add odd-sum equation
        Row r{}; for (int j = 0; j < nOdd; j++) r[seqOdd[j]] += 1; r[K + 1] -= 1;
        Ech E2 = E;
        if (addRow(E2, r)) dfs(E2, placed, true);
    }
    for (int i = 0; i < K; i++) if (!used[i]) {
        for (int k = 0; k < 3; k++) {
            vector<int> prev;
            if (inEven) prev.assign(seqEven, seqEven + nEven); else prev.assign(seqOdd, seqOdd + nOdd);
            Row r = centreEq(i, k, prev, !inEven);
            Ech E2 = E;
            if (!addRow(E2, r)) continue;
            used[i] = true; kind[i] = k;
            if (inEven) seqEven[nEven++] = i; else seqOdd[nOdd++] = i;
            dfs(E2, placed + 1, inEven);
            if (inEven) nEven--; else nOdd--;
            used[i] = false;
        }
    }
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); NV = K + 2;
    int shard = argc > 2 ? atoi(argv[2]) : -1;
    tgt.resize(K); iota(tgt.begin(), tgt.end(), 0);
    do {
        if (shard >= 0 && tgt[0] != shard) continue;
        before.assign(K, {});
        for (int t = 0; t < K; t++) for (int s = 0; s < t; s++) before[tgt[t]].push_back(tgt[s]);
        Ech E; nOdd = nEven = 0; memset(used, 0, sizeof used);
        dfs(E, 0, false);
    } while (next_permutation(tgt.begin(), tgt.end()));
    fprintf(stderr, "K=%d found %lld\n", K, found);
}
