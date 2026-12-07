// Conjecture U test by local search (finds witnesses only; "unknown" is inconclusive).
// Given a tree S and a leaf v: look for a graceful labelling in which v is removable
// (Lemma LR: the edges passing strictly over v are exactly the edges longer than v's own edge).
// State: a bijection vertices -> 0..m. Cost = (missing edge lengths) + (edges on the wrong side of the LR rule).
// Move: swap the labels of two vertices; simulated annealing with restarts.
// stdin lines "v n u1 w1 ...";  output "v n yes|unknown restarts [labels]";  usage: ./urem_sa [seconds per line, default 20] [seed]
#include <bits/stdc++.h>
using namespace std;
int n, m, v, w; vector<pair<int,int>> E; int lab[128], cntD[128];
int cost() { for (int d = 0; d <= m; d++) cntD[d] = 0; int X = lab[v], R = abs(lab[v] - lab[w]), bad = 0;
    for (auto &e : E) { int a = lab[e.first], b = lab[e.second], d = abs(a - b); cntD[d]++; if (e.first == v || e.second == v) continue; int lo = min(a, b), hi = max(a, b); if ((lo < X && X < hi) != (d > R)) bad++; }
    int miss = 0; for (int d = 1; d <= m; d++) if (!cntD[d]) miss++; return miss + bad; }
int main(int argc, char **argv) {
    double secs = argc > 1 ? atof(argv[1]) : 20; mt19937 rng(argc > 2 ? atoi(argv[2]) : 1); string line;
    while (getline(cin, line)) { istringstream is(line); if (!(is >> v >> n)) continue; m = n - 1; E.clear(); int a, b; w = -1; while (is >> a >> b) { E.push_back({a, b}); if (a == v) w = b; if (b == v) w = a; }
        clock_t t0 = clock(); bool ok = false; long restarts = 0; uniform_real_distribution<double> U(0, 1);
        while (!ok && double(clock() - t0) / CLOCKS_PER_SEC < secs) { restarts++; vector<int> p(n); iota(p.begin(), p.end(), 0); shuffle(p.begin(), p.end(), rng); for (int i = 0; i < n; i++) lab[i] = p[i];
            int c = cost(); double T = 1.0; for (long it = 0; it < 400000 && c > 0; it++) { int i = rng() % n, j = rng() % n; if (i == j) continue; swap(lab[i], lab[j]); int c2 = cost();
                if (c2 <= c || U(rng) < exp((c - c2) / T)) c = c2; else swap(lab[i], lab[j]); T = max(0.15, T * 0.99999); }
            if (c == 0) ok = true; }
        printf("%d %d %s %ld", v, n, ok ? "yes" : "unknown", restarts); if (ok) { printf(" labels"); for (int i = 0; i < n; i++) printf(" %d", lab[i]); } printf("\n"); fflush(stdout); }
}
