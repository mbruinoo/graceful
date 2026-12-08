// atlas.cpp : forward closure of LD-buildable placements from the seeds, plus per-placement and per-tree data.
//
// Placement with m edges: labels 0..m, bracket d = [lo_d, lo_d + d], d = 1..m, a tree.  Key: lo_d in 4 bits at
// bit 4(d-1)  (m <= 15).
// Moves.  L (README Lemma IC): one point at gap g, leaf on an old vertex, result graceful.
//         D (PROOF_IC2.txt): two points at gaps g1 <= g2 (X = g1, Y = g2 + 1 in new labels), a leaf on an old vertex
//         at each, result graceful.  Both enumerated directly (all new lengths distinct), not via the word form.
// Seeds: 0-1 (m = 1); 0-2-1 and 2-0-1 (m = 2).
// Flags: 1 = reachable by L only (from 0-1), 2 = reachable by D only (0-1 for odd m, the two P3s for even m),
//        4 = LD-reachable (always set).  Tag: L-only class = flags&1, D-only class = flags&2, mixed = neither.
// With ALL=1 the program also enumerates every graceful tree placement and records it with flag 4 clear when
// it is not LD-buildable (flag 8 = graceful, always set), so the same analysis runs on the full set.
//
// Usage: ./atlas M OUTDIR      writes OUTDIR/m<m>.bin (records), OUTDIR/trees<m>.txt (per-tree summary)
// Record (little endian, 40 bytes): key u64, perm u64 (label z -> canonical vertex, 4 bits each),
//   tree u32 (index into trees<m>.txt), flags u8, pad u8, zero/top canon vertices packed u8 (lo nibble = vertex at
//   0, hi = vertex at m), pad u8, Lrecv u16 (label mask), Drecv u16 (labels in some D pair), rem u16 (leaves whose
//   removal is graceful), remB u16 (removal gives an LD-buildable placement), nD u16 (number of D moves),
//   nRemPair u16 (graceful leaf pairs), nRemPairB u16 (leaf pairs whose removal is LD-buildable), pad u16.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

