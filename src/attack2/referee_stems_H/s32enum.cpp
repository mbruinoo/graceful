// Referee H: own enumerator of growth placements of S(3,2,M), one per
// automorphism orbit (canonical augmentation: a new vertex is always the
// first unplaced member of its sibling class, whose branches are isomorphic).
//
//   g++ -O2 -o /tmp/.../s32enum s32enum.cpp && ./s32enum M
//   ./s32enum M brute   (M=1 only: all labellings, labelled count)
//
// Prints: orbit count, labelled count (sum of class-size products) vs
// orbits*|Aut|, opening table, natural-opening count, min over placements of
// the max number of runs of unused labels during growth, the one-run
// placements, and whether Rule U / Rule E (or mirrors) occur.
#include <bits/stdc++.h>
using namespace std;

int M, m, N;
vector<vector<int>> adj;
vector<int> type_;           // 0 centre 1 mid 2 hub 3 leaf
vector<int> lab, vat;        // lab[v], vat[label]
long double labelled = 0;
long long orbits = 0;
map<string, long long> opening;
long long natural = 0;
int minmaxruns = INT_MAX;
vector<vector<int>> oneRun;  // labellings with max runs 1
set<vector<int>> allCanon;

int runsNow() {
    int r = 0; bool prev = false;
    for (int x = 0; x <= m; x++) { bool u = vat[x] < 0; if (u && !prev) r++; prev = u; }
    return r;
}

// canonical form: centre label, then stems (mid,hub,sorted leaves) sorted
vector<int> canon(const vector<int>& L) {
    vector<vector<int>> st;
    for (int i = 1; i <= 3; i++) {
        vector<int> s = {L[i], L[3 + i]};
        vector<int> lv;
        for (int w : adj[3 + i]) if (type_[w] == 3) lv.push_back(L[w]);
        sort(lv.begin(), lv.end());
        s.insert(s.end(), lv.begin(), lv.end());
        st.push_back(s);
    }
    sort(st.begin(), st.end());
    vector<int> c = {L[0]};
    for (auto& s : st) c.insert(c.end(), s.begin(), s.end());
    return c;
}
vector<int> mirror(const vector<int>& L) { vector<int> R(L); for (auto& x : R) x = m - x; return R; }

string tname(int t) { const char* n[] = {"centre", "mid", "hub", "leaf"}; return n[t]; }

void record(int maxruns) {
    orbits++;
    vector<int> c = canon(lab);
    if (allCanon.count(c)) { fprintf(stderr, "DUPLICATE\n"); exit(1); }
    allCanon.insert(c);
    int v0 = vat[0], vm = vat[m];
    string key = tname(type_[v0]) + "@0," + tname(type_[vm]) + "@m";
    // adjacency of v0 and vm
    bool adjacent = find(adj[v0].begin(), adj[v0].end(), vm) != adj[v0].end();
    key += adjacent ? "(adj)" : "";
    opening[key]++;
    // natural opening: a hub at 0 with all its leaves on m-M+1..m, or mirror
    for (int end = 0; end < 2; end++) {
        int h = end == 0 ? vat[0] : vat[m];
        if (type_[h] != 2) continue;
        bool all = true;
        for (int w : adj[h]) if (type_[w] == 3) {
            int l = end == 0 ? lab[w] : m - lab[w];
            if (l < m - M + 1) all = false;
        }
        if (all) natural++;
    }
    minmaxruns = min(minmaxruns, maxruns);
    if (maxruns == 1) oneRun.push_back(lab);
}

void rec(int L, int maxruns, long double weight) {
    if (L == 0) { labelled += weight; record(maxruns); return; }
    for (int v = 0; v < N; v++) {
        if (lab[v] < 0) continue;
        for (int s = -1; s <= 1; s += 2) {
            int b = lab[v] + s * L;
            if (b < 0 || b > m || vat[b] >= 0) continue;
            // sibling classes of unplaced neighbours: by type
            for (int t = 0; t < 4; t++) {
                int first = -1, cnt = 0;
                for (int w : adj[v]) if (type_[w] == t && lab[w] < 0) { if (first < 0) first = w; cnt++; }
                if (first < 0) continue;
                lab[first] = b; vat[b] = first;
                int r = runsNow();
                rec(L - 1, max(maxruns, r), weight * cnt);
                lab[first] = -1; vat[b] = -1;
            }
        }
    }
}

