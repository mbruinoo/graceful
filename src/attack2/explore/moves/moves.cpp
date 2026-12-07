// Moves graph on gracefully labelled trees (placements).  State: tree on labels 0..n with edge lengths 1..n once.
// Moves (MODE bits): 1 add a leaf by opening one cell; 2 remove a leaf and close its cell;
//                    4 add a leg of length 2 at any vertex by opening two cells (anywhere); 8 remove a pendant leg of length 2, closing its two cells.
// A move is legal iff the result is again a graceful labelling.  Start: the single edge.  CAP = largest number of vertices allowed.
// Output: per number of vertices, states reached (up to mirror) and unlabelled trees reached.
// usage: moves MODE CAP
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
int MODE, CAP;
struct St { int n; int a[16], b[16]; };              // edge of length d joins a[d] < b[d] = a[d] + d
U enc(const St &s) { U x = 0, y = 0; for (int d = 1; d <= s.n; d++) { x = x * 16 + s.a[d]; y = y * 16 + (s.n - s.b[d]); } return (U)s.n << 60 | min(x, y); }
St dec(U c) { St s; s.n = c >> 60; U x = c & ((1ULL << 60) - 1); for (int d = s.n; d >= 1; d--) { s.a[d] = x % 16; s.b[d] = s.a[d] + d; x /= 16; } return s; }
string canon(const St &s) {
    int N = s.n + 1; vector<vector<int>> adj(N);
    for (int d = 1; d <= s.n; d++) { adj[s.a[d]].push_back(s.b[d]); adj[s.b[d]].push_back(s.a[d]); }
    vector<int> deg(N), lv; int left = N; for (int i = 0; i < N; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) lv.push_back(i); }
    while (left > 2) { vector<int> nx; left -= lv.size(); for (int v : lv) for (int w : adj[v]) if (--deg[w] == 1) nx.push_back(w); lv = nx; }
    function<string(int,int)> f = [&](int v, int p) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(f(w, v)); sort(c.begin(), c.end()); string r = "("; for (auto &x : c) r += x; return r + ")"; };
    if (lv.size() == 1) return f(lv[0], -1);
    string x = f(lv[0], lv[1]), y = f(lv[1], lv[0]); if (x > y) swap(x, y); return x + y;
}
unordered_set<U> seen; deque<U> q; vector<set<string>> classes(17); vector<long long> cnt(17, 0);
void push(const St &t) { U c = enc(t); if (seen.insert(c).second) { q.push_back(c); cnt[t.n + 1]++; classes[t.n + 1].insert(canon(t)); } }
// build from old state: remove up to two labels (cells) c1,c2 (or -1) with the edges flagged dead, or insert cells
void expand(const St &s) {
    int n = s.n;
    if ((MODE & 1) && n + 2 <= CAP) {
        for (int p = 0; p <= n + 1; p++) {
            St t; t.n = n + 1; U D = 0; bool ok = true; int a2[16], b2[16];
            for (int d = 1; d <= n && ok; d++) { int a = s.a[d] + (s.a[d] >= p), b = s.b[d] + (s.b[d] >= p); int L = b - a; if (D >> L & 1) ok = false; D |= 1ULL << L; a2[L] = a; b2[L] = b; }
            if (!ok) continue;
            int r = 0; for (int L = 1; L <= n + 1; L++) if (!(D >> L & 1)) r = L;
            for (int x : {p - r, p + r}) if (x >= 0 && x <= n + 1) { for (int L = 1; L <= n + 1; L++) if (L != r) { t.a[L] = a2[L]; t.b[L] = b2[L]; } t.a[r] = min(x, p); t.b[r] = max(x, p); push(t); }
        }
    }
    int deg[16] = {0}, nb[16], el[16];
    for (int d = 1; d <= n; d++) { deg[s.a[d]]++; deg[s.b[d]]++; }
    for (int d = 1; d <= n; d++) { if (deg[s.a[d]] == 1) { nb[s.a[d]] = s.b[d]; el[s.a[d]] = d; } if (deg[s.b[d]] == 1) { nb[s.b[d]] = s.a[d]; el[s.b[d]] = d; } }
    auto squeeze = [&](int c1, int c2, int e1, int e2) {       // remove cells c1 (and c2), edges e1 (and e2)
        St t; t.n = n - (c2 >= 0 ? 2 : 1); U D = 0;
        for (int d = 1; d <= n; d++) if (d != e1 && d != e2) {
            int a = s.a[d] - (s.a[d] > c1) - (c2 >= 0 && s.a[d] > c2), b = s.b[d] - (s.b[d] > c1) - (c2 >= 0 && s.b[d] > c2); int L = b - a;
            if (D >> L & 1) return; D |= 1ULL << L; t.a[L] = a; t.b[L] = b;
        }
        push(t);
    };
    if ((MODE & 2) && n >= 2) for (int v = 0; v <= n; v++) if (deg[v] == 1) squeeze(v, -1, el[v], -1);
    if ((MODE & 8) && n >= 3) for (int v = 0; v <= n; v++) if (deg[v] == 1 && deg[nb[v]] == 2) {
        int a = nb[v], e2 = -1; for (int d = 1; d <= n; d++) if (d != el[v] && (s.a[d] == a || s.b[d] == a)) e2 = d;
        squeeze(v, a, el[v], e2);
    }
    if ((MODE & 4) && n + 3 <= CAP) {
        int M = n + 2;
        for (int p = 0; p <= M; p++) for (int qq = p + 1; qq <= M; qq++) {
            U D = 0; bool ok = true; int a2[16], b2[16]; bool isold[17];
            for (int i = 0; i <= M; i++) isold[i] = (i != p && i != qq);
            auto mp = [&](int x) { int y = x; if (y >= p) y++; if (y >= qq) y++; return y; };
            for (int d = 1; d <= n && ok; d++) { int a = mp(s.a[d]), b = mp(s.b[d]); int L = b - a; if (D >> L & 1) ok = false; D |= 1ULL << L; a2[L] = a; b2[L] = b; }
            if (!ok) continue;
            int g = qq - p; if (D >> g & 1) continue;
            int r = 0; for (int L = 1; L <= M; L++) if (!(D >> L & 1) && L != g) r = L;
            for (int near : {p, qq}) for (int x : {near - r, near + r}) if (x >= 0 && x <= M && isold[x]) {
                St t; t.n = M; for (int L = 1; L <= M; L++) if (L != r && L != g) { t.a[L] = a2[L]; t.b[L] = b2[L]; }
                t.a[g] = p; t.b[g] = qq; t.a[r] = min(x, near); t.b[r] = max(x, near); push(t);
            }
        }
    }
}
int main(int argc, char **argv) {
    MODE = atoi(argv[1]); CAP = atoi(argv[2]);
    St s; s.n = 1; s.a[1] = 0; s.b[1] = 1; push(s);
    while (!q.empty()) { U c = q.front(); q.pop_front(); expand(dec(c)); }
    static const int TOT[17] = {0,0,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320};
    printf("mode %d cap %d\n", MODE, CAP);
    for (int N = 2; N <= CAP; N++) printf("  %2d vertices: labelled states %10lld   trees reached %5zu of %d\n", N, cnt[N], classes[N].size(), TOT[N]);
    if (argc > 3) { int N = atoi(argv[3]); for (auto &x : classes[N]) printf("%s\n", x.c_str()); }
}
