// Triple meet-in-the-middle on effect vectors, memory-bounded.
// stdin: n d, then n vectors (d ints); t, then t targets (d ints).
// stdout: lines "target i j k" with V_i + V_j + V_k = target, i <= j <= k (at most CAP per target).
// Targets are processed in chunks so that the table (target - V_k) stays below ~2^24 entries.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static inline u64 hv(const int* v, int d) { u64 h = 1469598103934665603ull; for (int e = 0; e < d; e++) { h ^= (u64)(v[e] + 100000); h *= 1099511628211ull; h ^= h >> 29; } return h | 1ull; }
int main() {
    int n, d; if (scanf("%d %d", &n, &d) != 2) return 1;
    vector<int> a((size_t)n * d);
    for (auto& x : a) scanf("%d", &x);
    int t; scanf("%d", &t);
    vector<int> tg((size_t)t * d);
    for (auto& x : tg) scanf("%d", &x);
    const int CAP = 400;
    vector<int> cnt(t, 0);
    size_t maxent = 1u << 24;
    int chunk = max(1, (int)(maxent / max(n, 1)));
    vector<int> r(d), s(d);
    for (int q0 = 0; q0 < t; q0 += chunk) {
        int q1 = min(t, q0 + chunk);
        size_t ent = (size_t)(q1 - q0) * n, sz = 1; while (sz < 2 * ent) sz <<= 1;
        vector<u64> key(sz, 0); vector<int> who(sz);   // who = (q - q0) * n + k
        for (int q = q0; q < q1; q++) for (int k = 0; k < n; k++) {
            for (int e = 0; e < d; e++) r[e] = tg[(size_t)q * d + e] - a[(size_t)k * d + e];
            u64 h = hv(r.data(), d); size_t p = h & (sz - 1);
            while (key[p]) p = (p + 1) & (sz - 1);
            key[p] = h; who[p] = (q - q0) * n + k;
        }
        for (int i = 0; i < n; i++) for (int j = i; j < n; j++) {
            for (int e = 0; e < d; e++) s[e] = a[(size_t)i * d + e] + a[(size_t)j * d + e];
            u64 h = hv(s.data(), d); size_t p = h & (sz - 1);
            while (key[p]) {
                if (key[p] == h) {
                    int q = q0 + who[p] / n, k = who[p] % n;
                    if (k >= j && cnt[q] < CAP) {
                        bool ok = true;
                        for (int e = 0; e < d && ok; e++) ok = (s[e] + a[(size_t)k * d + e] == tg[(size_t)q * d + e]);
                        if (ok) { cnt[q]++; printf("%d %d %d %d\n", q, i, j, k); }
                    }
                }
                p = (p + 1) & (sz - 1);
            }
        }
    }
    return 0;
}
