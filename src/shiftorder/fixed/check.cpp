// check.cpp n : second program, written separately from spfix.cpp and zero.cpp (other search: tree by tree, number by number).
// Each spider is given as a tree; its nodes get numbers one after another along the legs; a bit mask of used numbers and one of used lengths; no pruning but that.
// Checks (1) leg B hung at the end of a LONGEST leg A: at every number, on every node of B and of the other legs, before >= after;
//        (2) 0 on the centre: before >= after for every joining of two legs.   Build: g++ -O2 -std=c++17 -o check check.cpp
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
#include <algorithm>
using std::vector; typedef long long I;
int n; vector<int> up; vector<vector<I>> tab; int f[32];
void put(int v, unsigned num, unsigned len) {
    if (v == n) { for (int i = 0; i < n; i++) tab[i][f[i]]++; return; }
    int q = f[up[v]]; for (int x = 0; x < n; x++) { if (num >> x & 1) continue; int l = abs(x - q); if (len >> l & 1) continue; f[v] = x; put(v + 1, num | 1u << x, len | 1u << l); }
}
std::map<vector<int>, vector<vector<I>>> memo;     // legs in the given (sorted, longest first) order; rows: centre, then leg by leg from the centre out
const vector<vector<I>>& get(const vector<int>& L) {
    auto it = memo.find(L); if (it != memo.end()) return it->second;
    up.assign(1, -1); for (int a : L) for (int i = 0; i < a; i++) up.push_back(i ? (int)up.size() - 1 : 0);
    tab.assign(n, vector<I>(n, 0)); for (int x = 0; x < n; x++) { f[0] = x; put(1, 1u << x, 0); } return memo[L] = tab; }
int start(const vector<int>& L, size_t i) { int s = 1; for (size_t k = 0; k < i; k++) s += L[k]; return s; }
I c1, b1, c2, b2;
void one(const vector<int>& L) {                    // L longest first
    auto S = get(L);
    for (size_t a = 0; a < L.size(); a++) for (size_t b = 0; b < L.size(); b++) { if (a == b) continue;
        vector<int> R; for (size_t k = 0; k < L.size(); k++) if (k != a && k != b) R.push_back(L[k]); int m = L[a] + L[b]; size_t at = 0; while (at < R.size() && R[at] > m) at++; R.insert(R.begin() + at, m);
        auto& T = get(R); c2++; b2 += S[0][0] < T[0][0]; if (L[a] != L[0]) continue;
        auto cmp = [&](int u, int v) { c1++; for (int x = 0; x < n; x++) if (S[u][x] < T[v][x]) { b1++; break; } };
        for (int i = 0; i < L[b]; i++) cmp(start(L, b) + i, start(R, at) + L[a] + i);
        size_t r = 0; for (size_t k = 0; k < L.size(); k++) if (k != a && k != b) { if (r == at) r++; for (int i = 0; i < L[k]; i++) cmp(start(L, k) + i, start(R, r) + i); r++; } }
}
void all(int left, int mx, vector<int>& L) { if (!left) { if (L.size() > 2) one(L); return; } for (int x = std::min(mx, left); x; x--) { L.push_back(x); all(left - x, x, L); L.pop_back(); } }
int main(int, char** v) { n = atoi(v[1]); vector<int> L; all(n - 1, n - 1, L); printf("n=%d: (1) node by node, A longest: %lld cases, %lld fail; (2) 0 on the centre: %lld cases, %lld fail\n", n, c1, b1, c2, b2); }
