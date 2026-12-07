// Q(d,t,k): u at 0, gap [d, d+2k-1], can k legs u-a-b use exactly the lengths t+1..t+2k?
// (= one-gap move at a clean cut with threshold t, u at distance d from the gap.)  Prints the window of d per (t,k).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "legs.h"
int main(int argc, char **argv) {
    int T = atoi(argv[1]), K = atoi(argv[2]);
    for (int t = 0; t <= T; t++) { printf("t=%2d:", t);
        for (int k = 1; k <= K; k++) { int w = 2*k; string s;
            for (int d = 1; d <= t + w; d++) { U R = 0; for (int r = t+1; r <= t+w; r++) R |= 1ULL << r;
                if (solveLegs(0, d, w, R)) s += to_string(d) + ","; }
            printf(" k%d[%s]", k, s.c_str()); }
        printf("\n"); fflush(stdout); }
}
