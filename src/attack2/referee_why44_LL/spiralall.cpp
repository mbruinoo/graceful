// Referee LL: every spiral deal of (L,2,1) for m in [M0,M1], by brute force over all
// triples (a,b,c), each candidate verified by building the spiral walk from the definition.
// Prints "m a b c" per deal to stdout and a summary to stderr.
// Usage: ./spiralall M0 M1 > deals.txt
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;

int main(int argc, char** argv) {
    int M0 = atoi(argv[1]), M1 = atoi(argv[2]);
    long long tot = 0;
    vector<int> X, lens;
    vector<char> seen;
    for (int m = M0; m <= M1; m++) {
        int cnt = 0;
        for (int a = 1; a <= m; a++)
            for (int b = 1; b <= m; b++) {
                if (b == a) continue;
                for (int e = 1; e < b; e++) {
                    if (e == a) continue;
                    for (int sg = -1; sg <= 1; sg += 2) {
                        int c = b + sg * e;
                        if (c < 1 || c > m || c == a) continue;
                        // quick necessary test: long leg lengths = {1..m}\{a,b,e}; first = largest
                        int d1 = m;
                        while (d1 == a || d1 == b || d1 == e) d1--;
                        // spiral: 0, max X, ...; max X must equal d1
                        int mx = m;
                        while (mx == a || mx == b || mx == c) mx--;
                        if (mx != d1) continue;
                        X.clear();
                        for (int x = 0; x <= m; x++)
                            if (x != a && x != b && x != c) X.push_back(x);
                        int i = 0, j = X.size() - 1, prev = X[i++];
                        bool up = true, ok = true;
                        seen.assign(m + 1, 0);
                        seen[a] = seen[b] = seen[e] = 1;
                        int last = 1 << 30;
                        while (i <= j) {
                            int nx = up ? X[j--] : X[i++];
                            int l = abs(nx - prev);
                            if (l >= last || seen[l]) { ok = false; break; }
                            seen[l] = 1; last = l; prev = nx; up = !up;
                        }
                        if (!ok) continue;
                        printf("%d %d %d %d\n", m, a, b, c);
                        cnt++;
                    }
                }
            }
        tot += cnt;
        fprintf(stderr, "m=%d spiral deals %d\n", m, cnt);
    }
    fprintf(stderr, "total %lld\n", tot);
}
