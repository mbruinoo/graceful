// Nearest graceful line. Input: m (dots), m-1 edges "a b", then m start slots (dot i on slot s_i).
// Searches for a graceful line of the tree that leaves as many dots as possible on their start slots.
// Output: the fewest moved dots found (an upper bound on the true minimum) and that line.
// usage: leafnear ITERS RESTARTS SEED < instance
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <cmath>
using namespace std;
int main(int argc, char** argv) {
    long long iters = atoll(argv[1]); int restarts = atoi(argv[2]); unsigned seed = atoi(argv[3]);
    int m; if (scanf("%d", &m) != 1) return 1;
    vector<vector<int>> adj(m); vector<int> s0(m);
    for (int i = 0; i < m - 1; i++) { int a, b; scanf("%d %d", &a, &b); adj[a].push_back(b); adj[b].push_back(a); }
    for (int i = 0; i < m; i++) scanf("%d", &s0[i]);
    mt19937 rng(seed); uniform_real_distribution<double> U(0, 1);
    int best = m + 1; vector<int> bestS;
    for (int r = 0; r < restarts; r++) {
        double lam = 2.0 + r % 4;                      // weight of one repeated number against one moved dot
        vector<int> s = s0, cnt(m, 0); int rep = 0, disp = 0;
        for (int a = 0; a < m; a++) for (int b : adj[a]) if (a < b) { int d = abs(s[a] - s[b]); if (cnt[d]++) rep++; }
        for (long long it = 0; it < iters; it++) {
            double T = 1.2 * pow(0.03 / 1.2, (double)it / iters);
            int a = rng() % m, b = rng() % m; if (a == b) continue;
            int rep2 = rep;
            auto rem = [&](int x, int y) { int d = abs(s[x] - s[y]); if (--cnt[d]) rep2--; };
            auto add = [&](int x, int y) { int d = abs(s[x] - s[y]); if (cnt[d]++) rep2++; };
            for (int w : adj[a]) rem(a, w);
            for (int w : adj[b]) if (w != a) rem(b, w);
            int da = (s[a] != s0[a]) + (s[b] != s0[b]);
            swap(s[a], s[b]);
            int db = (s[a] != s0[a]) + (s[b] != s0[b]);
            for (int w : adj[a]) add(a, w);
            for (int w : adj[b]) if (w != a) add(b, w);
            double delta = lam * (rep2 - rep) + (db - da);
            if (delta <= 0 || U(rng) < exp(-delta / T)) {
                rep = rep2; disp += db - da;
                if (rep == 0 && disp < best) { best = disp; bestS = s; }
            } else {
                for (int w : adj[a]) { int d = abs(s[a] - s[w]); cnt[d]--; }
                for (int w : adj[b]) if (w != a) { int d = abs(s[b] - s[w]); cnt[d]--; }
                swap(s[a], s[b]);
                for (int w : adj[a]) { int d = abs(s[a] - s[w]); cnt[d]++; }
                for (int w : adj[b]) if (w != a) { int d = abs(s[b] - s[w]); cnt[d]++; }
            }
        }
    }
    if (best > m) { printf("none\n"); return 0; }
    printf("%d\n", best); for (int x : bestS) printf("%d ", x); printf("\n");
}
