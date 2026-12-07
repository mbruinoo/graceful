// Past 16 vertices: additions only (leaf by one cell, leg of length 2 by two cells), keeping at most B labellings
// per unlabelled tree (first found).  If every tree is reached this way, every tree is reachable (a sufficient test;
// a miss with small B is not a proof of unreachability).   usage: beam B MAXV [leafonly]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U; typedef unsigned __int128 K;
struct St { int n; signed char a[26], b[26]; };
static inline U mix(U x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
K enc(const St &s) { K x = 0, y = 0; for (int d = 1; d <= s.n; d++) { x = x * 32 + s.a[d]; y = y * 32 + (s.n - s.b[d]); } return min(x, y); }
St dec(K x, int n) { St s; s.n = n; for (int d = n; d >= 1; d--) { s.a[d] = (int)(x % 32); s.b[d] = s.a[d] + d; x /= 32; } return s; }
int adjn[26], adj[26][26];
U rh(int v, int p) { U c[26]; int k = 0; for (int i = 0; i < adjn[v]; i++) if (adj[v][i] != p) c[k++] = rh(adj[v][i], v); sort(c, c + k); U h = 0x9e3779b97f4a7c15ULL + k; for (int i = 0; i < k; i++) h = mix(h * 31 + c[i]); return mix(h); }
U canonAdj(int N);
U canon(const St &s) {
    int N = s.n + 1; for (int i = 0; i < N; i++) adjn[i] = 0;
    for (int d = 1; d <= s.n; d++) { adj[s.a[d]][adjn[s.a[d]]++] = s.b[d]; adj[s.b[d]][adjn[s.b[d]]++] = s.a[d]; }
    return canonAdj(N);
}
U canonAdj(int N) {
    int deg[26], lv[26], nl = 0, left = N; for (int i = 0; i < N; i++) { deg[i] = adjn[i]; if (deg[i] <= 1) lv[nl++] = i; }
    while (left > 2) { int nx[26], m = 0; left -= nl; for (int i = 0; i < nl; i++) for (int j = 0; j < adjn[lv[i]]; j++) { int w = adj[lv[i]][j]; if (--deg[w] == 1) nx[m++] = w; } nl = m; memcpy(lv, nx, sizeof(int) * m); }
    if (nl == 1) return rh(lv[0], -1);
    U x = rh(lv[0], lv[1]), y = rh(lv[1], lv[0]); if (x > y) swap(x, y); return mix(x * 1000003 + y);
}
int B, MAXV; bool LEAFONLY; bool RESTRICT = false; bool LEG3 = false; unordered_set<U> allowed;
vector<unordered_map<U, vector<K>>> lev(27);
void push(const St &t) { U c = canon(t); if (RESTRICT && !allowed.count(c)) return; auto &v = lev[t.n][c]; if ((int)v.size() >= B) return; K k = enc(t); if (B >= 1000000) { static unordered_set<U> big; U h = mix((U)k) ^ mix((U)(k >> 64) + t.n * 0x9e37ULL); if (!big.insert(h).second) return; v.push_back(k); return; } for (K x : v) if (x == k) return; v.push_back(k); }
void expand(const St &s) {
    int n = s.n;
    if (n + 2 <= MAXV) for (int p = 0; p <= n + 1; p++) {
        St t; t.n = n + 1; U D = 0; bool ok = true;
        for (int d = 1; d <= n; d++) { int a = s.a[d] + (s.a[d] >= p), b = s.b[d] + (s.b[d] >= p); int L = b - a; if (D >> L & 1) { ok = false; break; } D |= 1ULL << L; t.a[L] = a; t.b[L] = b; }
        if (!ok) continue;
        int r = 0; for (int L = 1; L <= n + 1; L++) if (!(D >> L & 1)) r = L;
        for (int x : {p - r, p + r}) if (x >= 0 && x <= n + 1) { t.a[r] = min(x, p); t.b[r] = max(x, p); push(t); }
    }
    if (!LEAFONLY && n + 3 <= MAXV) { int M = n + 2;
        for (int p = 0; p <= M; p++) for (int q = p + 1; q <= M; q++) {
            St t; t.n = M; U D = 0; bool ok = true; int g = q - p;
            for (int d = 1; d <= n; d++) { int a = s.a[d]; if (a >= p) a++; if (a >= q) a++; int b = s.b[d]; if (b >= p) b++; if (b >= q) b++; int L = b - a; if (L == g || (D >> L & 1)) { ok = false; break; } D |= 1ULL << L; t.a[L] = a; t.b[L] = b; }
            if (!ok) continue;
            int r = 0; for (int L = 1; L <= M; L++) if (!(D >> L & 1) && L != g) r = L;
            t.a[g] = p; t.b[g] = q;
            for (int near : {p, q}) for (int x : {near - r, near + r}) if (x >= 0 && x <= M && x != p && x != q) { t.a[r] = min(x, near); t.b[r] = max(x, near); push(t); }
        }
    }
    if (LEG3 && n + 4 <= MAXV) { int M = n + 3;
        for (int p = 0; p <= M; p++) for (int q = p + 1; q <= M; q++) for (int r3 = q + 1; r3 <= M; r3++) {
            St t; t.n = M; U D = 0; bool ok = true;
            for (int d = 1; d <= n; d++) { int a = s.a[d]; if (a >= p) a++; if (a >= q) a++; if (a >= r3) a++; int b = s.b[d]; if (b >= p) b++; if (b >= q) b++; if (b >= r3) b++; int L = b - a; if (D >> L & 1) { ok = false; break; } D |= 1ULL << L; t.a[L] = a; t.b[L] = b; }
            if (!ok) continue;
            int c[3] = {p, q, r3}; int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
            for (auto &pm : perm) { int c1 = c[pm[0]], c2 = c[pm[1]], c3 = c[pm[2]]; int l2 = abs(c1 - c2), l3 = abs(c2 - c3);
                if (l2 == l3 || (D >> l2 & 1) || (D >> l3 & 1)) continue;
                int r = 0; for (int L = 1; L <= M; L++) if (!(D >> L & 1) && L != l2 && L != l3) r = L;
                for (int x : {c1 - r, c1 + r}) if (x >= 0 && x <= M && x != p && x != q && x != r3) {
                    St u = t; u.a[l2] = min(c1, c2); u.b[l2] = max(c1, c2); u.a[l3] = min(c2, c3); u.b[l3] = max(c2, c3); u.a[r] = min(x, c1); u.b[r] = max(x, c1); push(u); } }
        }
    }
}
int main(int argc, char **argv) {
    B = atoi(argv[1]); MAXV = atoi(argv[2]); LEAFONLY = argc > 3 && argv[3][0] == 'x';
    static const long long TOT[27] = {0,0,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629,123867,317955,823065,2144505,5623756,14828074,39299897};
    LEG3 = getenv("LEG3") != 0;
    if (getenv("TARGET")) {   // restrict to the prunings of one target tree (remove leaves repeatedly): exact when B is huge
        RESTRICT = true; istringstream is(getenv("TARGET")); vector<pair<int,int>> E; int a, b, N = 0; while (is >> a >> b) { E.push_back({a, b}); N = max(N, max(a, b) + 1); }
        set<unsigned> seen; vector<unsigned> q = {(1u << N) - 1}; seen.insert(q[0]);
        for (size_t i = 0; i < q.size(); i++) { unsigned M = q[i]; int id[26], n = 0; for (int v = 0; v < N; v++) if (M >> v & 1) id[v] = n++;
            for (int v = 0; v < n; v++) adjn[v] = 0; int dg[26] = {0};
            for (auto &e : E) if ((M >> e.first & 1) && (M >> e.second & 1)) { int x = id[e.first], y = id[e.second]; adj[x][adjn[x]++] = y; adj[y][adjn[y]++] = x; dg[e.first]++; dg[e.second]++; }
            if (n >= 2) allowed.insert(canonAdj(n));
            if (n > 2) for (int v = 0; v < N; v++) if ((M >> v & 1) && dg[v] == 1) { unsigned M2 = M & ~(1u << v); if (seen.insert(M2).second) q.push_back(M2); } }
        fprintf(stderr, "target: %d vertices, %zu subtrees, %zu shapes allowed\n", N, q.size(), allowed.size());
    }
    St s; s.n = 1; s.a[1] = 0; s.b[1] = 1; push(s);
    for (int n = 1; n + 1 <= MAXV; n++) {
        if (RESTRICT) { size_t st = 0; for (auto &kv : lev[n]) st += kv.second.size(); printf("%2d vertices: shapes reached %zu, labellings %zu\n", n + 1, lev[n].size(), st); }
        else printf("%2d vertices: trees reached %9zu of %lld%s\n", n + 1, lev[n].size(), TOT[n + 1], (long long)lev[n].size() == TOT[n + 1] ? "" : "   <-- not all"); fflush(stdout);
        if (argc > 4 && atoi(argv[4]) == n + 1) { FILE *f = fopen(argv[5], "w"); for (auto &kv : lev[n]) { St t = dec(kv.second[0], n); for (int d = 1; d <= n; d++) fprintf(f, "%d %d ", t.a[d], t.b[d]); fprintf(f, "\n"); } fclose(f); }
        for (auto &kv : lev[n]) for (K k : kv.second) expand(dec(k, n));
        if (n >= 2) { unordered_map<U, vector<K>>().swap(lev[n - 1]); }
    }
}
