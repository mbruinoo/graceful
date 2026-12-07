// Exhaustive search for SPIRAL deals of the spider (L,2,1), for every L in [L0,L1].
// (Spiral deal: long leg alternates; equivalently it is the zigzag of the labels
// not used by the short legs.)
//
// Method.  Holes a (leaf), b, c (2-leg 0->b->c), e = |c-b| < b.  By the Spiral
// Lemma the deal is valid iff the shadows of a,b,c are {a,b,e}.  Exact shadow
// formulas (proved in REPORT.md, "bounded defect"):
//   low hole  h : shadow = m - 2h + delta, delta = 1 + #(holes<h) - #(holes>f(h)) in [-1,3]
//   high hole h : shadow = 2h - m + delta, delta = #(holes>h) - #(holes<f(h))    in [-2,2]
//   core hole h : 2h - m = kappa with kappa in [-6,18], shadow in {1,2,3}.
// So every spiral deal solves one of the linear systems
//   row(hole i): side L:  -2h_i + m + delta_i = len_{pi(i)}
//                side H:   2h_i - m + delta_i = len_{pi(i)}
//                side C:   2h_i - m = kappa_i
// with len_a = a, len_b = b, len_e = eps*(c-b).  We enumerate every side pattern,
// matching pi, sign eps and every defect vector, solve (Cramer, exact integers),
// and test each integral candidate with an exact O(1) shadow computation.
// Singular systems are reported (none occur).
//
// Usage: spiral21 L0 L1 [print]   -> per L: count of spiral deals (and the deals if print)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <set>
#include <array>
#include <algorithm>
using namespace std;
typedef long long ll;

// exact shadows for holes H (3 distinct labels in 1..m); returns false if a hole
// is not in range.  side: 0 low, 1 high, 2 core.
static int m_;
static ll xAt(ll i, const array<ll,3>& hs) { // i-th element (0-based) of X = [0,m] \ hs (hs sorted)
    ll x = i;
    for (int t = 0; t < 3; t++) if (hs[t] <= x) x++;
    return x;
}
static ll cntBelow(ll t, const array<ll,3>& hs) { // #X elements < t
    ll c = t; for (int k = 0; k < 3; k++) if (hs[k] < t) c--; return c;
}
static ll cntAbove(ll t, const array<ll,3>& hs, ll m) { // #X elements > t
    ll c = m - t; for (int k = 0; k < 3; k++) if (hs[k] > t) c--; return c;
}
static bool shadowsOf(ll m, ll a, ll b, ll c, ll sh[3]) {
    array<ll,3> hs = {a, b, c}; sort(hs.begin(), hs.end());
    ll sizeX = m + 1 - 3, N = sizeX - 1, nlo = (N + 2) / 2, nhi = sizeX - nlo;
    ll maxLo = xAt(nlo - 1, hs), minHi = xAt(nlo, hs);
    ll H[3] = {a, b, c};
    for (int i = 0; i < 3; i++) {
        ll h = H[i];
        if (h < maxLo) {
            ll j = cntBelow(h, hs);            // Lo elements below h (all of X below h)
            // j-th largest of Hi = element index sizeX - j
            if (j < 1 || j > nhi) return false;
            ll f = xAt(sizeX - j, hs);
            sh[i] = f - h;
        } else if (h > minHi) {
            ll j = cntAbove(h, hs, m);
            ll f = xAt(j, hs);
            sh[i] = h - f;
        } else sh[i] = h - maxLo;
    }
    return true;
}
static bool isDeal(ll m, ll a, ll b, ll c) {
    if (a < 1 || b < 1 || c < 1 || a > m || b > m || c > m) return false;
    if (a == b || a == c || b == c) return false;
    ll e = llabs(c - b);
    if (!(e < b)) return false;
    ll sh[3];
    if (!shadowsOf(m, a, b, c, sh)) return false;
    ll L1[3] = {a, b, e}; sort(L1, L1 + 3); sort(sh, sh + 3);
    if (L1[0] == L1[1] || L1[1] == L1[2]) return false;
    return L1[0] == sh[0] && L1[1] == sh[1] && L1[2] == sh[2];
}
// independent O(m) check by walking the spiral
static bool walkCheck(ll m, ll a, ll b, ll c) {
    vector<char> hole(m + 1, 0); hole[a] = hole[b] = hole[c] = 1;
    vector<ll> X; for (ll x = 0; x <= m; x++) if (!hole[x]) X.push_back(x);
    vector<char> usedLen(m + 1, 0);
    ll e = llabs(c - b);
    usedLen[a] = 1; if (usedLen[b]) return false; usedLen[b] = 1; if (usedLen[e]) return false; usedLen[e] = 1;
    size_t i = 1, j = X.size() - 1; ll pos = 0, prev = m + 1; bool up = true;
    while (i <= j) {
        ll nx = up ? X[j--] : X[i++];
        ll d = llabs(nx - pos);
        if (d >= prev || usedLen[d]) return false;
        usedLen[d] = 1; prev = d; pos = nx; up = !up;
    }
    return true;
}

