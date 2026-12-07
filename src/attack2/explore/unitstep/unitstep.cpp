// Unit step T -> S = T + leaf, measured on all tree placements with n vertices.
// Placement: a_1..a_m (m = n-1), a_d in [0, m-d]; bracket d joins a_d and a_d + d; tree placement = spanning tree.
// Removable leaf v (Lemma LR): bracket of v has length r; brackets strictly over v are exactly those longer than r.
// For each pair (T on n-1, S = T + leaf, up to isomorphism):
//   0 jumps  <=> some placement of S has a removable leaf whose removal has shape T.
//   otherwise: BFS over single jumps (change one a_d, stay a tree placement, any shape) from all placements of
//   size n that have a removable leaf with removal of shape T, until shape S is reached.
// Usage: ./unitstep n [outprefix]   writes <prefix>_summary.txt, <prefix>_nofree.txt, <prefix>_fail.txt
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64;

int n, m;
vector<u64> bits; vector<u32> pref;   // bitmap over ranks, prefix popcounts per word
vector<u64> ranks;                     // sorted ranks of tree placements
int radix[16];                         // radix for digit d: m-d+1 values; rank = digits d=m (most sig) .. 1
u64 mulw[16];                          // weight of digit d

// ---------- canonical form (AHU, centre-rooted) ----------
struct Canon {
    int N; int adj[16][16]; int deg[16];
    string enc(int v, int p) {
        vector<string> ch;
        for (int i = 0; i < deg[v]; i++) { int w = adj[v][i]; if (w != p) ch.push_back(enc(w, v)); }
        sort(ch.begin(), ch.end());
        string s = "("; for (auto &c : ch) s += c; s += ")"; return s;
    }
    string run(const vector<pair<int,int>> &E, int N_) {
        N = N_; for (int i = 0; i < N; i++) deg[i] = 0;
        for (auto &e : E) { adj[e.first][deg[e.first]++] = e.second; adj[e.second][deg[e.second]++] = e.first; }
        if (N == 1) return "()";
        int d[16]; for (int i = 0; i < N; i++) d[i] = deg[i];
        vector<int> lv; for (int i = 0; i < N; i++) if (d[i] <= 1) lv.push_back(i);
        int left = N;
        while (left > 2) {
            left -= lv.size(); vector<int> nx;
            for (int v : lv) for (int i = 0; i < deg[v]; i++) { int w = adj[v][i]; if (--d[w] == 1) nx.push_back(w); }
            lv = nx;
        }
        if (lv.size() == 1) return enc(lv[0], -1);
        string a = enc(lv[0], lv[1]), b = enc(lv[1], lv[0]);
        return min(a + b, b + a);
    }
} CN;

unordered_map<string,int> shapeS, shapeT; vector<string> nameS, nameT;
int intern(unordered_map<string,int> &M, vector<string> &V, const string &s) {
    auto it = M.find(s); if (it != M.end()) return it->second;
    int id = V.size(); M[s] = id; V.push_back(s); return id;
}

// core is trivial (single bracket) iff greedy removal of removable leaves reaches one bracket (core theorem, JUMP.md 2)
bool buildable(const int *p0, int mm) {
    int p[16]; for (int d = 1; d <= mm; d++) p[d] = p0[d];
    while (mm > 1) {
        int nn = mm + 1, dg[16] = {0}, bl[16];
        for (int d = 1; d <= mm; d++) { dg[p[d]]++; dg[p[d] + d]++; }
        for (int d = 1; d <= mm; d++) { if (dg[p[d]] == 1) bl[p[d]] = d; if (dg[p[d] + d] == 1) bl[p[d] + d] = d; }
        int v = -1, r = 0;
        for (int u = 0; u < nn && v < 0; u++) if (dg[u] == 1) {
            int rr = bl[u]; bool ok = true;
            for (int d = 1; d <= mm && ok; d++) if (d != rr) { bool over = p[d] < u && u < p[d] + d; if (over != (d > rr)) ok = false; }
            if (ok) { v = u; r = rr; }
        }
        if (v < 0) return false;
        int q[16];
        for (int d = 1; d <= mm; d++) { if (d < r) q[d] = p[d] - (p[d] > v); else if (d > r) q[d - 1] = p[d]; }
        mm--; for (int d = 1; d <= mm; d++) p[d] = q[d];
    }
    return true;
}
// ---------- enumeration ----------
int pos[16]; int comp[16];
void rec(int d, u64 r) {
    if (d == 0) { ranks.push_back(r); return; }
    for (int a = 0; a <= m - d; a++) {
        int x = comp[a], y = comp[a + d];
        if (x == y) continue;
        int save[16]; memcpy(save, comp, sizeof(int) * n);
        for (int i = 0; i < n; i++) if (comp[i] == y) comp[i] = x;
        pos[d] = a; rec(d - 1, r + (u64)a * mulw[d]);
        memcpy(comp, save, sizeof(int) * n);
    }
}
void decode(u64 r, int *p) { for (int d = 1; d <= m; d++) { p[d] = (r / mulw[d]) % radix[d]; } }
long long indexOf(u64 r) {
    u64 w = r >> 6, b = r & 63;
    if (!((bits[w] >> b) & 1)) return -1;
    return pref[w] + __builtin_popcountll(bits[w] & ((1ULL << b) - 1));
}

