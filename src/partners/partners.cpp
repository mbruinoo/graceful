// partners.cpp: smallest k such that every graceful labelling f of T - y gets its own graceful labelling g of T
// at distance <= k (bipartite matching, Hall).
// stdin, one job per line: id n  u v (n-1 edges)  L y_1..y_L      (several leaves: pooled, each g used <= L times)
// argv[1] = metric: nodes   nodes of T-y where g differs from f^p (f with numbers >= p moved up by one), best p, or mirrored g
//                   strict  the same with p = g(y)
//                   conn    size of the smallest subtree holding all the differing nodes
//                   len     edges of T-y whose length under g differs from its length under f
// argv[2] = cap on stored partners per f and distance (default 64); "exact=0" if the cap could have mattered.
// out: id n metric k nearest N(T) left exact      (k = -1: more to match than capacity)
// Build: g++ -O3 -march=native -std=c++17 -o partners partners.cpp
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std;
typedef array<uint8_t,16> Lab;
static int n, m;
static vector<pair<int,int>> E;

// Symmetries fixing the removed leaf: with the tree rooted at r, isomorphic sibling subtrees may be swapped.
struct Rooted {
    vector<vector<int>> kid; vector<string> code; vector<int> prevTwin;   // prevTwin[v] = earlier sibling of the same shape
    int r;
    Rooted(int nn, const vector<pair<int,int>>& ed, int root) : kid(nn), code(nn), prevTwin(nn, -1), r(root) {
        vector<vector<int>> g(nn); for (auto& e : ed) { g[e.first].push_back(e.second); g[e.second].push_back(e.first); }
        function<void(int,int)> go = [&](int v, int p) {
            for (int u : g[v]) if (u != p) { go(u, v); kid[v].push_back(u); }
            stable_sort(kid[v].begin(), kid[v].end(), [&](int a, int b) { return code[a] < code[b]; });
            code[v] = "("; for (size_t i = 0; i < kid[v].size(); i++) { code[v] += code[kid[v][i]]; if (i && code[kid[v][i]] == code[kid[v][i-1]]) prevTwin[kid[v][i]] = kid[v][i-1]; }
            code[v] += ")";
        };
        go(r, -1);
    }
    void subtree(int v, vector<int>& out) const { out.push_back(v); for (int u : kid[v]) subtree(u, out); }
    Lab canon(const Lab& a) const {          // orbit representative: twin subtrees ordered by the value at their root
        Lab c = a;
        function<void(int)> go = [&](int v) {
            for (int u : kid[v]) go(u);
            for (size_t i = 0, j; i < kid[v].size(); i = j) {
                for (j = i + 1; j < kid[v].size() && code[kid[v][j]] == code[kid[v][i]]; j++) {}
                if (j - i < 2) continue;
                vector<pair<int, vector<uint8_t>>> t; vector<vector<int>> pos(j - i);
                for (size_t q = i; q < j; q++) { subtree(kid[v][q], pos[q - i]); vector<uint8_t> val; for (int x : pos[q - i]) val.push_back(c[x]); t.push_back({val[0], val}); }
                sort(t.begin(), t.end());
                for (size_t q = 0; q < t.size(); q++) for (size_t z = 0; z < pos[q].size(); z++) c[pos[q][z]] = t[q].second[z];
            }
        };
        go(r); return c;
    }
};
struct TooBig {};
static void labellings(int nn, const vector<pair<int,int>>& ed, vector<Lab>& out, const Rooted* H = nullptr, size_t cap = 8000000) {   // values 0..nn-1; with H, one per orbit
    vector<vector<int>> g(nn); for (auto& e : ed) { g[e.first].push_back(e.second); g[e.second].push_back(e.first); }
    int r = 0; for (int i = 0; i < nn; i++) if (g[i].size() > g[r].size()) r = i;
    if (H) r = H->r;
    vector<int> order{r}, par(nn, -1);
    for (size_t h = 0; h < order.size(); h++) for (int u : (H ? H->kid[order[h]] : g[order[h]])) if (u != par[order[h]]) { par[u] = order[h]; order.push_back(u); }
    Lab cur{}; out.clear();
    function<void(int,unsigned,unsigned)> rec = [&](int i, unsigned used, unsigned lens) {
        if (i == nn) { out.push_back(cur); if (out.size() > cap) throw TooBig(); return; }
        int v = order[i];
        for (unsigned fr = ~used & ((1u << nn) - 1); fr; fr &= fr - 1) {
            int x = __builtin_ctz(fr); unsigned bit = 0;
            if (i) { bit = 1u << abs(x - cur[par[v]]); if (lens & bit) continue; }
            if (H && H->prevTwin[v] >= 0 && x < cur[H->prevTwin[v]]) continue;
            cur[v] = x; rec(i + 1, used | 1u << x, lens | bit);
        }
        cur[v] = 0;
    };
    rec(0, 0, 0);
}
static inline __m128i load(const Lab& a) { return _mm_loadu_si128((const __m128i*)a.data()); }

