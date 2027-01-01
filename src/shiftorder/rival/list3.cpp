// list3.cpp: all graceful labellings, as sets of arcs, of the path (kind 0) and of every three-legged tree (kind 1); longest arc first.
// ./list3 n  prints one line each: a b c  s(n-1) ... s(1)   a<=b<=c leg lengths (0 0 n-1 for the path), s(l) = left end of the arc of length l.
// Each set of arcs once.  N(path) = 2 * lines; N(tree) = lines * symmetries of the legs.   Build: g++ -O2 -std=c++17 -o list3 list3.cpp
#include <bits/stdc++.h>
using namespace std;
int n, s[32], dg[32], M[32], comp[32], b3 = -1;
void out() {
    int leg[3] = {0, 0, n - 1}; vector<vector<int>> g(n); for (int l = 1; l < n; l++) { g[s[l]].push_back(s[l] + l); g[s[l] + l].push_back(s[l]); }
    if (b3 >= 0) { for (int i = 0; i < 3; i++) { int p = b3, v = g[b3][i], k = 1; while (g[v].size() == 2) { int w = g[v][0] == p ? g[v][1] : g[v][0]; p = v; v = w; k++; } leg[i] = k; } sort(leg, leg + 3); }
    printf("%d %d %d", leg[0], leg[1], leg[2]); for (int l = n - 1; l; l--) printf(" %d", s[l]); puts("");
}
bool room(int d) {  // lengths d..1 still to come; r = free ends left, branch node may be any one number if not used yet
    for (int t = 0; t <= d; t++) { int S = 0, need = 0, ex = 0; for (int i = 0; i < n; i++) if (M[i] > t) { S += max(0, 2 - dg[i]) * (M[i] - t); if (b3 < 0 && dg[i] <= 2) ex = max(ex, M[i] - t); }
        for (int l = t + 1; l <= d; l++) need += 2 * (l - t); if (S + ex < need) return false; }
    return true;
}
void rec(int d) {
    if (!d) { out(); return; }
    if (!room(d)) return;
    for (int x = 0; x + d < n; x++) { int y = x + d; if (comp[x] == comp[y] || dg[x] == 3 || dg[y] == 3) continue;
        int h = (dg[x] == 2) + (dg[y] == 2); if (h == 2 || (h && b3 >= 0)) continue;
        int o = b3, cy = comp[y], cx = comp[x]; if (h) b3 = dg[x] == 2 ? x : y; unsigned ch = 0; for (int i = 0; i < n; i++) if (comp[i] == cy) comp[i] = cx, ch |= 1u << i;
        dg[x]++; dg[y]++; s[d] = x; rec(d - 1); dg[x]--; dg[y]--; for (int i = 0; i < n; i++) if (ch >> i & 1) comp[i] = cy; b3 = o; }
}
int main(int, char** a) { n = atoi(a[1]); for (int i = 0; i < n; i++) comp[i] = i, M[i] = abs(2 * i - n + 1); rec(n - 1); }
