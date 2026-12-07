// Independent referee brute force for Theorem W (topL/REPORT.md).
// Enumerates every top block at offset m for every multiset of leg lengths
// with k legs and N <= NMAX, in two modes: DEC (lengths strictly decrease
// outward) and FREE (no order condition). For each block it checks
//   (a) the coin identity  sum w(v) v = sum v,
//   (b) Theorem W: 2m(N-k) <= (k-1)(N-k) + E*O,
//   (c) equality  <=>  ladder structure (checked directly from labels:
//       every leg zigzag x1>x2<x3>..., valleys = the H smallest labels,
//       then even-leg tips, then odd-leg tips, then the rest),
//   (d) at k=2m+1, all legs length L: counts band blocks.
// usage: brute m NMAX free(0/1) [kmax]
#include <bits/stdc++.h>
using namespace std;
int m, N, k, FREE_;
vector<int> lens;              // leg lengths, nonincreasing
vector<vector<int>> leg;       // labels
vector<char> usedL, usedD;     // label used, length used (index = value)
long long nblocks, nviol, neq, neq_noladder, nladder_noeq, nident_bad, nband;
bool samelen;

bool isLadder() {
    // zigzag with x1>x2 for l>=2
    int E = 0, O = 0, H = 0;
    vector<int> valleys, etips, otips, rest;
    for (int i = 0; i < k; i++) {
        int l = lens[i];
        if (l % 2 == 0) E++; else O++;
        H += (l + 1) / 2 - 1;
        auto &x = leg[i];
        for (int j = 0; j + 1 < l; j++) {
            bool down = (j % 2 == 0);   // x_{j+1} -> x_{j+2} (1-based) should go down when j+1 odd
            if (down && !(x[j] > x[j + 1])) return false;
            if (!down && !(x[j] < x[j + 1])) return false;
        }
        for (int j = 0; j < l; j++) {
            if (j == l - 1) { if (l % 2 == 0) etips.push_back(x[j]); else otips.push_back(x[j]); }
            else if (j % 2 == 1) valleys.push_back(x[j]);   // 1-based even position, interior
            else rest.push_back(x[j]);
        }
    }
    if ((int)valleys.size() != H) return false;
    auto mx = [](vector<int>&v){ return v.empty()? INT_MIN : *max_element(v.begin(), v.end()); };
    auto mn = [](vector<int>&v){ return v.empty()? INT_MAX : *min_element(v.begin(), v.end()); };
    // ordering of groups: valleys < etips < otips < rest (skip empty groups)
    vector<vector<int>*> g = {&valleys, &etips, &otips, &rest};
    int prevmax = INT_MIN;
    for (auto p : g) { if (p->empty()) continue; if (mn(*p) < prevmax) return false; prevmax = mx(*p); }
    return true;
}

void finish() {
    nblocks++;
    long long sw = 0, sv = 0;
    int E = 0, O = 0;
    for (int i = 0; i < k; i++) {
        auto &x = leg[i]; int l = lens[i];
        if (l % 2 == 0) E++; else O++;
        for (int j = 0; j < l; j++) {
            int w = 0;
            if (j >= 1 && x[j] < x[j - 1]) w += 2;          // edge (j-1,j), j>=1 (0-based) is edge index >=2
            if (j + 1 < l && x[j] < x[j + 1]) w += 2;
            if (j == l - 1) w += 1;
            sw += (long long)w * x[j]; sv += x[j];
        }
    }
    if (sw != sv) nident_bad++;
    long long lhs = 2LL * m * (N - k), rhs = (long long)(k - 1) * (N - k) + (long long)E * O;
    if (lhs > rhs) {
        nviol++;
        if (nviol <= 3) { printf("VIOLATION m=%d:", m); for (auto &x : leg) { printf(" ("); for (int v : x) printf("%d,", v); printf(")"); } printf("\n"); }
    }
    bool lad = isLadder();
    if (lhs == rhs) { neq++; if (!lad) neq_noladder++; }
    else if (lad) nladder_noeq++;
    if (samelen && k == 2 * m + 1) {
        int L = lens[0]; bool band = true;
        for (int j = 0; j < L && band; j++) {
            vector<int> c; for (int i = 0; i < k; i++) c.push_back(leg[i][j]);
            sort(c.begin(), c.end());
            for (int i = 1; i < k; i++) if (c[i] != c[0] + i) band = false;
            if ((c[0] + m) % k != 0) band = false;
        }
        if (band) nband++;
    }
}

void dfs(int i, int j) {
    if (i == k) { finish(); return; }
    if (j == lens[i]) { dfs(i + 1, 0); return; }
    int prev = j ? leg[i][j - 1] : 0;
    int prevlen = j ? abs(leg[i][j - 1] - (j >= 2 ? leg[i][j - 2] : 0)) : INT_MAX;
    int lo = m + 1;
    // canonical order among equal-length legs: first labels increasing
    if (j == 0 && i > 0 && lens[i] == lens[i - 1]) lo = leg[i - 1][0] + 1;
    for (int v = lo; v <= m + N; v++) {
        if (usedL[v]) continue;
        int d = abs(v - prev);
        if (d < m + 1 || d > m + N || usedD[d]) continue;
        if (!FREE_ && d >= prevlen) continue;
        if (d == v && j > 0) {}  // fine
        usedL[v] = 1; usedD[d] = 1; leg[i][j] = v;
        // if v==d (j==0) both flags set on same index in different arrays: ok
        dfs(i, j + 1);
        usedL[v] = 0; usedD[d] = 0;
    }
}

int main(int argc, char **argv) {
    m = atoi(argv[1]); int NMAX = atoi(argv[2]); FREE_ = atoi(argv[3]);
    int KMAX = argc > 4 ? atoi(argv[4]) : 99;
    long long T = 0, TV = 0, TE = 0, TENL = 0, TLNE = 0, TIB = 0;
    // enumerate partitions of N (nonincreasing parts) with N<=NMAX
    for (N = 1; N <= NMAX; N++) {
        vector<int> part;
        function<void(int, int)> gen = [&](int rem, int mx) {
            if (rem == 0) {
                lens = part; k = lens.size();
                if (k > KMAX) return;
                if (getenv("BANDONLY") && !(lens.front()==lens.back() && k==2*m+1 && N==NMAX)) return;
                samelen = (lens.front() == lens.back());
                leg.assign(k, vector<int>()); for (int i = 0; i < k; i++) leg[i].assign(lens[i], 0);
                usedL.assign(m + N + 2, 0); usedD.assign(m + N + 2, 0);
                nblocks = nviol = neq = neq_noladder = nladder_noeq = nident_bad = nband = 0;
                dfs(0, 0);
                T += nblocks; TV += nviol; TE += neq; TENL += neq_noladder; TLNE += nladder_noeq; TIB += nident_bad;
                if (samelen && k == 2 * m + 1 && lens[0] >= 2)
                    printf("m=%d L=%d k=%d blocks=%lld band=%lld eq=%lld\n", m, lens[0], k, nblocks, nband, neq);
                return;
            }
            for (int p = min(rem, mx); p >= 1; p--) { part.push_back(p); gen(rem - p, p); part.pop_back(); }
        };
        gen(N, N);
    }
    printf("SUMMARY m=%d NMAX=%d free=%d kmax=%d: blocks=%lld identity_fail=%lld W_viol=%lld equality=%lld eq_not_ladder=%lld ladder_not_eq=%lld\n",
           m, NMAX, FREE_, KMAX, T, TIB, TV, TE, TENL, TLNE);
}
