// Referee C: own exhaustive growth-placement search for S(3,2,M), from the definition.
// Vertices: 0 centre, 1..3 mids, 4..6 hubs, leaves 7+i*M+j (leaf j of hub i).
// Leaves of one hub are placed in index order (so leaf permutations are quotiented out);
// stems are labelled, so (count / 6) = count up to tree automorphism.
// Usage: ./s32ref M [nat]
//   no 'nat': enumerate all growth placements; print total/6, opening classes, min max-runs,
//             count with a hub at 0 and all its M leaves on the top labels (natural opening, j=M),
//             and count of one-run placements.
//   'nat'   : only search extensions of the natural opening (hub of stem 0 at 0, its M leaves
//             on m..m-M+1); print number of completions (stems 1,2 labelled).
#include <bits/stdc++.h>
using namespace std;
int M, m, NV;
vector<int> lab, pos;
vector<vector<int>> adj;
bool natmode = false;
long long total = 0, natcount = 0, onerun = 0;
int minmaxrun = 1e9;
map<string, long long> opening;
int nextleaf[3];
int typ(int v) { return v == 0 ? 0 : (v <= 3 ? 1 : (v <= 6 ? 2 : 3)); }
int stemof(int v) { if (v == 0) return -1; if (v <= 3) return v - 1; if (v <= 6) return v - 4; return (v - 7) / M; }
int curmaxrun = 0;
int runs() {
    int r = 0; bool prev = false;
    for (int x = 0; x <= m; x++) { bool c = pos[x] < 0; if (c && !prev) r++; prev = c; }
    return r;
}
void place(int v, int b) { lab[v] = b; pos[b] = v; if (typ(v) == 3) nextleaf[stemof(v)]++; }
void unplace(int v) { pos[lab[v]] = -1; lab[v] = -1; if (typ(v) == 3) nextleaf[stemof(v)]--; }
// unseen neighbours of u, with leaf canonicalisation
void candidates(int u, vector<int>& out) {
    out.clear();
    for (int w : adj[u]) {
        if (lab[w] >= 0) continue;
        if (typ(w) == 3) {
            int i = stemof(w);
            int want = 7 + i * M + nextleaf[i];
            if (w != want) continue;
        }
        out.push_back(w);
    }
}
void record() {
    total++;
    // natural opening: some hub at 0 with all M leaves at m-M+1..m
    int h = pos[0];
    if (typ(h) == 2) {
        bool ok = true;
        for (int x = m - M + 1; x <= m; x++) { int v = pos[x]; if (typ(v) != 3 || adj[v][0] != h) ok = false; }
        if (ok) natcount++;
    }
    string key = to_string(typ(pos[0])) + "@0," + to_string(typ(pos[m])) + "@m";
    if (typ(pos[0]) == 2 && typ(pos[m]) == 1) key += (stemof(pos[0]) == stemof(pos[m])) ? "(own mid)" : "(other mid)";
    if (typ(pos[0]) == 2 && typ(pos[m]) == 3) key += (stemof(pos[0]) == stemof(pos[m])) ? "(own leaf)" : "(other leaf)";
    opening[key]++;
    minmaxrun = min(minmaxrun, curmaxrun);
    if (curmaxrun == 1) onerun++;
}
void rec(int L) {
    if (L == 0) { record(); return; }
    // collect seen vertices
    vector<int> cand;
    for (int u = 0; u < NV; u++) {
        if (lab[u] < 0) continue;
        int a = lab[u];
        for (int s = -1; s <= 1; s += 2) {
            int b = a + s * L;
            if (b < 0 || b > m || pos[b] >= 0) continue;
            candidates(u, cand);
            for (int v : cand) {
                if (natmode && L >= m - M + 1) {
                    // must be hub of stem 0 (at 0) to its leaf at label L
                    if (!(u == 4 && typ(v) == 3 && b == L)) continue;
                }
                place(v, b);
                int saved = curmaxrun;
                curmaxrun = max(curmaxrun, runs());
                rec(L - 1);
                curmaxrun = saved;
                unplace(v);
            }
        }
    }
}
int main(int argc, char** argv) {
    M = atoi(argv[1]); natmode = (argc > 2 && string(argv[2]) == "nat");
    m = 3 * M + 6; NV = m + 1;
    adj.assign(NV, {});
    auto addE = [&](int a, int b) { adj[a].push_back(b); adj[b].push_back(a); };
    for (int i = 0; i < 3; i++) { addE(0, 1 + i); addE(1 + i, 4 + i); for (int j = 0; j < M; j++) addE(4 + i, 7 + i * M + j); }
    lab.assign(NV, -1); pos.assign(m + 1, -1);
    // first edge: every tree edge, both orientations, leaf canonical (leaf j=0 only)
    for (int a = 0; a < NV; a++) for (int b : adj[a]) {
        if (typ(a) == 3 && (a - 7) % M != 0) continue;
        if (typ(b) == 3 && (b - 7) % M != 0) continue;
        if (natmode && !(a == 4 && b == 7)) continue;
        place(a, 0); place(b, m);
        curmaxrun = runs();
        rec(m - 1);
        unplace(b); unplace(a);
    }
    if (natmode) {
        printf("M=%d natural-opening completions (stem 0 fixed, stems 1,2 labelled): %lld\n", M, total);
        return 0;
    }
    printf("M=%d total(labelled stems)=%lld  up-to-aut=%lld  natural(j=M, labelled)=%lld  minMaxRuns=%d  oneRun(labelled)=%lld\n",
           M, total, total / 6, natcount, minmaxrun, onerun);
    for (auto& kv : opening) printf("   opening %s : %lld (/6=%lld)\n", kv.first.c_str(), kv.second, kv.second / 6);
}
