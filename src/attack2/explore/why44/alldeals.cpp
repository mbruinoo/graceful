// All valid deals of the spider (L, t1, t2, ...) for L in [L0, L1].
// Deal-order DFS (same method as referee_spiral_VV/dealsearch.cpp, written again
// here so that every deal is printed).  Leg 0 is the long leg.
//
// Usage: alldeals L0 L1 t1 [t2 ...]
// Output, one line per deal:
//   L m | longleg: p1 p2 ... pL | leg1: ... | leg2: ...
// and a line "L m count" after each L ("# L m count nodes").
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int k, m;
vector<int> len, cap, tip;
vector<char> used;
vector<vector<int>> path;
long long cnt, nodes;
int Lcur;
void dfs(int d) {
    nodes++;
    if (d == 0) {
        cnt++;
        printf("%d %d", Lcur, m);
        for (int i = 0; i < k; i++) {
            printf(" |");
            for (int x : path[i]) printf(" %d", x);
        }
        printf("\n");
        return;
    }
    for (int i = 0; i < k; i++) {
        if (cap[i] == 0) continue;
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
        }
    }
}
int main(int argc, char** argv) {
    int L0 = atoi(argv[1]), L1 = atoi(argv[2]);
    vector<int> T;
    for (int a = 3; a < argc; a++) T.push_back(atoi(argv[a]));
    for (int L = L0; L <= L1; L++) {
        Lcur = L;
        len.assign(1, L);
        for (int t : T) len.push_back(t);
        k = len.size(); m = 0;
        for (int x : len) m += x;
        cap = len; tip.assign(k, 0); used.assign(m + 1, 0); used[0] = 1;
        path.assign(k, vector<int>());
        cnt = nodes = 0;
        dfs(m);
        printf("# %d %d %lld %lld\n", L, m, cnt, nodes);
        fflush(stdout);
    }
}
