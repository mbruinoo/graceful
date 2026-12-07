// Referee brute force: least number of leaves a for k forks at offset m.
// Definition: labels of arm vertices are exactly m+1..m+N (N = 3k+a), all N edge lengths
// (root edges to hub 0 included) exactly m+1..m+N.  By the reduction, root/leaf edges have
// length = label, so we need: non-root lengths |R-u|,|R-v| = the set of child labels.
// Search: the smallest unassigned label is a leaf, a root, or a child (canonical, no symmetry).
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m, k, a, N, lo, hi;
int role[64];      // 0 unassigned, 1 leaf, 2 root, 3 child
bool isLen[64];
int forksLeft, leavesLeft;
vector<int> sol;
bool okLen(int l) { return l >= lo && l <= hi && !isLen[l] && role[l] != 1 && role[l] != 2; }
bool dfs() {
    int t = lo; while (t <= hi && role[t]) t++;
    if (t > hi) return forksLeft == 0 && leavesLeft == 0;
    if (leavesLeft && !isLen[t]) { role[t] = 1; leavesLeft--; if (dfs()) return true; role[t] = 0; leavesLeft++; }
    if (!forksLeft) return false;
    // fork containing t: (R,u,v) with t in it
    for (int R = lo; R <= hi; R++) {
        if (role[R] || isLen[R]) continue;
        for (int u = lo; u <= hi; u++) {
            if (u == R || role[u]) continue;
            for (int v = u + 1; v <= hi; v++) {
                if (v == R || role[v]) continue;
                if (R != t && u != t && v != t) continue;
                int l1 = abs(R - u), l2 = abs(R - v);
                if (l1 == l2) continue;
                role[R] = 2; role[u] = 3; role[v] = 3;
                if (okLen(l1)) { isLen[l1] = true;
                    if (okLen(l2)) { isLen[l2] = true; forksLeft--;
                        if (dfs()) { sol.push_back(R); sol.push_back(u); sol.push_back(v); return true; }
                        forksLeft++; isLen[l2] = false; }
                    isLen[l1] = false; }
                role[R] = role[u] = role[v] = 0;
            }
        }
    }
    return false;
}
int main(int argc, char** argv) {
    int M = atoi(argv[1]), K = atoi(argv[2]);
    for (m = 0; m <= M; m++) for (k = 1; k <= K; k++) {
        for (a = 0;; a++) {
            N = 3 * k + a; lo = m + 1; hi = m + N;
            for (int i = 0; i < 64; i++) role[i] = 0, isLen[i] = false;
            forksLeft = k; leavesLeft = a; sol.clear();
            if (dfs()) {
                int pred = 0; while (!((k + 2 * pred >= 2 * m + 1) && (k % 2 || k + 2 * pred >= 2 * m + 2))) pred++;
                printf("m=%d k=%d a_min=%d F2=%d %s  forks:", m, k, a, pred, a == pred ? "OK" : "MISMATCH");
                for (size_t i = 0; i < sol.size(); i += 3) printf(" %d;%d,%d", sol[i], sol[i + 1], sol[i + 2]);
                printf("\n"); fflush(stdout);
                break;
            }
        }
    }
}
