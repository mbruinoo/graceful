// Up-and-down search for a general target tree.  States: graceful labellings of prunings of UNIVERSE (default: the
// target).  Moves: add or remove a pendant path of 1..PMAX vertices (cells opened / closed anywhere).  Exact BFS.
// usage: TARGET="a b a b ..." [UNIVERSE="..."] treeud PMAX [REMOVE=1|0] [state limit]   ->  YES / NO / LIMIT
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U; typedef unsigned __int128 K;
struct St { int n; signed char a[34], b[34]; };
static inline U mix(U x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
K enc(const St &s) { K x = 0, y = 0; for (int d = 1; d <= s.n; d++) { x = x * (s.n - d + 1) + s.a[d]; y = y * (s.n - d + 1) + (s.n - s.b[d]); } return min(x, y); }   // mixed radix: fits 128 bits up to 33 edges
St dec(K x, int n) { St s; s.n = n; for (int d = n; d >= 1; d--) { s.a[d] = (int)(x % 32); s.b[d] = s.a[d] + d; x /= 32; } return s; }
int adjn[34], adj[34][34];
U rh(int v, int p) { U c[34]; int k = 0; for (int i = 0; i < adjn[v]; i++) if (adj[v][i] != p) c[k++] = rh(adj[v][i], v); sort(c, c + k); U h = 0x9e3779b97f4a7c15ULL + k; for (int i = 0; i < k; i++) h = mix(h * 31 + c[i]); return mix(h); }
U canonAdj(int N);
U canon(const St &s) {
    int N = s.n + 1; for (int i = 0; i < N; i++) adjn[i] = 0;
    for (int d = 1; d <= s.n; d++) { adj[s.a[d]][adjn[s.a[d]]++] = s.b[d]; adj[s.b[d]][adjn[s.b[d]]++] = s.a[d]; }
    return canonAdj(N);
}
U canonAdj(int N) {
    int deg[34], lv[34], nl = 0, left = N; for (int i = 0; i < N; i++) { deg[i] = adjn[i]; if (deg[i] <= 1) lv[nl++] = i; }
    while (left > 2) { int nx[34], m = 0; left -= nl; for (int i = 0; i < nl; i++) for (int j = 0; j < adjn[lv[i]]; j++) { int w = adj[lv[i]][j]; if (--deg[w] == 1) nx[m++] = w; } nl = m; memcpy(lv, nx, sizeof(int) * m); }
    if (nl == 1) return rh(lv[0], -1);
    U x = rh(lv[0], lv[1]), y = rh(lv[1], lv[0]); if (x > y) swap(x, y); return mix(x * 1000003 + y);
}
int MAXV; bool LEAFONLY, LEG3; unordered_set<U> allowed; vector<St> outv;
void push(const St &t) { if (allowed.count(canon(t))) outv.push_back(t); }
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

void removals(const St &s, int pmax) {
    int n = s.n, N = n + 1, deg[34] = {0}, nb[34][34];
    for (int d = 1; d <= n; d++) { nb[s.a[d]][deg[s.a[d]]++] = s.b[d]; nb[s.b[d]][deg[s.b[d]]++] = s.a[d]; }
    for (int v = 0; v < N; v++) if (deg[v] == 1) {
        int del[4], k = 0, prev = v, cur = nb[v][0]; del[k++] = v;
        for (int len = 1; len <= pmax; len++) {
            if (len > 1) { if (deg[cur] != 2) break; del[k++] = cur; int nx = nb[cur][0] == prev ? nb[cur][1] : nb[cur][0]; prev = cur; cur = nx; }
            if (n - len < 1) break;
            int mp[34], lab = 0; for (int x = 0; x < N; x++) { bool g = false; for (int i = 0; i < k; i++) if (del[i] == x) g = true; mp[x] = g ? -1 : lab++; }
            St t; t.n = n - len; U D = 0; bool ok = true;
            for (int d = 1; d <= n && ok; d++) { int a = mp[s.a[d]], b = mp[s.b[d]]; if (a < 0 || b < 0) continue; int L = b - a; if (D >> L & 1) ok = false; D |= 1ULL << L; t.a[L] = a; t.b[L] = b; }
            if (ok) push(t);
        }
    }
}
// same-size move: one bracket jumps along its rail to any other position (tree kept, shape still allowed)
void jumps(const St &s) {
    int n = s.n, N = n + 1;
    for (int d = 1; d <= n; d++) for (int a = 0; a + d <= n; a++) if (a != s.a[d]) {
        St t = s; t.a[d] = a; t.b[d] = a + d; int p[34]; for (int i = 0; i < N; i++) p[i] = i; bool ok = true;
        for (int e = 1; e <= n && ok; e++) { int x = t.a[e], y = t.b[e]; while (p[x] != x) x = p[x]; while (p[y] != y) y = p[y]; if (x == y) ok = false; else p[x] = y; }
        if (ok) push(t);
    }
}
vector<pair<int,int>> readE(const char *s, int &N) { istringstream is(s); vector<pair<int,int>> E; int a, b; N = 0; while (is >> a >> b) { E.push_back({a, b}); N = max(N, max(a, b) + 1); } return E; }
U shapeOf(vector<pair<int,int>> &E, int N) { for (int v = 0; v < N; v++) adjn[v] = 0; for (auto &e : E) { adj[e.first][adjn[e.first]++] = e.second; adj[e.second][adjn[e.second]++] = e.first; } return canonAdj(N); }
int main(int argc, char **argv) {
    int pmax = atoi(argv[1]); bool rem = argc > 2 ? atoi(argv[2]) : 1; long long LIMIT = argc > 3 ? atoll(argv[3]) : 20000000;
    LEAFONLY = pmax < 2; LEG3 = pmax >= 3;
    int TN, N; auto TE = readE(getenv("TARGET"), TN); U tshape = shapeOf(TE, TN);
    auto E = readE(getenv("UNIVERSE") ? getenv("UNIVERSE") : getenv("TARGET"), N); MAXV = N;
    { set<unsigned> seen; vector<unsigned> q = {(1u << N) - 1}; seen.insert(q[0]);
      for (size_t i = 0; i < q.size(); i++) { unsigned M = q[i]; int id[34], n = 0; for (int v = 0; v < N; v++) if (M >> v & 1) id[v] = n++;
        for (int v = 0; v < n; v++) adjn[v] = 0; int dg[34] = {0};
        for (auto &e : E) if ((M >> e.first & 1) && (M >> e.second & 1)) { int x = id[e.first], y = id[e.second]; adj[x][adjn[x]++] = y; adj[y][adjn[y]++] = x; dg[e.first]++; dg[e.second]++; }
        if (n >= 2) allowed.insert(canonAdj(n));
        if (n > 2) for (int v = 0; v < N; v++) if ((M >> v & 1) && dg[v] == 1) { unsigned M2 = M & ~(1u << v); if (seen.insert(M2).second) q.push_back(M2); } } }
    struct KH { size_t operator()(const pair<K,int> &p) const { return mix((U)p.first) ^ mix((U)(p.first >> 64) + p.second * 0x9e37ULL); } };
    unordered_set<pair<K,int>, KH> seen; deque<St> q; St s; s.n = 1; s.a[1] = 0; s.b[1] = 1; q.push_back(s); seen.insert({enc(s), 1});
    long long cnt = 0; bool found = false, lim = false; St hit;
    while (!q.empty() && !found) { St c = q.front(); q.pop_front(); if (++cnt > LIMIT) { lim = true; break; }
        outv.clear(); expand(c); if (rem) removals(c, pmax); if (getenv("JUMP")) jumps(c);
        vector<St> nbv = outv;
        for (auto &t : nbv) { if (!seen.insert({enc(t), t.n}).second) continue; if (t.n == TN - 1 && canon(t) == tshape) { found = true; hit = t; break; } q.push_back(t); } }
    printf("%d vertices, pieces<=%d, removals %s, jumps %s: %s  (states %lld)", TN, pmax, rem ? "on" : "off", getenv("JUMP") ? "on" : "off", found ? "YES" : (lim ? "LIMIT" : "NO"), cnt);
    if (found) { printf("  labelling:"); for (int d = 1; d <= hit.n; d++) printf(" %d-%d", hit.a[d], hit.b[d]); } printf("\n");
}