struct Sys { int side[3], perm[3], eps; ll A[3][3]; ll det; ll adj[3][3]; };

int main(int argc, char** argv) {
    int L0 = atoi(argv[1]), L1 = atoi(argv[2]);
    bool print = argc > 3;
    // build systems
    vector<Sys> sys; int nsing = 0;
    int perms[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    for (int s0 = 0; s0 < 3; s0++) for (int s1 = 0; s1 < 3; s1++) for (int s2 = 0; s2 < 3; s2++)
    for (int p = 0; p < 6; p++) for (int eps = -1; eps <= 1; eps += 2) {
        Sys S; S.side[0] = s0; S.side[1] = s1; S.side[2] = s2; S.eps = eps;
        for (int i = 0; i < 3; i++) S.perm[i] = perms[p][i];
        ll lenrow[3][3] = {{1,0,0},{0,1,0},{0,-eps,eps}};
        for (int i = 0; i < 3; i++) {
            for (int k = 0; k < 3; k++) S.A[i][k] = 0;
            int sd = S.side[i];
            if (sd == 0) { S.A[i][i] = -2; for (int k = 0; k < 3; k++) S.A[i][k] -= lenrow[S.perm[i]][k]; }
            else if (sd == 1) { S.A[i][i] = 2; for (int k = 0; k < 3; k++) S.A[i][k] -= lenrow[S.perm[i]][k]; }
            else { S.A[i][i] = 2; }
        }
        ll (*A)[3] = S.A;
        S.det = A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0]) + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]);
        if (S.det == 0) { nsing++; fprintf(stderr, "singular system sides %d%d%d perm %d eps %d\n", s0,s1,s2,p,eps); continue; }
        for (int r = 0; r < 3; r++) for (int c = 0; c < 3; c++) {
            int r1 = (c+1)%3, r2 = (c+2)%3, c1 = (r+1)%3, c2 = (r+2)%3;
            S.adj[r][c] = A[r1][c1]*A[r2][c2] - A[r1][c2]*A[r2][c1];
        }
        sys.push_back(S);
    }
    fprintf(stderr, "%zu systems, %d singular\n", sys.size(), nsing);
    for (int L = L0; L <= L1; L++) {
        ll m = L + 3;
        set<array<ll,3>> found;
        for (auto& S : sys) {
            int lo[3], hi[3];
            for (int i = 0; i < 3; i++) {
                if (S.side[i] == 2) { lo[i] = -6; hi[i] = 18; } else { lo[i] = -3; hi[i] = 3; }
            }
            for (int d0 = lo[0]; d0 <= hi[0]; d0++) for (int d1 = lo[1]; d1 <= hi[1]; d1++) for (int d2 = lo[2]; d2 <= hi[2]; d2++) {
                int dd[3] = {d0, d1, d2};
                ll r[3];
                for (int i = 0; i < 3; i++) {
                    int sd = S.side[i];
                    if (sd == 0) r[i] = -m - dd[i];       // -2h - len = -m - delta
                    else if (sd == 1) r[i] = m - dd[i];   // 2h - len = m - delta
                    else r[i] = m + dd[i];                // 2h = m + kappa
                }
                ll v[3]; bool ok = true;
                for (int k = 0; k < 3; k++) {
                    ll num = S.adj[k][0]*r[0] + S.adj[k][1]*r[1] + S.adj[k][2]*r[2];
                    if (num % S.det) { ok = false; break; }
                    v[k] = num / S.det;
                }
                if (!ok) continue;
                if (isDeal(m, v[0], v[1], v[2])) found.insert({v[0], v[1], v[2]});
            }
        }
        for (auto& t : found) if (!walkCheck(m, t[0], t[1], t[2])) { printf("WALKCHECK FAIL %d %lld %lld %lld\n", L, t[0], t[1], t[2]); }
        printf("# %d %lld %zu\n", L, m, found.size());
        if (print) for (auto& t : found) printf("%d %lld | | %lld %lld | %lld\n", L, m, t[1], t[2], t[0]);
        fflush(stdout);
    }
}
