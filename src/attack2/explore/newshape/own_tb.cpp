// Coordinator's independent exhaustive search for a top block (not derived from topL/tbl.cpp).
// Deal the lengths from the largest (m+N) down to m+1. Each length either opens a new leg (first label = the length)
// or extends an open leg from its tip, up or down, to an unused label in m+1..m+N. Legs with the same target length
// that are unopened are interchangeable, so only one representative is opened.
// Usage: own_tb m l1 l2 ...   prints SAT and the block, or UNSAT, and the node count.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m, N, K; vector<int> tgt, cur, tip; vector<vector<int>> lab; vector<char> used; long long nodes = 0;
bool go(int L) {
    nodes++;
    if (L == m) { for (int i = 0; i < K; i++) if (cur[i] != tgt[i]) return false; return true; }
    // open a new leg with first label L
    if (!used[L]) {
        int lastT = -1;
        for (int i = 0; i < K; i++) if (cur[i] == 0 && tgt[i] != lastT) {
            lastT = tgt[i]; used[L] = 1; cur[i] = 1; tip[i] = L; lab[i].push_back(L);
            if (go(L - 1)) return true;
            lab[i].pop_back(); cur[i] = 0; used[L] = 0;
        }
    }
    for (int i = 0; i < K; i++) if (cur[i] > 0 && cur[i] < tgt[i]) {
        for (int s = -1; s <= 1; s += 2) {
            int y = tip[i] + s * L; if (y < m + 1 || y > m + N || used[y]) continue;
            int old = tip[i]; used[y] = 1; tip[i] = y; cur[i]++; lab[i].push_back(y);
            if (go(L - 1)) return true;
            lab[i].pop_back(); cur[i]--; tip[i] = old; used[y] = 0;
        }
    }
    return false;
}
int main(int c, char** v) {
    m = atoi(v[1]); for (int i = 2; i < c; i++) { tgt.push_back(atoi(v[i])); N += tgt.back(); }
    K = tgt.size(); cur.assign(K, 0); tip.assign(K, 0); lab.assign(K, {}); used.assign(m + N + 2, 0);
    if (go(m + N)) { printf("SAT"); for (auto& l : lab) { printf(" ("); for (int x : l) printf("%d ", x); printf(")"); } printf("\n"); }
    else printf("UNSAT\n");
    printf("nodes %lld\n", nodes);
}
