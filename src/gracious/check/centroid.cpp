// Which sizes n (21 <= edges <= 345 and more) have a centroid-rooted tree with no downward listed piece?
// Input (from centroid.py): the automaton of check_b.py.  Exact existence DP over sets of sizes.
#include <bits/stdc++.h>
using namespace std;
const int M = 400;
int main(int argc, char** argv) {
    int maxedges = argc > 1 ? atoi(argv[1]) : 345;
    int ns, nk, nt; if (!(cin >> ns >> nk >> nt)) return 1;
    vector<int> fin(ns), rootok(ns);
    for (int i = 0; i < ns; i++) cin >> fin[i] >> rootok[i];
    vector<vector<pair<int,int>>> tr(nk);
    for (int i = 0; i < nt; i++) { int s, k, t; cin >> s >> k >> t; tr[k].push_back({s, t}); }
    vector<bitset<M>> A(ns); A[0][0] = 1;          // A[state][total nodes of children]
    // first way each (state,total) was reached: (previous state, child kind, child size)
    vector<array<int,3>> how((size_t)ns * M, {-1,-1,-1});
    vector<vector<int>> treeState(nk, vector<int>(M, -1));   // a state finishing to kind at size s
    int maxn = maxedges + 1; vector<int> alive; 
    for (int h = 1; h <= maxn / 2; h++) {
        vector<char> has(nk, 0);
        for (int s = 0; s < ns; s++) if (fin[s] >= 0 && A[s][h-1]) { has[fin[s]] = 1; if (treeState[fin[s]][h] < 0) treeState[fin[s]][h] = s; }
        bool changed = true;
        while (changed) {
            changed = false;
            for (int k = 0; k < nk; k++) if (has[k])
                for (auto& pr : tr[k]) {
                    int s = pr.first, t = pr.second;
                    bitset<M> add = (A[s] << h) & ~A[t];
                    if (add.none()) continue;
                    for (int x = h; x < M; x++) if (add[x]) how[(size_t)t * M + x] = {s, k, h};
                    A[t] |= add; changed = true;
                }
        }
        for (int n = 2*h; n <= 2*h+1 && n <= maxn; n++) {
            for (int s = 0; s < ns; s++) if (rootok[s] && A[s][n-1]) {
                alive.push_back(n);
                // witness as parent list
                vector<int> par = {-1};
                function<void(int,int,int)> build = [&](int st, int total, int at) {
                    while (total > 0) {
                        auto w = how[(size_t)st * M + total];
                        int c = par.size(); par.push_back(at);
                        build(treeState[w[1]][w[2]], w[2] - 1, c);
                        total -= w[2]; st = w[0];
                    }
                };
                build(s, n-1, 0);
                printf("WIT %d", n); for (int p : par) printf(" %d", p); printf("\n");
                break;
            }
        }
    }
    // --- all larger trees: children of size >= H are only counted ("large") ---
    {
        const int H = (argc > 2 ? atoi(argv[2]) : 100), T = 2*H;   // needs 2H <= maxedges
        assert(2*H <= maxn - 1 && H < M);
        vector<int> big(nk, 0); int nbig; cin >> nbig; for (int i = 0; i < nbig; i++) { int k; cin >> k; big[k] = 1; }
        // bit (L*(T+1)+s): L = number of large children (capped 2), s = nodes in small children (capped T)
        typedef bitset<3*(2*M+1)> B;
        vector<B> C(ns); C[0][0] = 1;
        vector<vector<char>> exists(H, vector<char>(nk, 0));
        for (int h = 1; h < H; h++) for (int s = 0; s < ns; s++) if (fin[s] >= 0 && A[s][h-1]) exists[h][fin[s]] = 1;
        bool changed = true; int rounds = 0;
        while (changed) {
            changed = false; rounds++;
            for (int k = 0; k < nk; k++)
                for (auto& pr : tr[k]) {
                    int s = pr.first, t = pr.second;
                    if (C[s].none()) continue;
                    B add;
                    for (int L = 0; L < 3; L++) for (int x = 0; x <= T; x++) if (C[s][L*(T+1)+x]) {
                        for (int h = 1; h < H; h++) if (exists[h][k]) add[L*(T+1)+min(T,x+h)] = 1;
                        if (big[k]) add[min(2,L+1)*(T+1)+x] = 1;
                    }
                    add &= ~C[t];
                    if (add.any()) { C[t] |= add; changed = true; }
                }
        }
        int a = 0, b = 0, c0 = 0;
        for (int s = 0; s < ns; s++) if (rootok[s]) {
            for (int x = 0; x <= T; x++) { a |= C[s][2*(T+1)+x]; if (x >= H-1) b |= C[s][(T+1)+x]; }
            c0 |= C[s][T];
        }
        printf("LARGE %d %d %d %d %d\n", H, a, b, c0, rounds);
    }
    printf("ALIVE %zu", alive.size()); for (int n : alive) printf(" %d", n-1); printf("\n");
}
