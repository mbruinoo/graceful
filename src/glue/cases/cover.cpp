// cover.cpp N : hanging a leg of 2 nodes on T (m edges).  For all rooted T to N nodes with Z(T) >= 1, which of these gives a labelling of T+leg with 0 on the root:
//  (a) Z_1(T) >= 1: T pushed inside, leg on m+2, 1;
//  (b) a labelling of T with 0 on the root such that the root's leaves, together with m+1 and m+2, contain q and 2q (two leaves q, 2q become the leg 2q, q);
//  (c) node u next to the root, on the middle number x, whose other neighbours are symmetric about (x+y)/2, moves to y (x = m/2+1, y = m+1 or x = (m+1)/2, y = m+2).
// Build: g++ -O2 -std=c++17 -o cover cover.cpp
#include <bits/stdc++.h>
using namespace std; int n, K, par[20]; vector<vector<int>> g; map<string, int> how;
int fnd(int x) { while (par[x] != x) x = par[x]; return x; }
string ahu(int v, int p) { vector<string> c; for (int w : g[v]) if (w != p) c.push_back(ahu(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto& t : c) s += t; return s + ")"; }
void leafcase() { int f = 1, m = n - 1; unsigned L = 1u << (m + 1) | 1u << (m + 2); for (int v : g[0]) if (g[v].size() == 1) L |= 1u << v;
    for (int q = 1; 2 * q <= m + 2; q++) if (L >> q & 1 && L >> 2 * q & 1) f |= 4;
    int x = m % 2 ? (m + 1) / 2 : m / 2 + 1, y = m % 2 ? m + 2 : m + 1; if (find(g[0].begin(), g[0].end(), x) != g[0].end()) { set<int> A(g[x].begin(), g[x].end()), R; A.erase(0); for (int a : A) R.insert(x + y - a); if (A == R) f |= 8; }
    how[ahu(0, -1)] |= f; }
void rec(int d) { if (!d) { if (K) how[ahu(0, -1)] |= 2; else leafcase(); return; }
    for (int i = 0; i + d < n; i++) { int x = i, y = i + d; if (!i) { y = d - K; if (y < 1) continue; } int a = fnd(x), b = fnd(y); if (a == b) continue; par[a] = b; g[x].push_back(y); g[y].push_back(x); rec(d - 1); g[x].pop_back(); g[y].pop_back(); par[a] = a; } }
int main(int c, char** v) { int N = atoi(v[1]); for (n = 2; n <= N; n++) { how.clear(); for (K = 0; K < 2; K++) { iota(par, par + 20, 0); g.assign(n, {}); rec(n - 1); }
        int t = 0, a = 0, b = 0, cc = 0, none = 0; string ex; for (auto& [s, f] : how) if (f & 1) { t++; a += !!(f & 2); b += !!(f & 4); cc += !!(f & 12); if (!(f & 14)) { none++; if (none < 30) ex += "    " + s + "\n"; } }
        printf("n=%d trees with Z>0: %d | (a) %d, (b) %d, (b or c) %d | by none: %d\n%s", n, t, a, b, cc, none, ex.c_str()); fflush(stdout); } }
