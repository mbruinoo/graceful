// lead.cpp: L_j(T) = numberings 0..n-1 in which all of the lengths n-1, ..., n-j occur, for j = 1..J, one tree per line (format of pathmin.cpp).
// Numbers are given out in the order 0, n-1, 1, n-2, ...; after 2i numbers the i longest lengths are decided, so the search stops early.
// ./lead J < trees   (J = 0: all j up to n-1)     prints L_1 ... L_J.   Build: g++ -O2 -std=c++17 -o lead lead.cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n, J, H, at[32], lab[32]; vector<int> g[32]; int adj[32]; ll L[32], F[32];
static bool has(int i) { int l = n - i; for (int s = 0; s + l < n; s++) if (adj[at[s]] >> at[s + l] & 1) return true; return false; }
void rec(int k, int used) {
    if (k == n) { for (int i = H + 1; i <= J; i++) { if (!has(i)) return; L[i]++; } return; }
    int s = k & 1 ? n - 1 - k / 2 : k / 2;
    for (int v = 0; v < n; v++) if (!(used >> v & 1)) {
        at[s] = v;
        if ((k & 1) && k / 2 < H) { int i = k / 2 + 1; if (!has(i)) continue; L[i] += F[n - 2 * i]; if (i == J) continue; }
        rec(k + 1, used | 1 << v);
    }
}
int main(int c, char** a) {
    int J0 = atoi(a[1]); F[0] = 1; for (int i = 1; i < 21; i++) F[i] = F[i - 1] * i;
    while (cin >> n) {
        for (int i = 0; i < n; i++) adj[i] = 0, L[i] = 0;
        for (int i = 1; i < n; i++) { int p; cin >> p; adj[i] |= 1 << p; adj[p] |= 1 << i; }
        J = J0 ? J0 : n - 1; H = min(J, n / 2); rec(0, 0);
        for (int i = 1; i <= J; i++) printf("%lld ", L[i]); puts("");
    }
}
