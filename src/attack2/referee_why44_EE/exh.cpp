// Referee EE: independent exhaustive enumeration of ALL valid deals of the
// spider (L,2,1), by a different method from alldeals.cpp.
//
// Enumerate the short legs first: leaf a, 2-leg 0->b->c with e=|c-b|<b, a,b,e
// distinct.  The long leg's lengths are then forced: {1..m}\{a,b,e} in
// decreasing order.  DFS over the sign of each step (labels unused, in 0..m).
// For each L print: # L m deals nonalternating maxD_of_first_turn
// A deal is "alternating" if its long leg goes up, down, up, ...
//
// Usage: exh L0 L1
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
static int m, Llen;
static vector<int> lens;     // long-leg lengths, decreasing
static vector<char> used;
static long long deals, nonalt;
static int path[100000];
static int maxTurnD;
static void dfs(int i, int pos) {
    if (i == Llen) {
        deals++;
        bool alt = true; int turnD = 0;
        for (int k = 1; k < Llen; k++) {
            int s1 = path[k] - path[k - 1], s2 = path[k + 1] - path[k];
            if ((s1 > 0) == (s2 > 0)) { alt = false; turnD = abs(s1); break; }
        }
        if (!alt) { nonalt++; if (turnD > maxTurnD) maxTurnD = turnD; }
        return;
    }
    int d = lens[i];
    for (int s = -1; s <= 1; s += 2) {
        int y = pos + s * d;
        if (y < 0 || y > m || used[y]) continue;
        used[y] = 1; path[i + 1] = y;
        dfs(i + 1, y);
        used[y] = 0;
    }
}
int main(int argc, char** argv) {
    int L0 = atoi(argv[1]), L1 = atoi(argv[2]);
    for (int L = L0; L <= L1; L++) {
        m = L + 3; Llen = L; deals = nonalt = 0; maxTurnD = 0;
        used.assign(m + 1, 0);
        for (int b = 2; b <= m; b++)
            for (int c = 1; c <= m; c++) {
                if (c == b) continue;
                int e = abs(c - b);
                if (e >= b) continue;
                for (int a = 1; a <= m; a++) {
                    if (a == b || a == c || a == e || b == e) continue;
                    lens.clear();
                    for (int x = m; x >= 1; x--) if (x != a && x != b && x != e) lens.push_back(x);
                    // quick necessary check: the first length must fit from 0
                    used[0] = used[a] = used[b] = used[c] = 1;
                    path[0] = 0;
                    dfs(0, 0);
                    used[0] = used[a] = used[b] = used[c] = 0;
                }
            }
        printf("# %d %d %lld %lld %d\n", L, m, deals, nonalt, maxTurnD);
        fflush(stdout);
    }
}
