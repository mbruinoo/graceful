// sets.cpp: for every tree and every set S of lengths: numberings that meet every length in S, and numberings that miss all of S.
// Path first in the input. For each S: is the path lowest (meets) / highest (misses)?  Also the chain of the j longest lengths:
// c_j = numberings meeting n-1,...,n-j ; is c_j and the ratio c_(j+1)/c_j lowest for the path?
// Build: g++ -O2 -std=c++17 -o sets sets.cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main() {
    int n, t = 0, N = 0; vector<ll> Pm, Pa; vector<int> badM, badA; vector<int> cj, rj, sj, qj;
    while (cin >> n) {
        N = n; vector<int> par(n, -1); for (int i = 1; i < n; i++) cin >> par[i];
        int L = 1 << (n - 1); vector<ll> h(L, 0); int v[16];
        function<void(int, int, int)> rec = [&](int i, int used, int met) {
            if (i == n) { h[met]++; return; }
            for (int x = 0; x < n; x++) if (!(used >> x & 1)) { v[i] = x; rec(i + 1, used | 1 << x, i ? met | 1 << (abs(x - v[par[i]]) - 1) : met); }
        };
        rec(0, 0, 0);
        vector<ll> m = h, a(L); vector<ll> sub = h;
        for (int b = 0; b < n - 1; b++) for (int S = 0; S < L; S++) { if (!(S >> b & 1)) m[S] += m[S | 1 << b]; else sub[S] += sub[S ^ 1 << b]; }
        for (int S = 0; S < L; S++) a[S] = sub[(L - 1) ^ S];
        if (!t) { Pm = m; Pa = a; badM.assign(L, 0); badA.assign(L, 0); cj.assign(n, 0); rj = sj = qj = cj; }
        else {
            for (int S = 0; S < L; S++) { badM[S] += m[S] < Pm[S]; badA[S] += a[S] > Pa[S]; }
            auto top = [&](int j) { return ((1 << j) - 1) << (n - 1 - j); }; auto low = [&](int j) { return (1 << j) - 1; };
            for (int j = 1; j < n; j++) {
                cj[j] += m[top(j)] < Pm[top(j)]; sj[j] += m[low(j)] < Pm[low(j)];
                rj[j] += (__int128)m[top(j)] * Pm[top(j - 1)] < (__int128)Pm[top(j)] * m[top(j - 1)];
                qj[j] += (__int128)m[low(j)] * Pm[low(j - 1)] < (__int128)Pm[low(j)] * m[low(j - 1)];
            }
        }
        t++;
    }
    int L = 1 << (N - 1), c = 0, e = 0; vector<int> bs(N, 0), as(N, 0), tot(N, 0); string ex; int shown = 0;
    for (int S = 0; S < L; S++) { int k = __builtin_popcount(S); tot[k]++; if (badM[S]) { c++; bs[k]++; if (shown < 12) { shown++; ex += " {"; for (int b = 0; b < N - 1; b++) if (S >> b & 1) ex += to_string(b + 1) + " "; ex += "}x" + to_string(badM[S]); } } if (badA[S]) e++, as[k]++; }
    auto pr = [](const char* s, vector<int>& v) { printf("  %s", s); for (size_t i = 1; i < v.size(); i++) printf(" %d", v[i]); puts(""); };
    printf("n=%d trees %d sets %d | meets all of S: path not lowest for %d sets; misses all of S: path not highest for %d\n", N, t, L, c, e);
    pr("sets by size:            ", tot); pr("meets, bad sets by size: ", bs); pr("misses, bad sets by size:", as); printf("  first bad: %s\n", ex.c_str());
    pr("j longest met, trees below path:", cj); pr("  next ratio below path:        ", rj); pr("j shortest met, trees below path:", sj); pr("  next ratio below path:         ", qj);
}
