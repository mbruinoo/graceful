// Referee's own brute-force search for growth placements of S(K,A,M). No symmetry reduction.
// Modes:
//   centre0 K A M : count growth placements with the centre at label 0
//   open    K A M : count growth placements with hub of stem 0 at 0 and its leaves (fixed order) at m..m-M+1
//   walk    K A M : after the opening, enumerate all legal continuations for A steps; print every distinct state
// Counts are of labellings as maps from the (labelled) vertex set; capped by CAP env (0 = none).
#include <bits/stdc++.h>
using namespace std;
int K, A, M, m, nv;
vector<vector<int>> adj;
vector<int> lab, used;
long long cnt = 0, nodes = 0, CAP = 0;
bool stopflag = false;
int stemvert(int s, int p) { return 1 + s * (A + M) + p; }  // p=0..A-1 path (v1..vA), A..A+M-1 leaves
void build() {
    m = K * (A + M); nv = m + 1; adj.assign(nv, {});
    auto add = [&](int a, int b) { adj[a].push_back(b); adj[b].push_back(a); };
    for (int s = 0; s < K; s++) {
        add(0, stemvert(s, 0));
        for (int p = 1; p < A; p++) add(stemvert(s, p - 1), stemvert(s, p));
        for (int l = 0; l < M; l++) add(stemvert(s, A - 1), stemvert(s, A + l));
    }
    lab.assign(nv, -1); used.assign(m + 1, 0);
}
set<vector<int>> walkstates; int walkstop;
void dfs(int L) {
    if (stopflag) return;
    nodes++;
    if (L == walkstop) { walkstates.insert(lab); return; }
    if (L == 0) { cnt++; if (CAP && cnt >= CAP) stopflag = true; return; }
    for (int v = 0; v < nv; v++) {
        if (lab[v] < 0) continue;
        for (int u : adj[v]) {
            if (lab[u] >= 0) continue;
            for (int sg = -1; sg <= 1; sg += 2) {
                int x = lab[v] + sg * L;
                if (x < 0 || x > m || used[x]) continue;
                lab[u] = x; used[x] = 1;
                dfs(L - 1);
                lab[u] = -1; used[x] = 0;
            }
        }
    }
}
int main(int argc, char** argv) {
    string mode = argv[1]; K = atoi(argv[2]); A = atoi(argv[3]); M = atoi(argv[4]);
    if (getenv("CAP")) CAP = atoll(getenv("CAP"));
    build(); walkstop = -1;
    int startL;
    if (mode == "centre0") { lab[0] = 0; used[0] = 1; startL = m; }
    else {
        int hub = stemvert(0, A - 1); lab[hub] = 0; used[0] = 1;
        for (int l = 0; l < M; l++) { lab[stemvert(0, A + l)] = m - l; used[m - l] = 1; }
        startL = m - M;
        if (mode == "walk") walkstop = m - M - A;
    }
    dfs(startL);
    if (mode == "walk") {
        printf("walk K=%d A=%d M=%d states=%zu", K, A, M, walkstates.size());
        for (auto& s : walkstates) {
            printf(" centre=%d path:", s[0]);
            for (int p = A - 2; p >= 0; p--) printf(" %d", s[stemvert(0, p)]);
        }
        printf("\n");
    } else printf("%s K=%d A=%d M=%d count=%lld%s nodes=%lld\n", mode.c_str(), K, A, M, cnt, stopflag ? "+(capped)" : "", nodes);
}