static int M;
struct HT {  // open addressing key -> flags
    vector<u64> k; vector<uint8_t> f; size_t mask = 0, n = 0;
    void init(size_t cap) { size_t c = 1; while (c < cap * 2) c <<= 1; k.assign(c, ~0ULL); f.assign(c, 0); mask = c - 1; n = 0; }
    static u64 h(u64 x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
    void grow() { vector<u64> ok = k; vector<uint8_t> of = f; init(n * 2 + 16); for (size_t i = 0; i < ok.size(); i++) if (ok[i] != ~0ULL) add(ok[i], of[i]); }
    void add(u64 key, uint8_t fl) {
        if ((n + 1) * 2 > mask + 1) grow();
        size_t i = h(key) & mask;
        while (k[i] != ~0ULL && k[i] != key) i = (i + 1) & mask;
        if (k[i] == ~0ULL) { k[i] = key; n++; }
        f[i] |= fl;
    }
    int get(u64 key) const { if (!mask) return -1; size_t i = h(key) & mask; while (k[i] != ~0ULL) { if (k[i] == key) return f[i]; i = (i + 1) & mask; } return -1; }
};

static inline int LO(u64 key, int d) { return (key >> (4 * (d - 1))) & 15; }
static inline u64 setlo(u64 key, int d, int v) { return key | ((u64)v << (4 * (d - 1))); }

// build key from an edge list on labels 0..mm (assumed graceful)
static u64 keyOf(const vector<pair<int,int>>& E) { u64 k = 0; for (auto& e : E) { int a = min(e.first, e.second), b = max(e.first, e.second); k = setlo(k, b - a, a); } return k; }

// ---- moves -------------------------------------------------------------------------------------------------
struct Lmove { int g, r, recv; };           // receiver old label
struct Dmove { int g1, g2, u, v; u64 child; };  // u receives X, v receives Y (old labels)

static void Lmoves(u64 key, int m, vector<Lmove>& out, vector<u64>* kids) {
    out.clear();
    int lo[16]; for (int d = 1; d <= m; d++) lo[d] = LO(key, d);
    for (int g = 0; g <= m + 1; g++) {
        // crossing set must be r..m
        int r = m + 1;
        while (r - 1 >= 1 && lo[r - 1] < g && g <= lo[r - 1] + r - 1) r--;
        bool ok = true;
        for (int d = 1; d < r; d++) if (lo[d] < g && g <= lo[d] + d) { ok = false; break; }
        if (!ok) continue;
        int cand[2] = {g - r, g + r - 1};
        for (int c = 0; c < 2; c++) {
            int u = cand[c]; if (u < 0 || u > m) continue;
            out.push_back({g, r, u});
            if (kids) {
                u64 k = 0;
                for (int d = 1; d <= m; d++) { int a = lo[d], b = lo[d] + d; a += (a >= g); b += (b >= g); k = setlo(k, b - a, a); }
                int nu = u + (u >= g); int a = min(nu, g); k = setlo(k, r, a);
                kids->push_back(k);
            }
        }
    }
}

static void Dmoves(u64 key, int m, vector<Dmove>& out) {
    out.clear();
    int lo[16]; for (int d = 1; d <= m; d++) lo[d] = LO(key, d);
    for (int g1 = 0; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1; g2++) {
        unsigned seen = 0; bool ok = true; int nl[16];
        for (int d = 1; d <= m; d++) {
            int c = (lo[d] < g1 && g1 <= lo[d] + d) + (lo[d] < g2 && g2 <= lo[d] + d);
            int L = d + c; if (seen >> L & 1) { ok = false; break; } seen |= 1u << L; nl[d] = L;
        }
        if (!ok) continue;
        int e[2], ne = 0; for (int L = 1; L <= m + 2; L++) if (!(seen >> L & 1)) e[ne++] = L;
        int X = g1, Y = g2 + 1;
        // new label of old z: z + (z>=g1) + (z>=g2); inverse to recover old label
        auto oldOf = [&](int p) { // p new label of an old point (not X, not Y)
            return p - (p > X) - (p > Y);
        };
        u64 base = 0;
        for (int d = 1; d <= m; d++) { int a = lo[d]; a += (a >= g1) + (a >= g2); base = setlo(base, nl[d], a); }
        for (int s = 0; s < 2; s++) {
            int lx = e[s], ly = e[1 - s];
            int px[2] = {X - lx, X + lx}, py[2] = {Y - ly, Y + ly};
            for (int i = 0; i < 2; i++) {
                int p = px[i]; if (p < 0 || p > m + 2 || p == X || p == Y) continue;
                for (int j = 0; j < 2; j++) {
                    int q = py[j]; if (q < 0 || q > m + 2 || q == X || q == Y) continue;
                    u64 k = setlo(base, lx, min(p, X)); k = setlo(k, ly, min(q, Y));
                    out.push_back({g1, g2, oldOf(p), oldOf(q), k});
                }
            }
        }
    }
}

// ---- canonical form ----------------------------------------------------------------------------------------
struct Canon { string code; vector<int> perm; };   // perm[label] = canonical vertex
static string enc(int v, int p, const vector<vector<int>>& adj, vector<string>& memo) {
    vector<string> ch;
    for (int w : adj[v]) if (w != p) ch.push_back(enc(w, v, adj, memo));
    sort(ch.begin(), ch.end());
    string s = "("; for (auto& c : ch) s += c; s += ")"; memo[v] = s; return s;
}
static void order(int v, int p, const vector<vector<int>>& adj, const vector<string>& memo, vector<int>& perm, int& cnt) {
    perm[v] = cnt++;
    vector<int> ch; for (int w : adj[v]) if (w != p) ch.push_back(w);
    sort(ch.begin(), ch.end(), [&](int a, int b) { return memo[a] < memo[b]; });
    for (int w : ch) order(w, v, adj, memo, perm, cnt);
}
static vector<int> centers(const vector<vector<int>>& adj) {
    int n = adj.size(); if (n == 1) return {0};
    vector<int> deg(n), cur; for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) cur.push_back(i); }
    int left = n;
    while (left > 2) { vector<int> nx; left -= cur.size(); for (int v : cur) for (int w : adj[v]) if (--deg[w] == 1) nx.push_back(w); cur = nx; }
    return cur;
}
static Canon canon(const vector<vector<int>>& adj) {
    int n = adj.size(); vector<int> c = centers(adj); vector<string> memo(n); vector<int> perm(n); int cnt = 0; Canon C;
    if (c.size() == 1) { C.code = enc(c[0], -1, adj, memo); order(c[0], -1, adj, memo, perm, cnt); }
    else {
        string a = enc(c[0], c[1], adj, memo), b = enc(c[1], c[0], adj, memo);
        if (b < a) { swap(a, b); swap(c[0], c[1]); }
        C.code = "[" + a + b + "]";
        order(c[0], c[1], adj, memo, perm, cnt); order(c[1], c[0], adj, memo, perm, cnt);
    }
    C.perm = perm; return C;
}
// rooted code of (T, root) with optional marked vertex, for orbits
static string encM(int v, int p, const vector<vector<int>>& adj, int mark) {
    vector<string> ch; for (int w : adj[v]) if (w != p) ch.push_back(encM(w, v, adj, mark));
    sort(ch.begin(), ch.end()); string s = (v == mark) ? "<" : "("; for (auto& x : ch) s += x; s += (v == mark) ? ">" : ")"; return s;
}

