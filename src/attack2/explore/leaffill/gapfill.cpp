// One-gap move with leaf filler (C++ version of gapfill.py).  For every graceful labelling of every tree with m edges
// and every vertex u: open a gap of w = a + 2b cells at p and hang a leaves and b two-edge legs at u in the gap.
// For each rooted tree (T,u): does (a,b) work from SOME labelling?   usage: gapfill mmin mmax
#include <bits/stdc++.h>
using namespace std;
int m; vector<pair<int,int>> E; int comp[32];
const int NP = 6; int PA[NP] = {0, 1, 2, 0, 1, 2}, PB[NP] = {1, 1, 1, 2, 2, 2};
unordered_map<string, int> ok;   // rooted code -> bitmask of working pairs
vector<int> adj[32];
string enc(int v, int par) { vector<string> c; for (int w : adj[v]) if (w != par) c.push_back(enc(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
int U, cells[16], W; 
bool rec(int usedmask, unsigned long long fre, int a, int b) {   // usedmask over gap cells
    int i = 0; while (i < W && (usedmask >> i & 1)) i++;
    if (i == W) return true;
    int c = cells[i], d = abs(c - U);
    if (a && (fre >> d & 1) && rec(usedmask | 1 << i, fre & ~(1ULL << d), a - 1, b)) return true;
    if (b) for (int j = i + 1; j < W; j++) if (!(usedmask >> j & 1)) { int c2 = cells[j], e = c2 - c; if (!(fre >> e & 1)) continue;
        for (int t = 0; t < 2; t++) { int f = t ? c2 : c, d1 = abs(f - U); if (d1 != e && (fre >> d1 & 1) && rec(usedmask | 1 << i | 1 << j, fre & ~(1ULL << d1) & ~(1ULL << e), a, b - 1)) return true; } }
    return false;
}
bool works(int u, int p, int a, int b) {
    W = a + 2 * b; int M = m + W; unsigned long long used = 0;
    for (auto &e : E) { int x = e.first >= p ? e.first + W : e.first, y = e.second >= p ? e.second + W : e.second, d = abs(x - y); if (used >> d & 1) return false; used |= 1ULL << d; }
    unsigned long long fre = ((1ULL << (M + 1)) - 2) & ~used; U = u >= p ? u + W : u; for (int i = 0; i < W; i++) cells[i] = p + i;
    return rec(0, fre, a, b);
}
void leaf() {
    for (int v = 0; v <= m; v++) adj[v].clear();
    for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
    for (int u = 0; u <= m; u++) { int &s = ok[enc(u, -1)];
        for (int q = 0; q < NP; q++) if (!(s >> q & 1)) for (int p = 0; p <= m + 1; p++) if (works(u, p, PA[q], PB[q])) { s |= 1 << q; break; } }
}
void gen(int l) {
    if (l == 0) { leaf(); return; }
    for (int x = 0; x + l <= m; x++) { int y = x + l; if (comp[x] == comp[y]) continue;
        int save[32]; memcpy(save, comp, sizeof comp); int cy = comp[y], cx = comp[x]; for (int i = 0; i <= m; i++) if (comp[i] == cy) comp[i] = cx;
        E.push_back({x, y}); gen(l - 1); E.pop_back(); memcpy(comp, save, sizeof comp); }
}
int main(int argc, char **argv) {
    for (m = atoi(argv[1]); m <= atoi(argv[2]); m++) { ok.clear(); for (int i = 0; i <= m; i++) comp[i] = i; gen(m);
        printf("m=%d (%d vertices): rooted trees %zu; fail counts", m, m + 1, ok.size());
        for (int q = 0; q < NP; q++) { int f = 0; for (auto &kv : ok) if (!(kv.second >> q & 1)) f++; printf("  a=%d,b=%d:%d", PA[q], PB[q], f); } printf("\n"); fflush(stdout); }
}