int main(int argc, char** argv) {
    string metric = argc > 1 ? argv[1] : "nodes";
    int CAP = argc > 2 ? atoi(argv[2]) : 64;
    int id;
    while (cin >> id >> n) {
        E.assign(n - 1, {}); for (auto& e : E) cin >> e.first >> e.second;
        int L; cin >> L; vector<int> ys(L); for (int& y : ys) cin >> y;
        m = n - 1;
        vector<Lab> R; try { labellings(n, E, R); } catch (TooBig&) { printf("%d %d %s skip\n", id, n, metric.c_str()); fflush(stdout); continue; }
        // left side: all labellings of all T - y
        struct Side { vector<int> perm; vector<pair<int,int>> ed; vector<Lab> F; vector<uint8_t> hull; };
        vector<Side> S(L); size_t nleft = 0;
        for (int s = 0; s < L; s++) {
            int y = ys[s]; vector<int> inv(n);
            for (int i = 0; i < n; i++) if (i != y) { inv[i] = S[s].perm.size(); S[s].perm.push_back(i); }
            S[s].perm.push_back(y); inv[y] = m;
            for (auto& e : E) if (e.first != y && e.second != y) S[s].ed.push_back({inv[e.first], inv[e.second]});
            if (L == 1) {                     // quotient both sides by the symmetries that fix y
                int q = -1; for (auto& e : E) { if (e.first == y) q = inv[e.second]; if (e.second == y) q = inv[e.first]; }
                Rooted H(m, S[s].ed, q); labellings(m, S[s].ed, S[s].F, &H);
            } else labellings(m, S[s].ed, S[s].F);
            nleft += S[s].F.size();
            if (metric == "conn") {           // smallest subtree holding a node set
                vector<int> sub;              // all connected node sets of T - y
                vector<uint8_t>& h = S[s].hull; h.assign(1u << m, 99); h[0] = 0;
                for (unsigned set = 1; set < (1u << m); set++) {
                    unsigned seen = set & -set, prev = 0;
                    while (seen != prev) { prev = seen; for (auto& e : S[s].ed) {
                        if ((seen >> e.first & 1) && (set >> e.second & 1)) seen |= 1u << e.second;
                        if ((seen >> e.second & 1) && (set >> e.first & 1)) seen |= 1u << e.first; } }
                    if (seen == set) h[set] = __builtin_popcount(set);
                }
                for (int b = 0; b < m; b++) for (unsigned set = 0; set < (1u << m); set++)
                    if (!(set >> b & 1)) h[set] = min(h[set], h[set | 1u << b]);
            }
        }
        vector<int> oid(R.size()); size_t norb = R.size();
        if (L == 1) {
            int y = ys[0]; vector<pair<int,int>> ed; for (auto& e : E) ed.push_back(e);
            Rooted H(n, ed, y); unordered_map<string,int> id_; 
            for (size_t j = 0; j < R.size(); j++) { Lab c = H.canon(R[j]); oid[j] = id_.emplace(string((char*)c.data(), 16), id_.size()).first->second; }
            norb = id_.size();
        } else iota(oid.begin(), oid.end(), 0);
        if (nleft > (size_t)L * norb) { printf("%d %d %s -1 -1 %zu %zu 1\n", id, n, metric.c_str(), norb, nleft); fflush(stdout); continue; }
        if ((double)nleft * R.size() > 6e9) { printf("%d %d %s skip\n", id, n, metric.c_str()); fflush(stdout); continue; }
        const int D = 16;
        vector<vector<int>> part(nleft * D); vector<uint8_t> trunc(nleft * D, 0), near(nleft, D);
        size_t base = 0; mt19937 rng(1); vector<uint8_t> bd(norb, 255); vector<int> touched;
        unsigned full = (1u << m) - 1;
        for (int s = 0; s < L; s++) {
            Side& sd = S[s];
            vector<Lab> G(R.size()), Gm(R.size());
            for (size_t j = 0; j < R.size(); j++) { Lab a{}, b{}; for (int i = 0; i < n; i++) { a[i] = R[j][sd.perm[i]]; b[i] = m - a[i]; } G[j] = a; Gm[j] = b; }
            vector<int> ord(R.size()); iota(ord.begin(), ord.end(), 0); shuffle(ord.begin(), ord.end(), rng);
            for (size_t i = 0; i < sd.F.size(); i++) {
                const Lab& f = sd.F[i]; size_t li = base + i;
                Lab fp[16]{}; __m128i P[16];
                for (int p = 0; p < n; p++) { for (int u = 0; u < m; u++) fp[p][u] = f[u] + (f[u] >= p); P[p] = load(fp[p]); }
                Lab fl{}; for (size_t e = 0; e < sd.ed.size(); e++) fl[e] = abs(f[sd.ed[e].first] - f[sd.ed[e].second]);
                for (int j : ord) {
                    int best = D - 1;
                    if (metric == "len") {
                        int c = 0; for (size_t e = 0; e < sd.ed.size(); e++) c += abs(G[j][sd.ed[e].first] - G[j][sd.ed[e].second]) != fl[e];
                        best = c;
                    } else for (int mir = 0; mir < 2; mir++) {
                        const Lab& gl = mir ? Gm[j] : G[j]; __m128i gv = load(gl);
                        int lo = 0, hi = n - 1; if (metric == "strict") lo = hi = gl[m];
                        for (int p = lo; p <= hi; p++) {
                            unsigned mis = ~_mm_movemask_epi8(_mm_cmpeq_epi8(gv, P[p])) & full;
                            int c = metric == "conn" ? sd.hull[mis] : __builtin_popcount(mis);
                            best = min(best, c);
                        }
                    }
                    if (bd[oid[j]] == 255) touched.push_back(oid[j]);
                    bd[oid[j]] = min<int>(bd[oid[j]], best);
                }
                for (int o : touched) {
                    int best = bd[o]; bd[o] = 255; near[li] = min<int>(near[li], best);
                    auto& v = part[li * D + best];
                    if ((int)v.size() < CAP) v.push_back(o); else trunc[li * D + best] = 1;
                }
                touched.clear();
            }
            base += sd.F.size();
        }
        int nearest = 0; for (auto x : near) nearest = max<int>(nearest, x);
        // incremental Hopcroft-Karp, right capacity L
        vector<int> mL(nleft, -1); vector<vector<int>> mR(norb); size_t matched = 0; int k, exact = 1;
        vector<int> dist(nleft);
        for (k = 0; k < D; k++) {
            while (true) {
                vector<int> q; vector<char> seenR(norb, 0); bool found = false;
                for (size_t i = 0; i < nleft; i++) { dist[i] = mL[i] < 0 ? 0 : -1; if (mL[i] < 0) q.push_back(i); }
                for (size_t h = 0; h < q.size(); h++) { int u = q[h];
                    for (int d = 0; d <= k; d++) for (int j : part[(size_t)u * D + d]) { if (seenR[j]) continue; seenR[j] = 1;
                        if ((int)mR[j].size() < L) found = true;
                        for (int w : mR[j]) if (dist[w] < 0) { dist[w] = dist[u] + 1; q.push_back(w); } } }
                if (!found) {
                    if (matched < nleft) for (int u : q) for (int d = 0; d <= k; d++) if (trunc[(size_t)u * D + d]) exact = 0;
                    break;
                }
                function<bool(int)> dfs = [&](int u) {
                    for (int d = 0; d <= k; d++) for (int j : part[(size_t)u * D + d]) {
                        if ((int)mR[j].size() < L) { mR[j].push_back(u); mL[u] = j; return true; }
                        for (int& w : mR[j]) if (dist[w] == dist[u] + 1 && dfs(w)) { w = u; mL[u] = j; return true; }
                    }
                    dist[u] = -2; return false;
                };
                for (size_t i = 0; i < nleft; i++) if (mL[i] < 0 && dfs(i)) matched++;
            }
            if (getenv("SHARES")) { size_t z = 0; for (auto x : near) z += x <= k; fprintf(stderr, "n=%d k=%d have_some_partner=%zu own_partner=%zu of %zu\n", n, k, z, matched, nleft); }
            if (matched == nleft) break;
        }
        printf("%d %d %s %d %d %zu %zu %d\n", id, n, metric.c_str(), k, nearest, norb, nleft, exact); fflush(stdout);
    }
}
