// 3-cycle (width n, rotation) + comb 2-cycle, all three cycle centres free.
// X = [m+1, m+t]; Y, B, C outer intervals of width n centred a, b, c;
// inner intervals I_j (width n, or K=2m+1 for the comb host) with t centred comb teeth = P.
// D = P - X (both increasing), S = P + X (X decreasing). Tiling of [m+1, m+2k] required.
#include <bits/stdc++.h>
using namespace std;
int main(int argc, char** argv) {
    int m = atoi(argv[1]), t0 = atoi(argv[2]), t1 = atoi(argv[3]);
    int K = 2*m+1;
    for (int t = t0; t <= t1; t += 2) {
        int n = K - t, h = (n-1)/2, H = m, k = 2*t + 3*n, top = m + 2*k;
        long cnt = 0;
        for (int a = m+1+h; a + h <= top; a++)
        for (int b = m+1+h; b + h <= top; b++) {
            if (b == a) continue;
            for (int c = m+1+h; c + h <= top; c++) {
                if (c == a || c == b) continue;
                int O[3] = {a, b, c}, Dd[3] = {b, c, a};
                for (int sg = 0; sg < 8; sg++) {
                    int in[3]; bool ok = true;
                    for (int j = 0; j < 3; j++) {
                        if (sg >> j & 1) { in[j] = O[j] - Dd[j]; if (in[j] - h <= Dd[j] + h) ok = false; }
                        else in[j] = O[j] + Dd[j];
                    }
                    if (!ok) continue;
                    for (int host = 0; host < 3; host++) {
                        vector<pair<int,int>> s;
                        s.push_back({m+1, m+t});
                        for (int j = 0; j < 3; j++) s.push_back({O[j]-h, O[j]+h});
                        for (int j = 0; j < 3; j++) { int hh = (j == host) ? H : h; s.push_back({in[j]-hh, in[j]+hh}); }
                        int P0 = in[host] - t + 1;
                        s.push_back({P0 - (m+1), P0 - (m+1) + t - 1});
                        s.push_back({P0 + m + t, P0 + m + t + t - 1});
                        sort(s.begin(), s.end());
                        if (s[0].first != m+1 || s.back().second != top) continue;
                        bool g = true;
                        for (size_t i = 0; i + 1 < s.size(); i++) if (s[i].second + 1 != s[i+1].first) { g = false; break; }
                        if (!g) continue;
                        cnt++;
                        printf("m %d t %d k %d a %d b %d c %d sg %d host %d\n", m, t, k, a, b, c, sg, host);
                    }
                }
            }
        }
        fprintf(stderr, "m %d t %d: %ld\n", m, t, cnt);
    }
}
