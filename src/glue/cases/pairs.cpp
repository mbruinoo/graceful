// pairs.cpp N : tests the pushing inequality  Z(T v S) >= sum_k a_k(S) Z_k(T)  on all pairs of rooted trees whose gluing has at most N nodes.
// a_k(S) = labellings (copies counted) of S with 0 on the root in which every edge joins {0..k} to {k+1..s}.  Z_k as in low.cpp.
// Counts the pairs where the sum (either way round) is >= 1, and where it already gives Z(T)Z(S).  Also the trees T with Z(T) >= 1 and Z_k(T) = 0 for all k >= 1.
// Build: g++ -O2 -std=c++17 -o pairs pairs.cpp
#include <bits/stdc++.h>
using namespace std; int n, K, par[20]; vector<vector<int>> g; typedef map<string, vector<double>> Tab; Tab Z[20], A[20];
int fnd(int x) { while (par[x] != x) x = par[x]; return x; }
string ahu(int v, int p, double& a) { vector<string> c; for (int w : g[v]) if (w != p) c.push_back(ahu(w, v, a)); sort(c.begin(), c.end()); int r = 1; for (size_t i = 1; i < c.size(); i++) { r = c[i] == c[i - 1] ? r + 1 : 1; a *= r; } string s = "("; for (auto& t : c) s += t; return s + ")"; }
void add(Tab& t, const string& s, int k, double a) { auto& v = t[s]; if (v.empty()) v.resize(20); v[k] += a; }
void rec(int d) { if (!d) { double a = 1; string s = ahu(0, -1, a); add(Z[n], s, K, a); if (!K) { int lo = -1, hi = n; for (int x = 0; x < n; x++) for (int y : g[x]) if (x < y) lo = max(lo, x), hi = min(hi, y); if (lo < hi) add(A[n], s, lo, a); } return; }
    for (int i = 0; i + d < n; i++) { int x = i, y = i + d; if (!i) { y = d - K; if (y < 1) continue; } int a = fnd(x), b = fnd(y); if (a == b) continue; par[a] = b; g[x].push_back(y); g[y].push_back(x); rec(d - 1); g[x].pop_back(); g[y].pop_back(); par[a] = a; } }
vector<string> kids(const string& s) { vector<string> c; int d = 0; size_t st = 1; for (size_t i = 1; i + 1 < s.size(); i++) { d += s[i] == '(' ? 1 : -1; if (!d) { c.push_back(s.substr(st, i - st + 1)); st = i + 1; } } return c; }
string glue(const string& s, const string& t) { auto c = kids(s), d = kids(t); c.insert(c.end(), d.begin(), d.end()); sort(c.begin(), c.end()); string q = "("; for (auto& x : c) q += x; return q + ")"; }
int main(int c, char** v) { int N = atoi(v[1]);
    for (n = 2; n <= N; n++) for (K = 0; K < n - 1; K++) { iota(par, par + 20, 0); g.assign(n, {}); rec(n - 1); }
    for (n = 2; n <= N; n++) { int t = 0; string ex; for (auto& [s, z] : Z[n]) if (z[0]) { double q = 0; for (int k = 1; k < n; k++) q += z[k]; if (!q) t++, ex += " " + s; } printf("n=%d trees with Z>=1 and no Z_k, k>=1: %d%s\n", n, t, ex.substr(0, 600).c_str()); }
    for (n = 3; n <= N; n++) { long pairs = 0, bad = 0, one = 0, full = 0, pos = 0; for (int a = 2; a <= n + 1 - a; a++) { int b = n + 1 - a; for (auto& [s, zs] : Z[a]) for (auto& [t, zt] : Z[b]) { if (a == b && t < s) continue; string gl = glue(s, t); auto it = Z[n].find(gl); double r = it == Z[n].end() ? 0 : it->second[0]; auto sum = [&](Tab& al, const string& S, const vector<double>& z) { auto i = al.find(S); double q = 0; if (i != al.end()) for (int k = 0; k < 20; k++) q += i->second[k] * z[k]; return q; };
                double x = sum(A[a], s, zt), y = sum(A[b], t, zs), p = zs[0] * zt[0]; pairs++; if (x > r || y > r) bad++; if (p) { pos++; one += max(x, y) >= 1; full += max(x, y) >= p; } } }
        printf("glued n=%d pairs %ld, inequality broken %ld | both Z>=1: %ld, a sum >= 1 in %ld, a sum >= product in %ld\n", n, pairs, bad, pos, one, full); } }
