// low.cpp N : Z_k(T) for every rooted tree T with at most N nodes and every k >= 0.
// Z_k(T) = numberings (copies counted) of the nodes of T with the root on -k, the other m nodes on 1, ..., m, all edge lengths 1, ..., m once each.  Z_0 = Z.
// A root with q neighbours needs k <= m-q.  Prints, per k, the trees with Z_k = 0 although k <= m-q.   Build: g++ -O2 -std=c++17 -o low low.cpp
#include <bits/stdc++.h>
using namespace std; int n, K, par[20]; vector<vector<int>> g; map<string, map<int, double>> Z[20]; map<string, double>* cur; map<string, double> tab;
int fnd(int x) { while (par[x] != x) x = par[x]; return x; }
string ahu(int v, int p, double& a) { vector<string> c; for (int w : g[v]) if (w != p) c.push_back(ahu(w, v, a)); sort(c.begin(), c.end()); int r = 1; for (size_t i = 1; i < c.size(); i++) { r = c[i] == c[i - 1] ? r + 1 : 1; a *= r; } string s = "("; for (auto& t : c) s += t; return s + ")"; }
void rec(int d) { if (!d) { double a = 1; string s = ahu(0, -1, a); tab[s] += a; return; }
    for (int i = 0; i + d < n; i++) { int x = i, y = i + d; if (!i) { y = d - K; if (y < 1) continue; } int a = fnd(x), b = fnd(y); if (a == b) continue; par[a] = b; g[x].push_back(y); g[y].push_back(x); rec(d - 1); g[x].pop_back(); g[y].pop_back(); par[a] = a; } }
int deg(const string& s) { int d = 0, q = 0; for (size_t i = 1; i + 1 < s.size(); i++) { d += s[i] == '(' ? 1 : -1; if (!d) q++; } return q; }
int main(int c, char** v) { int N = atoi(v[1]); vector<set<string>> A(N + 1); A[1] = {"()"};
    for (n = 2; n <= N; n++) { // all rooted trees: hang one leaf anywhere
        for (auto& s : A[n - 1]) { vector<int> p, st; for (char ch : s) if (ch == '(') { p.push_back(st.empty() ? -1 : st.back()); st.push_back(p.size() - 1); } else st.pop_back(); for (int w = 0; w < n - 1; w++) { g.assign(n, {}); for (int i = 1; i < n - 1; i++) g[i].push_back(p[i]), g[p[i]].push_back(i); g[w].push_back(n - 1); g[n - 1].push_back(w); double a = 1; A[n].insert(ahu(0, -1, a)); } }
        g.assign(n, {}); int m = n - 1; printf("n=%d rooted trees %zu |", n, A[n].size()); string ex;
        for (K = 0; K < m; K++) { iota(par, par + 20, 0); tab.clear(); rec(m); int fit = 0, zero = 0; for (auto& s : A[n]) if (K <= m - deg(s)) { fit++; if (!tab.count(s)) { zero++; if (zero <= 14) ex += "   k=" + to_string(K) + " " + s + "\n"; } } printf(" k=%d: %d of %d zero;", K, zero, fit); }
        puts(""); if (c > 2) fputs(ex.c_str(), stdout); fflush(stdout); } }
