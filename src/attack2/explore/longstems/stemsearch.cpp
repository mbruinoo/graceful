// stemsearch.cpp -- growth placements of S(K,A,M) (centre, K stems of A vertices, last one = hub with M leaves).
// Labels 0..m, m = K(A+M).  Growth placement: lengths m, m-1, .., 1 in that order, each edge adds one fresh vertex
// to the placed subtree.  Complete depth-first search with a node cap, so "none" means none (for the stated start).
//
// usage: stemsearch K A M mode [cap] [all]
//   mode "open": hub0 at 0, its M leaves at m..m-M+1, then the forced walk down stem 0
//                (m-M, 1, m-M-1, 2, ...) ending at the centre; everything after that is free.
//   mode "open<P>" (0 <= P <= M): the same, but only P leaves go on top before the walk; the hub's other
//                M-P leaves are placed freely later.  "open" = "open<M>".  (The walk is still forced.)
//   mode "e<t>" (t = 0..A): no fixed opening; the first edge (labels 0 and m) is an edge of orbit t:
//                t = 0: centre - v1;  t = i (1..A-1): v_i - v_{i+1};  t = A: hub - leaf.
//                The inner endpoint (closer to the centre) is put at 0.  Label complement x -> m-x
//                swaps the two endpoints, so this covers every growth placement up to automorphism.
//   cap: node cap (default 2e8).  "all": count all solutions (up to the local symmetry reduction);
//   an 8th argument P prints the first P of them.
// env BLOCK=1 (with e0/e<t> modes): restrict to placements where each hub's M leaves get M consecutive lengths,
//   all on one side of the hub (the leaves form a solid block of cells).  BLOCK=2: consecutive lengths, either side
//   (a hub, once it starts, places all its leaves at once).
// Symmetry reduction: from a placed vertex, unplaced children with isomorphic rooted subtrees are interchangeable;
// only one of each class is tried.
#include <bits/stdc++.h>
using namespace std;
int K, A, M, n, m;
vector<vector<int>> adj;
vector<int> par, cls, lab;
vector<vector<int>> ch;
vector<char> used;
long long nodes = 0, cap = 200000000LL, nsol = 0;
bool wantAll = false;
vector<int> order_;           // placed vertices in order
vector<pair<int,int>> firstSol;
int vid(int j, int i) { return 1 + j * (A + M) + (i - 1); }            // stem j, level i=1..A (A = hub)
int leafid(int j, int t) { return 1 + j * (A + M) + A + t; }
string name(int v) {
    if (v == 0) return "c";
    int j = (v - 1) / (A + M), r = (v - 1) % (A + M);
    if (r < A) return (r == A - 1 ? "h" : "v" + to_string(r + 1)) + to_string(j);
    return "l" + to_string(j);
}
void root(int r) {
    par.assign(n, -1); ch.assign(n, {});
    vector<int> bfs = {r}; vector<char> seen(n, 0); seen[r] = 1;
    for (size_t i = 0; i < bfs.size(); i++) { int u = bfs[i]; for (int w : adj[u]) if (!seen[w]) { seen[w] = 1; par[w] = u; ch[u].push_back(w); bfs.push_back(w); } }
    map<vector<int>, int> canon; cls.assign(n, 0);
    for (int i = n - 1; i >= 0; i--) { int u = bfs[i]; vector<int> s; for (int w : ch[u]) s.push_back(cls[w]); sort(s.begin(), s.end());
        auto it = canon.find(s); if (it == canon.end()) it = canon.emplace(s, (int)canon.size()).first; cls[u] = it->second; }
}
long long printLimit = 0;
int blockMode = 0;                 // env BLOCK=1: every hub's leaves get consecutive lengths on one side
vector<int> isHub, isLeaf, leafCnt, leafDir;
void showSol(const vector<int>& fl) {
    printf("  centre %d |", fl[0]);
    for (int j = 0; j < K; j++) {
        printf(" (");
        for (int i = 1; i <= A; i++) printf("%d%s", fl[vid(j, i)], i < A ? " " : "");
        vector<int> lv; for (int t = 0; t < M; t++) lv.push_back(fl[leafid(j, t)]); sort(lv.begin(), lv.end());
        printf(" ;"); for (int x : lv) printf(" %d", x); printf(")");
    }
    printf("\n  SOL %d %d %d", K, A, M); for (int v = 0; v < n; v++) printf(" %d", fl[v]); printf("\n");
}
bool place(int v, int x) { if (x < 0 || x > m || used[x]) return false; lab[v] = x; used[x] = 1; order_.push_back(v); return true; }
void unplace(int v) { used[lab[v]] = 0; lab[v] = -1; order_.pop_back(); }
bool rec(int L) {
    if (++nodes > cap) return true;
    if (L == 0) {
        nsol++;
        if (nsol == 1) { firstSol.clear(); for (int v = 0; v < n; v++) firstSol.push_back({v, lab[v]}); }
        if (wantAll && nsol <= printLimit) showSol(lab);
        return !wantAll;
    }
    if (blockMode) {                     // a hub that has started its leaves must continue on the same side
        for (int u : order_) if (isHub[u] && leafCnt[u] > 0 && leafCnt[u] < M) {
            for (int w : ch[u]) if (lab[w] < 0 && isLeaf[w]) {
                for (int s = 0; s < (blockMode == 2 ? 2 : 1); s++) {
                    int x = blockMode == 2 ? (s ? lab[u] - L : lab[u] + L) : lab[u] + leafDir[u] * L;
                    if (place(w, x)) { leafCnt[u]++; bool r = rec(L - 1); leafCnt[u]--; unplace(w); if (r) return true; }
                }
                return false;
            }
            return false;
        }
    }
    for (size_t k = 0; k < order_.size(); k++) {
        int u = order_[k];
        int tried[64]; int nt = 0;
        for (int w : ch[u]) {
            if (lab[w] >= 0) continue;
            bool dup = false; for (int q = 0; q < nt; q++) if (tried[q] == cls[w]) dup = true;
            if (dup) continue; tried[nt++] = cls[w];
            for (int s = 0; s < 2; s++) {
                int x = s ? lab[u] - L : lab[u] + L;
                if (place(w, x)) {
                    bool lf = isHub[u] && isLeaf[w]; if (lf) { if (leafCnt[u]++ == 0) leafDir[u] = s ? -1 : 1; }
                    bool r = rec(L - 1);
                    if (lf) leafCnt[u]--;
                    unplace(w); if (r) return true; }
            }
        }
    }
    return false;
}
int main(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
    K = atoi(argv[1]); A = atoi(argv[2]); M = atoi(argv[3]); string mode = argv[4];
    if (argc > 5) cap = atoll(argv[5]);
    if (argc > 6) wantAll = string(argv[6]) == "all";
    if (argc > 7) printLimit = atoll(argv[7]);
    n = 1 + K * (A + M); m = n - 1;
    adj.assign(n, {});
    auto addE = [&](int a, int b) { adj[a].push_back(b); adj[b].push_back(a); };
    for (int j = 0; j < K; j++) { addE(0, vid(j, 1)); for (int i = 1; i < A; i++) addE(vid(j, i), vid(j, i + 1)); for (int t = 0; t < M; t++) addE(vid(j, A), leafid(j, t)); }
    lab.assign(n, -1); used.assign(m + 1, 0);
    blockMode = getenv("BLOCK") && atoi(getenv("BLOCK"));
    isHub.assign(n, 0); isLeaf.assign(n, 0); leafCnt.assign(n, 0); leafDir.assign(n, 1);
    for (int j = 0; j < K; j++) { isHub[vid(j, A)] = 1; for (int t = 0; t < M; t++) isLeaf[leafid(j, t)] = 1; }
    int L;
    if (mode.rfind("open", 0) == 0) {
        int P = mode.size() > 4 ? atoi(mode.c_str() + 4) : M;           // "openP": only P leaves before the walk
        root(vid(0, A)); place(vid(0, A), 0); L = m;
        for (int t = 0; t < P; t++) place(leafid(0, t), L--);            // leaves at m..m-P+1 (from 0)
        int prevlab = 0;
        for (int i = A - 1; i >= 0; i--) {                                // walk inward; each step forced
            int v = i ? vid(0, i) : 0;
            int x = (prevlab + L <= m && !used[prevlab + L]) ? prevlab + L : prevlab - L;
            if (!place(v, x)) { printf("opening blocked\n"); return 0; }
            prevlab = x; L--;
        }
    } else {
        int t = atoi(mode.c_str() + 1);
        int a = t == 0 ? 0 : vid(0, t), b = t == A ? leafid(0, 0) : vid(0, t + 1);
        root(a); place(a, 0); place(b, m); L = m - 1;
    }
    rec(L);
    const char* st = nodes > cap ? "cap" : (nsol ? "found" : "none");
    printf("K=%d A=%d M=%d mode=%s %s nodes=%lld", K, A, M, mode.c_str(), st, nodes);
    if (wantAll) printf(" solutions=%lld", nsol);
    printf("\n");
    if (nsol) {
        // print per stem: (v1 .. hub ; leaves)
        vector<int> fl(n); for (auto& p : firstSol) fl[p.first] = p.second;
        printf("  centre %d |", fl[0]);
        for (int j = 0; j < K; j++) {
            printf(" (");
            for (int i = 1; i <= A; i++) printf("%d%s", fl[vid(j, i)], i < A ? " " : "");
            vector<int> lv; for (int t = 0; t < M; t++) lv.push_back(fl[leafid(j, t)]); sort(lv.begin(), lv.end());
            printf(" ;"); for (int x : lv) printf(" %d", x); printf(")");
        }
        printf("\n");
        printf("  SOL %d %d %d", K, A, M); for (int v = 0; v < n; v++) printf(" %d", fl[v]); printf("\n");
    }
}