int main(int argc, char** argv) {
    M = atoi(argv[1]);
    bool brute = argc > 2 && string(argv[2]) == "brute";
    m = 3 * M + 6; N = m + 1;
    adj.assign(N, {}); type_.assign(N, 3);
    auto E = [&](int a, int b) { adj[a].push_back(b); adj[b].push_back(a); };
    type_[0] = 0;
    for (int i = 1; i <= 3; i++) { type_[i] = 1; type_[3 + i] = 2; E(0, i); E(i, 3 + i); }
    int nx = 7;
    for (int i = 1; i <= 3; i++) for (int j = 0; j < M; j++) E(3 + i, nx++);
    if (brute) {
        // all labellings: check graceful + growth via heap form at label 0
        vector<int> p(N); iota(p.begin(), p.end(), 0);
        long long cnt = 0;
        do {
            vector<char> seen(m + 1, 0); bool ok = true;
            for (int a = 0; a < N && ok; a++) for (int b : adj[a]) if (a < b) {
                int d = abs(p[a] - p[b]); if (seen[d]) { ok = false; break; } seen[d] = 1; }
            if (!ok) continue;
            int root = find(p.begin(), p.end(), 0) - p.begin();
            // heap check
            vector<tuple<int,int,int>> st = {{root, -1, INT_MAX}};
            while (!st.empty() && ok) { auto [v, par, pl] = st.back(); st.pop_back();
                for (int w : adj[v]) if (w != par) { int d = abs(p[v] - p[w]); if (d >= pl) { ok = false; break; } st.push_back({w, v, d}); } }
            if (ok) cnt++;
        } while (next_permutation(p.begin(), p.end()));
        printf("brute M=%d labelled growth placements %lld\n", M, cnt);
        return 0;
    }
    lab.assign(N, -1); vat.assign(m + 1, -1);
    int leaf4 = -1; for (int w : adj[4]) if (type_[w] == 3) { leaf4 = w; break; }
    // oriented edge orbits, with the number of oriented edges in each orbit
    vector<tuple<int,int,int>> starts = {{0, 1, 3}, {1, 0, 3}, {1, 4, 3}, {4, 1, 3}, {4, leaf4, 3 * M}, {leaf4, 4, 3 * M}};
    for (auto [a, b, w] : starts) {
        lab[a] = 0; vat[0] = a; lab[b] = m; vat[m] = b;
        rec(m - 1, runsNow(), w);
        lab[a] = lab[b] = -1; vat[0] = vat[m] = -1;
    }
    long double aut = 6; for (int i = 1; i <= M; i++) aut *= powl(i, 3);
    printf("M=%d m=%d orbits=%lld labelled=%.0Lf orbits*|Aut|=%.0Lf\n", M, m, orbits, labelled, orbits * aut);
    for (auto& [k, c] : opening) printf("  opening %-26s %lld\n", k.c_str(), c);
    printf("  natural opening (hub at an end, all its leaves next to it at that end): %lld\n", natural);
    printf("  min over placements of max runs: %d; one-run placements: %zu\n", minmaxruns, oneRun.size());
    // mirror closure
    long long notclosed = 0;
    for (auto& c : allCanon) {
        // rebuild a labelling from canon is awkward; instead mirror canon directly
        vector<int> r(c); for (auto& x : r) x = m - x;
        // re-canonicalise: centre, then 3 stems of length M+2 with leaves sorted
        vector<vector<int>> st;
        for (int i = 0; i < 3; i++) { vector<int> s(r.begin() + 1 + i * (M + 2), r.begin() + 1 + (i + 1) * (M + 2)); sort(s.begin() + 2, s.end()); st.push_back(s); }
        sort(st.begin(), st.end());
        vector<int> cc = {r[0]}; for (auto& s : st) cc.insert(cc.end(), s.begin(), s.end());
        if (!allCanon.count(cc)) notclosed++;
    }
    printf("  canonical forms not closed under mirror: %lld\n", notclosed);
    // Rule U and Rule E membership
    auto build = [&](int c, vector<pair<int,int>> mh, vector<vector<int>> lv) {
        vector<int> L(N, -1); L[0] = c; int nx = 7;
        for (int i = 0; i < 3; i++) { L[1 + i] = mh[i].first; L[4 + i] = mh[i].second; for (int x : lv[i]) L[nx++] = x; }
        return canon(L); };
    if (M >= 2) {
        vector<int> a, b, cc;
        for (int x = 6; x <= 2 * M + 2; x += 2) a.push_back(x); a.push_back(m - 4);
        b.push_back(1); for (int x = 2 * M + 4; x <= 3 * M + 1; x++) b.push_back(x); b.push_back(m - 2);
        for (int x = 5; x <= 2 * M + 3; x += 2) cc.push_back(x);
        auto U = build(0, {{m, 2}, {m - 1, 3}, {m - 3, 4}}, {a, b, cc});
        printf("  Rule U found: %d\n", (int)allCanon.count(U));
    }
    if (M % 2 == 0) {
        int x = M / 2 + 2; vector<int> X, Y, Z;
        for (int l = m - M + 2; l <= m; l++) X.push_back(l); X.push_back(x);
        for (int l = 3; l <= M + 3; l++) if (l != x) Y.push_back(l);
        for (int l = M + 5; l <= m - M - 2; l++) Z.push_back(l);
        auto Ec = build(1, {{m - M + 1, 0}, {m - M, M + 4}, {m - M - 1, 2}}, {X, Y, Z});
        printf("  Rule E found: %d\n", (int)allCanon.count(Ec));
        for (auto& L : oneRun) {
            auto c = canon(L), r = canon(mirror(L));
            printf("  one-run placement is Rule E: %d, mirror of Rule E: %d\n", c == Ec, r == Ec);
        }
    }
}
