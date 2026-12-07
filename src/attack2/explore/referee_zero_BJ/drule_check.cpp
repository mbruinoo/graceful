// Referee BJ: exhaustive check of the divisor rule (REPORT 2.3) for D(a,b), centre w at label 0.
// D(a,b): w adjacent to star centres c1 (a leaves) and c2 (b leaves); m = a+b+2 edges.
// Enumerates EVERY assignment with f(w)=0 straight from the definition (no use of the forced
// centre at m), checks gracefulness, and for every graceful one verifies the structural claims
// of the proof. Compares existence with the rule, both directions separately.
#include <bits/stdc++.h>
using namespace std;

bool rule(int a, int b, vector<string>* why = nullptr) {
    int m = a + b + 2;
    bool ok = false;
    for (int d = 1; 2 * d <= m; d++) {
        if (m % d) continue;
        for (int j = 0; j <= d - 1; j++) {
            if (d % 2 == 1 && j % 2 == 1) continue;
            int s = m / d - 2 + j;
            if (s == a || s == b) { ok = true; if (why) why->push_back("d=" + to_string(d) + ",j=" + to_string(j)); }
        }
    }
    return ok;
}

int main(int argc, char** argv) {
    int maxs = argc > 1 ? atoi(argv[1]) : 11;
    long long totalCases = 0, agree = 0, ruleYesSearchNo = 0, ruleNoSearchYes = 0, structBad = 0, labTotal = 0;
    long long sawYhalf = 0, sawCentreAtM_c1 = 0, sawCentreAtM_c2 = 0;
    for (int s = 2; s <= maxs; s++) for (int b = 1; b <= s / 2; b++) {
        int a = s - b, m = s + 2;
        long long nlab = 0;
        bool c1m = false, c2m = false;
        for (int c1 = 1; c1 <= m; c1++) for (int c2 = 1; c2 <= m; c2++) {
            if (c1 == c2) continue;
            vector<int> rest;
            for (int x = 1; x <= m; x++) if (x != c1 && x != c2) rest.push_back(x);
            int R = rest.size(); // = a+b
            // choose which b of rest are c2's leaves (bitmask over rest)
            if (b > R) continue;
            unsigned long long mask = (1ULL << b) - 1;
            while (mask < (1ULL << R)) {
                // lengths
                static int used[64];
                for (int i = 0; i <= m; i++) used[i] = 0;
                bool good = true;
                auto put = [&](int L) { if (used[L]) good = false; used[L] = 1; };
                put(c1); put(c2);
                for (int i = 0; i < R && good; i++) {
                    int z = rest[i];
                    if (mask >> i & 1) put(abs(z - c2)); else put(abs(z - c1));
                }
                if (good) {
                    nlab++;
                    // structural claims
                    int C, Y; // C at m, Y at y
                    if (c1 == m) { C = c1; Y = c2; c1m = true; }
                    else if (c2 == m) { C = c2; Y = c1; c2m = true; }
                    else { structBad++; fprintf(stderr, "no centre at m: a=%d b=%d\n", a, b); goto next; }
                    {
                        int y = Y, d = m - y;
                        set<int> Z;
                        for (int i = 0; i < R; i++) {
                            bool toc2 = mask >> i & 1;
                            int owner = toc2 ? c2 : c1;
                            if (owner == Y) Z.insert(rest[i]);
                        }
                        bool okS = true;
                        if (2 * y == m) {
                            sawYhalf++;
                            if (Z.count(d)) okS = false; // d = y is not a leaf
                        } else {
                            if (!Z.count(d)) okS = false;          // d in Z
                            if (2 * d >= m) okS = false;           // d < m/2
                        }
                        if (m % d) okS = false;
                        // phi bijection Z -> (Z \ {d}) u {y}
                        set<int> img, tgt = Z;
                        for (int z : Z) img.insert(m - abs(y - z));
                        if ((int)img.size() != (int)Z.size()) okS = false;
                        if (2 * y != m) { tgt.erase(d); tgt.insert(y); }
                        if (img != tgt) okS = false;
                        // Z = staircase u U, U symmetric in (y,m)
                        set<int> stair;
                        for (int k = d; k < y; k += d) stair.insert(k);
                        for (int z : stair) if (!Z.count(z)) okS = false;
                        int jcount = 0;
                        for (int z : Z) {
                            if (z < y) { if (!stair.count(z)) okS = false; }
                            else { jcount++; if (z <= y || z >= m) okS = false; if (!Z.count(m + y - z)) okS = false; }
                        }
                        if (d % 2 == 1 && jcount % 2) okS = false;
                        if (jcount > d - 1) okS = false;
                        if ((int)Z.size() != m / d - 2 + jcount) okS = false;
                        if (!okS) { structBad++; fprintf(stderr, "structure violated a=%d b=%d y=%d\n", a, b, y); }
                    }
                }
            next:
                // Gosper
                if (mask == 0) break;
                unsigned long long c = mask & -mask, r = mask + c;
                mask = (((r ^ mask) >> 2) / c) | r;
            }
        }
        labTotal += nlab;
        bool search = nlab > 0, r = rule(a, b);
        totalCases++;
        if (search == r) agree++;
        if (r && !search) { ruleYesSearchNo++; printf("RULE YES, SEARCH NO: a=%d b=%d\n", a, b); }
        if (!r && search) { ruleNoSearchYes++; printf("RULE NO, SEARCH YES: a=%d b=%d\n", a, b); }
        if (search) { if (c1m) sawCentreAtM_c1++; if (c2m) sawCentreAtM_c2++; }
        if (!search) printf("fail a=%d b=%d m=%d\n", a, b, m);
    }
    printf("cases=%lld agree=%lld ruleYes&searchNo=%lld ruleNo&searchYes=%lld labellings=%lld structViolations=%lld y=m/2 labellings=%lld\n",
           totalCases, agree, ruleYesSearchNo, ruleNoSearchYes, labTotal, structBad, sawYhalf);
    printf("passing cases with a-star centre at m: %lld, with b-star centre at m: %lld\n", sawCentreAtM_c1, sawCentreAtM_c2);
}