struct TreeInfo {
    string code; int n; vector<pair<int,int>> edges; vector<int> vorb; vector<vector<int>> porb; int nvorb = 0, nporb = 0;
    long long cnt[4] = {0, 0, 0, 0};   // LD, L-reach, D-reach, all graceful
    // per class c (0 LD, 1 L, 2 D, 3 graceful): vertex masks over canonical vertices, pair sets over canonical pairs
    unsigned zero[4] = {}, Lrecv[4] = {}, Drecv[4] = {}, rem[4] = {}, remB[4] = {};
    vector<vector<char>> Dpair, remPair, remPairB;   // [class][i*n+j]
    // orbit-level placement counts: number of placements in the class in which SOME vertex of the orbit is an
    // L-or-D receiver (vr), an L receiver (vl), at label 0 (vz); some pair of the pair orbit is a D pair (pc)
    vector<vector<long long>> vr, vl, vz, pc;
    long long allRecv[4] = {}, allLrecv[4] = {}, allRem[4] = {}, allRemB[4] = {};  // single placement covers everything
};

int main(int argc, char** argv) {
    M = atoi(argv[1]); string out = argv[2]; bool ALL = getenv("ALL") && atoi(getenv("ALL"));
    vector<HT> lev(M + 3);
    for (auto& h : lev) h.init(16);
    lev[1].add(keyOf({{0, 1}}), 1 | 2 | 4);
    lev[2].add(keyOf({{0, 2}, {2, 1}}), 2 | 4); lev[2].add(keyOf({{2, 0}, {0, 1}}), 2 | 4);
    vector<Lmove> lm; vector<Dmove> dm; vector<u64> kids;
    for (int m = 1; m <= M; m++) {
        auto t0 = chrono::steady_clock::now();
        HT& H = lev[m];
        for (size_t i = 0; i < H.k.size(); i++) {
            if (H.k[i] == ~0ULL) continue; u64 key = H.k[i]; uint8_t fl = H.f[i];
            if (m + 1 <= M) { kids.clear(); Lmoves(key, m, lm, &kids); for (u64 c : kids) lev[m + 1].add(c, 4 | (fl & 1)); }
            if (m + 2 <= M) { Dmoves(key, m, dm); for (auto& d : dm) lev[m + 2].add(d.child, 4 | (fl & 2)); }
        }
        double s = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        fprintf(stderr, "m=%d LD=%zu gen %.1fs\n", m, H.n, s);
    }
    // ---- optional: all graceful placements ----
    vector<HT> allg(M + 1);
    if (ALL) {
        for (int m = 1; m <= M; m++) {
            allg[m].init(lev[m].n * 2 + 16);
            vector<int> par(m + 1); int lo[16];
            function<int(int)> find = [&](int x) { while (par[x] != x) x = par[x]; return x; };
            for (int i = 0; i <= m; i++) par[i] = i;
            function<void(int)> rec = [&](int d) {
                if (d == 0) { u64 k = 0; for (int e = 1; e <= m; e++) k = setlo(k, e, lo[e]); int f = lev[m].get(k); allg[m].add(k, 8 | (f < 0 ? 0 : f)); return; }
                for (int a = 0; a + d <= m; a++) { int ra = find(a), rb = find(a + d); if (ra == rb) continue; par[ra] = rb; lo[d] = a; rec(d - 1); par[ra] = ra; }
            };
            rec(m);
            fprintf(stderr, "m=%d graceful=%zu LD=%zu\n", m, allg[m].n, lev[m].n);
        }
    }
    // ---- analysis ----
    for (int m = 1; m <= M; m++) {
        auto t0 = chrono::steady_clock::now();
        HT& S = ALL ? allg[m] : lev[m];
        int n = m + 1;
        map<string, int> tid; vector<TreeInfo> trees;
        string fn = out + "/m" + to_string(m) + (ALL ? "_all" : "") + ".bin"; FILE* fb = fopen(fn.c_str(), "wb");
        // collect keys sorted for determinism
        vector<pair<u64,uint8_t>> items; for (size_t i = 0; i < S.k.size(); i++) if (S.k[i] != ~0ULL) items.push_back({S.k[i], S.f[i]});
        sort(items.begin(), items.end());
        struct Rec { u64 key, perm; uint32_t tree; uint8_t flags, pad0, zt, pad1; uint16_t Lr, Dr, rem, remB, nD, nRP, nRPB, pad2; };
        static_assert(sizeof(Rec) == 40, "rec");
        vector<Rec> recs; recs.reserve(items.size());
        for (auto& it : items) {
            u64 key = it.first; uint8_t fl = it.second;
            vector<vector<int>> adj(n); int lo[16];
            for (int d = 1; d <= m; d++) { lo[d] = LO(key, d); adj[lo[d]].push_back(lo[d] + d); adj[lo[d] + d].push_back(lo[d]); }
            Canon C = canon(adj);
            auto f = tid.find(C.code); int t = (f == tid.end()) ? -1 : f->second;
            if (f == tid.end()) {
                t = trees.size(); tid[C.code] = t; trees.emplace_back(); TreeInfo& T = trees.back(); T.code = C.code; T.n = n;
                vector<vector<int>> cadj(n);
                for (int d = 1; d <= m; d++) { int a = C.perm[lo[d]], b = C.perm[lo[d] + d]; T.edges.push_back({min(a, b), max(a, b)}); cadj[a].push_back(b); cadj[b].push_back(a); }
                sort(T.edges.begin(), T.edges.end());
                map<string, int> vo, po; T.vorb.resize(n); T.porb.assign(n, vector<int>(n));
                for (int v = 0; v < n; v++) { string s = encM(v, -1, cadj, -1); if (!vo.count(s)) vo[s] = vo.size(); T.vorb[v] = vo[s]; }
                for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) {
                    string s1 = encM(u, -1, cadj, v), s2 = encM(v, -1, cadj, u); string s = min(s1, s2) + "|" + max(s1, s2);
                    if (u == v) s = "=" + s1;
                    if (!po.count(s)) po[s] = po.size(); T.porb[u][v] = po[s];
                }
                T.nvorb = vo.size(); T.nporb = po.size();
                T.Dpair.assign(4, vector<char>(n * n, 0)); T.remPair = T.Dpair; T.remPairB = T.Dpair;
                T.vr.assign(4, vector<long long>(T.nvorb, 0)); T.vl = T.vr; T.vz = T.vr; T.pc.assign(4, vector<long long>(T.nporb, 0));
            }
            TreeInfo& T = trees[t];
            Rec R; memset(&R, 0, sizeof R); R.key = key; R.tree = t; R.flags = fl;
            for (int z = 0; z < n; z++) R.perm |= (u64)C.perm[z] << (4 * z);
            R.zt = C.perm[0] | (C.perm[m] << 4);
            Lmoves(key, m, lm, nullptr); for (auto& x : lm) R.Lr |= 1 << x.recv;
            Dmoves(key, m, dm); R.nD = dm.size();
            vector<pair<int,int>> dpairs; for (auto& x : dm) { R.Dr |= (1 << x.u) | (1 << x.v); dpairs.push_back({x.u, x.v}); }
            // leaves & removal
            vector<int> leaves; for (int z = 0; z < n; z++) if (adj[z].size() == 1) leaves.push_back(z);
            auto removeKey = [&](vector<int> rm, u64& k) -> bool {  // remove labels rm, check graceful
                sort(rm.begin(), rm.end()); k = 0; unsigned seen = 0; int mm = m - rm.size();
                for (int d = 1; d <= m; d++) {
                    int a = lo[d], b = lo[d] + d; bool hit = false; for (int x : rm) if (a == x || b == x) hit = true; if (hit) continue;
                    int na = a, nb = b; for (int x : rm) { na -= (a > x); nb -= (b > x); }
                    int L = nb - na; if (L < 1 || L > mm || (seen >> L & 1)) return false; seen |= 1u << L; k = setlo(k, L, na);
                }
                return true;
            };
            if (n >= 3) for (int l : leaves) { u64 k; if (removeKey({l}, k)) { R.rem |= 1 << l; if (lev[m - 1].get(k) >= 0) R.remB |= 1 << l; } }
            vector<pair<int,int>> rp, rpb;
            if (n >= 4) for (size_t i = 0; i < leaves.size(); i++) for (size_t j = i + 1; j < leaves.size(); j++) {
                u64 k; if (removeKey({leaves[i], leaves[j]}, k)) { rp.push_back({leaves[i], leaves[j]}); R.nRP++; if (lev[m - 2].get(k) >= 0) { rpb.push_back({leaves[i], leaves[j]}); R.nRPB++; } }
            }
            recs.push_back(R);
            // aggregate per class
            for (int c = 0; c < 4; c++) {
                bool in = c == 0 ? (fl & 4) : c == 1 ? (fl & 1) : c == 2 ? (fl & 2) : true;
                if (!in) continue;
                T.cnt[c]++;
                T.zero[c] |= 1u << C.perm[0];
                {
                    vector<char> hv(T.nvorb, 0), hl(T.nvorb, 0), hp(T.nporb, 0);
                    for (int z = 0; z < n; z++) { int o = T.vorb[C.perm[z]]; if ((R.Lr | R.Dr) >> z & 1) hv[o] = 1; if (R.Lr >> z & 1) hl[o] = 1; }
                    for (auto& p : dpairs) hp[T.porb[C.perm[p.first]][C.perm[p.second]]] = 1;
                    for (int o = 0; o < T.nvorb; o++) { T.vr[c][o] += hv[o]; T.vl[c][o] += hl[o]; }
                    T.vz[c][T.vorb[C.perm[0]]]++;
                    for (int o = 0; o < T.nporb; o++) T.pc[c][o] += hp[o];
                    unsigned full = (1u << n) - 1, lmask = 0; for (int l : leaves) lmask |= 1u << l;
                    if (((R.Lr | R.Dr) & full) == full) T.allRecv[c]++;
                    if ((R.Lr & full) == full) T.allLrecv[c]++;
                    if (n >= 3 && R.rem == lmask) T.allRem[c]++;
                    if (n >= 3 && R.remB == lmask) T.allRemB[c]++;
                }
                for (int z = 0; z < n; z++) {
                    if (R.Lr >> z & 1) T.Lrecv[c] |= 1u << C.perm[z];
                    if (R.Dr >> z & 1) T.Drecv[c] |= 1u << C.perm[z];
                    if (R.rem >> z & 1) T.rem[c] |= 1u << C.perm[z];
                    if (R.remB >> z & 1) T.remB[c] |= 1u << C.perm[z];
                }
                for (auto& p : dpairs) { int a = C.perm[p.first], b = C.perm[p.second]; T.Dpair[c][a * n + b] = T.Dpair[c][b * n + a] = 1; }
                for (auto& p : rp) { int a = C.perm[p.first], b = C.perm[p.second]; T.remPair[c][a * n + b] = T.remPair[c][b * n + a] = 1; }
                for (auto& p : rpb) { int a = C.perm[p.first], b = C.perm[p.second]; T.remPairB[c][a * n + b] = T.remPairB[c][b * n + a] = 1; }
            }
        }
        // sort records by tree then key, write
        stable_sort(recs.begin(), recs.end(), [](const Rec& a, const Rec& b) { return a.tree < b.tree; });
        fwrite(recs.data(), sizeof(Rec), recs.size(), fb); fclose(fb);
        // per-tree summary: orbit-closed sets, written as orbit lists
        string ft = out + "/trees" + to_string(m) + (ALL ? "_all" : "") + ".txt"; FILE* F = fopen(ft.c_str(), "w");
        fprintf(F, "# m=%d  one line per tree: id n code edges | vorb | cnt LD L D G | per class c in LD,L,D,G: sets as orbit-closed canonical vertex lists\n", m);
        for (int t = 0; t < (int)trees.size(); t++) {
            TreeInfo& T = trees[t];
            auto closeV = [&](unsigned msk) { unsigned r = 0; for (int v = 0; v < n; v++) if (msk >> v & 1) for (int w = 0; w < n; w++) if (T.vorb[w] == T.vorb[v]) r |= 1u << w; return r; };
            auto closeP = [&](const vector<char>& P) { set<int> orbs; for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) if (P[u * n + v]) orbs.insert(T.porb[u][v]); vector<char> r(n * n, 0); for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) if (orbs.count(T.porb[u][v])) r[u * n + v] = 1; return r; };
            fprintf(F, "T %d %d %s E", t, n, T.code.c_str()); for (auto& e : T.edges) fprintf(F, " %d-%d", e.first, e.second);
            fprintf(F, " V"); for (int v = 0; v < n; v++) fprintf(F, " %d", T.vorb[v]);
            fprintf(F, " C %lld %lld %lld %lld\n", T.cnt[0], T.cnt[1], T.cnt[2], T.cnt[3]);
            for (int c = 0; c < 4; c++) {
                if (!T.cnt[c]) continue;
                fprintf(F, " c%d zero=%x Lrecv=%x Drecv=%x rem=%x remB=%x", c, closeV(T.zero[c]), closeV(T.Lrecv[c]), closeV(T.Drecv[c]), closeV(T.rem[c]), closeV(T.remB[c]));
                const char* nm[3] = {"Dpair", "remPair", "remPairB"}; vector<char>* Ps[3] = {&T.Dpair[c], &T.remPair[c], &T.remPairB[c]};
                for (int q = 0; q < 3; q++) { auto r = closeP(*Ps[q]); fprintf(F, " %s=", nm[q]); bool first = true; for (int u = 0; u < n; u++) for (int v = u; v < n; v++) if (r[u * n + v]) { fprintf(F, "%s%d.%d", first ? "" : ",", u, v); first = false; } }
                fprintf(F, "\n");
                fprintf(F, " k%d allRecv=%lld allLrecv=%lld allRem=%lld allRemB=%lld vr=", c, T.allRecv[c], T.allLrecv[c], T.allRem[c], T.allRemB[c]);
                for (int v = 0; v < n; v++) fprintf(F, "%s%lld", v ? "," : "", T.vr[c][T.vorb[v]]);
                fprintf(F, " vl="); for (int v = 0; v < n; v++) fprintf(F, "%s%lld", v ? "," : "", T.vl[c][T.vorb[v]]);
                fprintf(F, " vz="); for (int v = 0; v < n; v++) fprintf(F, "%s%lld", v ? "," : "", T.vz[c][T.vorb[v]]);
                fprintf(F, " pc="); { bool first = true; for (int u = 0; u < n; u++) for (int v = u; v < n; v++) { fprintf(F, "%s%d.%d:%lld", first ? "" : ",", u, v, T.pc[c][T.porb[u][v]]); first = false; } }
                fprintf(F, "\n");
            }
        }
        fclose(F);
        double s = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        fprintf(stderr, "m=%d analysed %zu placements, %zu trees, %.1fs\n", m, items.size(), trees.size(), s);
    }
}
