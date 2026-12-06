// Referee VV: exhaustive search for valid deals of a spider, written from the
// definition in README §13 (no code from the repo).
//
// Usage: dealsearch [-a] l1 l2 ... lk
//   prints the number of valid deals (or the first one, without -a: stops at first)
//
// Definition searched: m = l1+...+lk, labels 0..m, centre at 0.  The numbers
// m, m-1, ..., 1 are handed out in that order; each goes to a leg that still
// needs numbers, and moves that leg's tip (initially 0) up or down by the number.
// Valid iff every label reached lies in [0,m] and no label is visited twice.
//
// Completeness: the DFS below branches, at number d, over every leg with
// remaining capacity and both directions; it rejects a branch only if the new
// label is outside [0,m] or already used.  Both rejections are forced by the
// definition and are irreversible (labels are never un-used along a branch).
// So every valid deal is a root-to-leaf path of the DFS, and conversely every
// leaf at d = 0 is a valid deal (m+1 distinct labels in 0..m are all of them).
// Symmetry: legs of equal length that are both still untouched (tip 0, full
// capacity) are interchangeable; we only allow the first of such a class to be
// started.  This identifies deals up to permuting equal legs, so the count is
// of deals modulo that permutation, and existence is unaffected.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std;
int k, m;
vector<int> len, cap, tip;
vector<char> used;
vector<vector<int>> path;
long long cnt = 0, nodes = 0;
bool all = false;
void dfs(int d) {
    nodes++;
    if (d == 0) {
        cnt++;
        if (cnt == 1) {
            printf("deal:");
            for (int i = 0; i < k; i++) {
                printf(" [");
                for (size_t j = 0; j < path[i].size(); j++) printf("%s%d", j ? " " : "", path[i][j]);
                printf("]");
            }
            printf("\n");
        }
        return;
    }
    for (int i = 0; i < k; i++) {
        if (cap[i] == 0) continue;
        // symmetry: an untouched leg may be started only if no earlier untouched leg of equal length
        if (cap[i] == len[i]) {
            bool skip = false;
            for (int j = 0; j < i; j++)
                if (len[j] == len[i] && cap[j] == len[j]) { skip = true; break; }
            if (skip) continue;
        }
        for (int s = -1; s <= 1; s += 2) {
            int y = tip[i] + s * d;
            if (y < 0 || y > m || used[y]) continue;
            int old = tip[i];
            used[y] = 1; tip[i] = y; cap[i]--; path[i].push_back(y);
            dfs(d - 1);
            used[y] = 0; tip[i] = old; cap[i]++; path[i].pop_back();
            if (!all && cnt) return;
        }
    }
}
int main(int argc, char** argv) {
    int a = 1;
    if (argc > 1 && !strcmp(argv[1], "-a")) { all = true; a = 2; }
    for (; a < argc; a++) len.push_back(atoi(argv[a]));
    k = len.size(); m = 0;
    for (int x : len) m += x;
    cap = len; tip.assign(k, 0); used.assign(m + 1, 0); used[0] = 1;
    path.assign(k, vector<int>());
    dfs(m);
    printf("legs");
    for (int x : len) printf(" %d", x);
    printf("  m=%d  deals(%s)=%lld  nodes=%lld\n", m, all ? "all" : "stop-at-first", cnt, nodes);
}
