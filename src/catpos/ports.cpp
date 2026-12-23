// ports N : E(w) for all words w (0/1 letters = spine node without / with a leaf) with at most N nodes, by listing every alpha-labelling of every tree with at most 3 edges per node.
// Output: word, sizes of the side of the first node and of the last node, same side?, pairs p,q
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<int> V;
struct Run { int n, f, g; int fa[40]; int deg[40]; vector<int> ad[40]; map<string, set<int>>* M;
  int find(int x) { while (fa[x] != x) x = fa[x]; return x; }
  void leafcase() { // nodes 0..f-1 side A (position i), f..n-1 side B
    vector<int> I; for (int i = 0; i < n; i++) if (deg[i] > 1) I.push_back(i); vector<int> cand[2];
    if (n <= 3) { for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) tryp(a, b); return; }
    vector<int> ends; for (int x : I) { int k = 0; for (int y : ad[x]) k += deg[y] > 1; if (k > 2) return; if (k <= 1) ends.push_back(x); }
    if (ends.size() == 1) ends.push_back(ends[0]); auto cd = [&](int e) { V r{e}; for (int y : ad[e]) if (deg[y] == 1) r.push_back(y); return r; }; V A = cd(ends[0]), B = cd(ends[1]); for (int a : A) for (int b : B) { tryp(a, b); if (a != b) tryp(b, a); } }
  void tryp(int a, int b) { V p; function<bool(int,int)> go = [&](int x, int pr) { p.push_back(x); if (x == b) return true; for (int y : ad[x]) if (y != pr && go(y, x)) return true; p.pop_back(); return false; }; go(a, -1); char on[40] = {0}; for (int x : p) on[x] = 1; string w; int c = p.size(); for (int x : p) { int l = 0; for (int y : ad[x]) if (!on[y]) { l++; if (deg[y] > 1) return; } if (l > 1) return; c += l; w += char('0' + l); } if (c != n) return;
    int pa = a < f ? a : a - f, pb = b < f ? b : b - f; (*M)[w].insert(pa * 64 + pb); }
  void rec(int s) { if (s == n - 1) { leafcase(); return; } for (int i = max(0, s - g + 1); i <= min(s, f - 1); i++) { int j = f + s - i; if (deg[i] >= 3 || deg[j] >= 3) continue; int x = find(i), y = find(j); if (x == y) continue; fa[x] = y; deg[i]++; deg[j]++; ad[i].push_back(j); ad[j].push_back(i); rec(s + 1); ad[i].pop_back(); ad[j].pop_back(); deg[i]--; deg[j]--; fa[x] = x; } } };
int main(int c, char** a) { int N = atoi(a[1]); puts("0 1 1 0,0"); for (int n = 2; n <= N; n++) { vector<map<string, set<int>>> R(n);
#pragma omp parallel for schedule(dynamic)
    for (int f = 1; f < n; f++) { Run r; r.n = n; r.f = f; r.g = n - f; for (int i = 0; i < n; i++) r.fa[i] = i, r.deg[i] = 0; r.M = &R[f]; r.rec(0); }
    map<string, set<int>> M; for (auto& m : R) for (auto& x : m) M[x.first].insert(x.second.begin(), x.second.end());
    for (auto& x : M) { const string& w = x.first; int A = 0, B = 0; for (size_t i = 0; i < w.size(); i++) { (i % 2 ? B : A)++; if (w[i] == '1') (i % 2 ? A : B)++; } int L = w.size() % 2 ? A : B; printf("%s %d %d", w.c_str(), A, L); for (int q : x.second) printf(" %d,%d", q / 64, q % 64); puts(""); } fflush(stdout); fprintf(stderr, "n %d words %zu\n", n, M.size()); } }