int main(int argc, char **argv) {
    n = atoi(argv[1]); m = n - 1; string pre = argc > 2 ? argv[2] : ("u" + to_string(n));
    auto t0 = chrono::steady_clock::now();
    auto el = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    // digit d=1 least significant, d=m most: rec runs d = m..1 with a increasing, so ranks come out sorted.
    u64 W = 1; for (int d = 1; d <= m; d++) { radix[d] = m - d + 1; mulw[d] = W; W *= radix[d]; }
    for (int i = 0; i < n; i++) comp[i] = i;
    rec(m, 0);
    size_t P = ranks.size();
    if (!is_sorted(ranks.begin(), ranks.end())) { sort(ranks.begin(), ranks.end()); }
    bits.assign(W / 64 + 1, 0); pref.assign(W / 64 + 1, 0);
    for (u64 r : ranks) bits[r >> 6] |= 1ULL << (r & 63);
    { u32 c = 0; for (size_t w = 0; w < bits.size(); w++) { pref[w] = c; c += __builtin_popcountll(bits[w]); } }
    fprintf(stderr, "n=%d placements %zu (%.1fs)\n", n, P, el());

    // ---------- shapes, removable leaves, starts ----------
    vector<int> shp(P);
    vector<char> hasRem(P, 0), isB(P, 0);
    vector<vector<u32>> starts;              // T id -> placement indices with a removable leaf whose removal is T
    set<pair<int,int>> achieved;             // (T, S) with 0 jumps
    vector<int> firstPl;                     // S id -> first placement index
    vector<long long> plCount, remCount, buildCount;     // per S: placements, placements with a removable leaf
    int p[16];
    vector<pair<int,int>> E; E.reserve(16);
    for (size_t i = 0; i < P; i++) {
        decode(ranks[i], p);
        E.clear(); int dg[16] = {0}; int blen[16];
        for (int d = 1; d <= m; d++) { E.push_back({p[d], p[d] + d}); dg[p[d]]++; dg[p[d] + d]++; }
        int s = intern(shapeS, nameS, CN.run(E, n)); shp[i] = s;
        if ((int)firstPl.size() <= s) { firstPl.push_back(i); plCount.push_back(0); remCount.push_back(0); buildCount.push_back(0); }
        plCount[s]++;
        for (int d = 1; d <= m; d++) { if (dg[p[d]] == 1) blen[p[d]] = d; if (dg[p[d] + d] == 1) blen[p[d] + d] = d; }
        bool any = false;
        for (int v = 0; v < n; v++) {
            if (dg[v] != 1) continue;
            int r = blen[v]; bool ok = true;
            for (int d = 1; d <= m && ok; d++) if (d != r) { bool over = p[d] < v && v < p[d] + d; if (over != (d > r)) ok = false; }
            if (!ok) continue;
            any = true;
            vector<pair<int,int>> F;
            for (int d = 1; d <= m; d++) if (d != r) { int a = p[d], b = p[d] + d; F.push_back({a - (a > v), b - (b > v)}); }
            int t = intern(shapeT, nameT, CN.run(F, n - 1));
            if ((int)starts.size() <= t) starts.resize(t + 1);
            starts[t].push_back(i);
            achieved.insert({t, s});
        }
        hasRem[i] = any; if (any) remCount[s]++;
        if (any && buildable(p, m)) { buildCount[s]++; isB[i] = 1; }
    }
    int NS = nameS.size();
    fprintf(stderr, "shapes S %d, shapes T reached by removal %zu (%.1fs)\n", NS, nameT.size(), el());

    // ---------- all pairs (T, S) via deleting any leaf of a representative ----------
    set<pair<int,int>> allpairs;
    for (int s = 0; s < NS; s++) {
        decode(ranks[firstPl[s]], p); int dg[16] = {0};
        for (int d = 1; d <= m; d++) { dg[p[d]]++; dg[p[d] + d]++; }
        for (int v = 0; v < n; v++) if (dg[v] == 1) {
            vector<pair<int,int>> F;
            for (int d = 1; d <= m; d++) { int a = p[d], b = p[d] + d; if (a == v || b == v) continue; F.push_back({a - (a > v), b - (b > v)}); }
            int t = intern(shapeT, nameT, CN.run(F, n - 1));
            if ((int)starts.size() <= t) starts.resize(t + 1);
            allpairs.insert({t, s});
        }
    }
    vector<pair<int,int>> fail;
    for (auto &pr : allpairs) if (!achieved.count(pr)) fail.push_back(pr);
    int nofree = 0; for (int s = 0; s < NS; s++) if (remCount[s] == 0) nofree++;
    fprintf(stderr, "pairs %zu, 0-jump %zu, failing %zu, S with no removable-leaf placement %d (%.1fs)\n",
            allpairs.size(), allpairs.size() - fail.size(), fail.size(), nofree, el());

    // ---------- BFS over single jumps for failing pairs ----------
    vector<uint8_t> dist(P, 255); vector<u32> touched;
    // multi-source BFS over single jumps; returns least jumps to each wanted shape (absent = unreachable)
    auto bfs = [&](const vector<u32> &src, set<int> want) {
        map<int,int> got; vector<u32> cur;
        for (u32 i : src) if (dist[i] == 255) { dist[i] = 0; touched.push_back(i); cur.push_back(i); }
        int lvl = 0;
        while (!cur.empty() && !want.empty()) {
            for (u32 i : cur) { int s = shp[i]; if (want.count(s)) { got[s] = lvl; want.erase(s); } }
            if (want.empty()) break;
            vector<u32> nxt;
            for (u32 i : cur) {
                decode(ranks[i], p); u64 r = ranks[i];
                for (int d = 1; d <= m; d++) for (int a = 0; a <= m - d; a++) if (a != p[d]) {
                    u64 r2 = (u64)((long long)r + ((long long)a - p[d]) * (long long)mulw[d]);
                    long long j = indexOf(r2); if (j < 0 || dist[j] != 255) continue;
                    dist[j] = lvl + 1; touched.push_back(j); nxt.push_back(j);
                }
            }
            cur.swap(nxt); lvl++;
        }
        for (u32 i : touched) dist[i] = 255; touched.clear();
        return got;
    };
    map<int, vector<int>> failByT; for (auto &pr : fail) failByT[pr.first].push_back(pr.second);
    map<int,int> hist; vector<array<int,3>> failRes;  // T, S, jumps (-1 unreachable)
    for (auto &kv : failByT) {
        auto got = bfs(starts[kv.first], set<int>(kv.second.begin(), kv.second.end()));
        for (int s : kv.second) { int k = got.count(s) ? got[s] : -1; hist[k]++; failRes.push_back({kv.first, s, k}); }
    }
    // Phase B: S with no buildable placement (trivial core).  Starts: buildable placements of size n with a removable
    // leaf whose removal has shape T (= leaf insertions above buildable placements of T).  Jumps to reach shape S.
    vector<vector<u32>> startsB(nameT.size());
    for (size_t i = 0; i < P; i++) if (isB[i]) {
        decode(ranks[i], p); int dg[16] = {0}, blen[16];
        for (int d = 1; d <= m; d++) { dg[p[d]]++; dg[p[d] + d]++; }
        for (int d = 1; d <= m; d++) { if (dg[p[d]] == 1) blen[p[d]] = d; if (dg[p[d] + d] == 1) blen[p[d] + d] = d; }
        for (int v = 0; v < n; v++) if (dg[v] == 1) {
            int r = blen[v]; bool ok = true;
            for (int d = 1; d <= m && ok; d++) if (d != r) { bool over = p[d] < v && v < p[d] + d; if (over != (d > r)) ok = false; }
            if (!ok) continue;
            vector<pair<int,int>> F;
            for (int d = 1; d <= m; d++) if (d != r) { int a = p[d], b = p[d] + d; F.push_back({a - (a > v), b - (b > v)}); }
            startsB[intern(shapeT, nameT, CN.run(F, n - 1))].push_back(i);
        }
    }
    map<int,int> histB; vector<array<int,4>> resB;   // T, S, jumps, #start placements
    for (auto &pr : allpairs) if (buildCount[pr.second] == 0) {
        int t = pr.first, s = pr.second;
        auto got = bfs(startsB[t], {s}); int k = got.count(s) ? got[s] : -1;
        histB[k]++; resB.push_back({t, s, k, (int)startsB[t].size()});
    }
    fprintf(stderr, "BFS done (%.1fs)\n", el());

    // ---------- output ----------
    auto edges = [&](u32 idx) { decode(ranks[idx], p); string s; for (int d = 1; d <= m; d++) { s += to_string(p[d]) + "-" + to_string(p[d] + d) + " "; } return s; };
    FILE *f = fopen((pre + "_summary.txt").c_str(), "w");
    fprintf(f, "n=%d placements %zu shapes %d pairs %zu zero_jump %zu failing %zu nofreeS %d\n", n, P, NS, allpairs.size(), allpairs.size() - fail.size(), fail.size(), nofree);
    fprintf(f, "jumps_hist"); for (auto &kv : hist) fprintf(f, " %d:%d", kv.first, kv.second); fprintf(f, "\n");
    long long remPl = 0; for (size_t i = 0; i < P; i++) remPl += hasRem[i];
    fprintf(f, "placements_with_removable_leaf %lld\n", remPl);
    { int nb = 0; for (int s = 0; s < NS; s++) nb += buildCount[s] == 0; fprintf(f, "shapes_with_no_buildable_placement %d\n", nb); }
    { long long b = 0; for (int s = 0; s < NS; s++) b += buildCount[s]; fprintf(f, "buildable_placements %lld\n", b); }
    fprintf(f, "buildB_pairs_into_unbuildable_S %zu jumps_hist", resB.size()); for (auto &kv : histB) fprintf(f, " %d:%d", kv.first, kv.second); fprintf(f, "\n");
    fprintf(f, "time %.1f\n", el()); fclose(f);
    f = fopen((pre + "_unbuildable.txt").c_str(), "w");
    for (int s = 0; s < NS; s++) if (buildCount[s] == 0) fprintf(f, "S %s placements %lld with_removable_leaf %lld edges %s\n", nameS[s].c_str(), plCount[s], remCount[s], edges(firstPl[s]).c_str());
    for (auto &x : resB) fprintf(f, "pair jumps %d starts %d T %s S %s\n", x[2], x[3], nameT[x[0]].c_str(), nameS[x[1]].c_str());
    fclose(f);
    f = fopen((pre + "_nofree.txt").c_str(), "w");
    for (int s = 0; s < NS; s++) if (remCount[s] == 0) fprintf(f, "S %s placements %lld edges %s\n", nameS[s].c_str(), plCount[s], edges(firstPl[s]).c_str());
    fclose(f);
    // T representative: a placement of size n-1 is not stored; give T by its canonical string, S by a placement.
    f = fopen((pre + "_fail.txt").c_str(), "w");
    for (auto &x : failRes) fprintf(f, "jumps %d T %s S %s S_nofree %d S_edges %s\n", x[2], nameT[x[0]].c_str(), nameS[x[1]].c_str(), remCount[x[1]] == 0, edges(firstPl[x[1]]).c_str());
    fclose(f);
    // per-shape counts (for descriptions)
    f = fopen((pre + "_shapes.txt").c_str(), "w");
    for (int s = 0; s < NS; s++) fprintf(f, "%s %lld %lld %lld %s\n", nameS[s].c_str(), plCount[s], remCount[s], buildCount[s], edges(firstPl[s]).c_str());
    fclose(f);
    fprintf(stderr, "total %.1fs\n", el());
}
