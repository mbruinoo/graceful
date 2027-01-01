// roots.cpp n : all trees on n nodes with a chosen root v; Z(T,v) = graceful labellings (copies counted) with 0 on v.
// Joins two bare legs at v into one (leg hung at the end of the other): does Z ever rise?   Build: g++ -O2 -std=c++17 -o roots roots.cpp
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G; int n, pos_[20], par[20]; double aut;
string code(const G& g, int v, int p) { vector<string> c; for (int w : g[v]) if (w != p) c.push_back(code(g, w, v)); sort(c.begin(), c.end()); int r = 1; for (size_t i = 1; i < c.size(); i++) { r = c[i] == c[i - 1] ? r + 1 : 1; aut *= r; } string s = "("; for (auto& t : c) s += t; return s + ")"; }
struct R { G g; double c = 0, a = 0; }; unordered_map<string, R> M;
int fnd(int x) { while (par[x] != x) x = par[x]; return x; }
void rec(int d) { if (!d) { G g(n); for (int k = 1; k < n; k++) { g[pos_[k]].push_back(pos_[k] + k); g[pos_[k] + k].push_back(pos_[k]); } aut = 1; auto& r = M[code(g, 0, -1)]; if (!r.c) r.g = g, r.a = aut; r.c++; return; }
    for (int i = 0; i + d < n; i++) { int a = fnd(i), b = fnd(i + d); if (a == b) continue; par[a] = b; pos_[d] = i; rec(d - 1); par[a] = a; } }
int main(int, char** v) { n = atoi(v[1]); iota(par, par + 20, 0); rec(n - 1); long m = 0, bad = 0, sb = 0; vector<string> out; double low = 1e9; 
    for (auto& [s, r] : M) { auto& g = r.g; vector<vector<int>> L; for (int y : g[0]) { vector<int> l; int p = 0, q = y; while (1) { l.push_back(q); if (g[q].size() != 2) break; int w = g[q][0] == p ? g[q][1] : g[q][0]; p = q; q = w; } if (g[q].size() == 1) L.push_back(l); }
        for (size_t i = 0; i < L.size(); i++) for (size_t j = i + 1; j < L.size(); j++) { G h = g; int a = L[i][0], e = L[j].back(); h[0].erase(find(h[0].begin(), h[0].end(), a)); for (int& z : h[a]) if (!z) z = e; h[e].push_back(a); aut = 1; auto it = M.find(code(h, 0, -1)); double K = it == M.end() ? 0 : it->second.c * it->second.a, N = r.c * r.a; m++; if (K) low = min(low, N / K);
            if (K > N) { bad++; if (out.size() < 6) { char b[200]; snprintf(b, 200, "  rises %.0f -> %.0f: joining legs %zu and %zu at the root of %s", N, K, L[i].size(), L[j].size(), s.c_str()); out.push_back(b); } } } }
    printf("n=%d rooted trees with Z>0: %zu; joinings at the root %ld, Z rises %ld, smallest ratio %.3f\n", n, M.size(), m, bad, low); for (auto& o : out) puts(o.c_str()); }
