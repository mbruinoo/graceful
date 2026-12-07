// Exact test: can the spider S(a,b,c) be built from one edge by cell insertions (add a leaf: one new cell;
// add a two-edge leg: two new cells, anywhere), every intermediate tree graceful and a sub-spider of the target?
// States are labelled trees (sorted edge lists), identified with their mirror image.  No size limit from key width.
// usage: spiderbuild a b c [largest piece, default 2]     prints the number of labellings of the target reached.
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<int,int>> EL;
int A[3]; int PMAX = 2;
static string key(EL e, int n) {           // n = number of vertices, labels 0..n-1
    auto enc = [&](EL x) { for (auto &p : x) if (p.first > p.second) swap(p.first, p.second); sort(x.begin(), x.end());
        string s; for (auto &p : x) { s += (char)p.first; s += (char)p.second; } return s; };
    EL m = e; for (auto &p : m) { p.first = n - 1 - p.first; p.second = n - 1 - p.second; }
    string s1 = enc(e), s2 = enc(m); return min(s1, s2);
}
static bool fits(const EL &e, int n) {     // is the tree a sub-spider of S(A)?
    vector<vector<int>> adj(n); for (auto &p : e) { adj[p.first].push_back(p.second); adj[p.second].push_back(p.first); }
    int c = -1; for (int v = 0; v < n; v++) { if (adj[v].size() > 3) return false; if (adj[v].size() == 3) { if (c >= 0) return false; c = v; } }
    if (c < 0) return n - 1 <= A[1] + A[2];
    int L[3], i = 0; for (int w : adj[c]) { int len = 1, prev = c, cur = w; while (adj[cur].size() == 2) { int nx = adj[cur][0] == prev ? adj[cur][1] : adj[cur][0]; prev = cur; cur = nx; len++; } L[i++] = len; }
    sort(L, L + 3); return L[0] <= A[0] && L[1] <= A[1] && L[2] <= A[2];
}
int main(int argc, char **argv) {
    A[0] = atoi(argv[1]); A[1] = atoi(argv[2]); A[2] = atoi(argv[3]); sort(A, A + 3); PMAX = argc > 4 ? atoi(argv[4]) : 2;
    int N = A[0] + A[1] + A[2] + 1;
    vector<unordered_map<string, EL>> lev(N + 1);
    { EL e = {{0, 1}}; lev[2][key(e, 2)] = e; }
    for (int n = 2; n < N; n++) {
        for (auto &kv : lev[n]) { const EL &e = kv.second;
            for (int add = 1; add <= PMAX && n + add <= N; add++) {
                int M = n + add;                       // new vertex count; new labels 0..M-1
                vector<int> cells(add);
                // choose 'add' increasing new cells in 0..M-1
                function<void(int,int)> rec = [&](int i, int from) {
                    if (i < add) { for (int c = from; c < M; c++) { cells[i] = c; rec(i + 1, c + 1); } return; }
                    vector<int> mp(n); { int j = 0, lab = 0; for (int v = 0; v < n; v++) { while (j < add && cells[j] == lab) { j++; lab++; } mp[v] = lab++; } }
                    vector<char> used(M, 0); EL f; f.reserve(M - 1);
                    for (auto &p : e) { int x = mp[p.first], y = mp[p.second], d = abs(x - y); if (used[d]) return; used[d] = 1; f.push_back({x, y}); }
                    vector<int> perm = cells; sort(perm.begin(), perm.end());
                    do {   // path v - perm[0] - perm[1] - ...
                        bool ok = true; vector<int> ds; for (int j = 0; j + 1 < add && ok; j++) { int d = abs(perm[j] - perm[j + 1]); if (used[d] || find(ds.begin(), ds.end(), d) != ds.end()) ok = false; ds.push_back(d); }
                        if (!ok) continue;
                        int miss = -1, cnt = 0; for (int d = 1; d < M; d++) if (!used[d] && find(ds.begin(), ds.end(), d) == ds.end()) { miss = d; cnt++; }
                        if (cnt != 1) continue;
                        for (int sgn = -1; sgn <= 1; sgn += 2) { int vl = perm[0] + sgn * miss; if (vl < 0 || vl >= M) continue;
                            if (find(cells.begin(), cells.end(), vl) != cells.end()) continue;
                            EL g = f; g.push_back({vl, perm[0]}); for (int j = 0; j + 1 < add; j++) g.push_back({perm[j], perm[j + 1]});
                            if (!fits(g, M)) continue; string k = key(g, M); if (!lev[M].count(k)) lev[M][k] = g; }
                    } while (next_permutation(perm.begin(), perm.end()));
                };
                rec(0, 0);
            }
        }
    }
    printf("S(%d,%d,%d) n=%d reached labellings %zu  (states per level:", A[0], A[1], A[2], N, lev[N].size());
    for (int n = 2; n <= N; n++) printf(" %zu", lev[n].size()); printf(")\n");
}
