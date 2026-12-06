// Referee VV: second independent exhaustive check for spiders (L,2,2), same method
// as complement21.py: fix both 2-legs 0->b->c, 0->b2->c2 (b < b2, legs interchangeable),
// the long leg's lengths are then forced ({1..m} minus the four short lengths, in
// decreasing order); enumerate signs by DFS, rejecting only out-of-range / used labels.
// Usage: complement22 L
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m, L; vector<int> lens; vector<char> used; long long found = 0;
void go(int i, int y) {
    if (i == L) { found++; return; }
    for (int s = -1; s <= 1; s += 2) {
        int z = y + s * lens[i];
        if (z < 0 || z > m || used[z]) continue;
        used[z] = 1; go(i + 1, z); used[z] = 0;
    }
}
int main(int argc, char** argv) {
    L = atoi(argv[1]); m = L + 4;
    used.assign(m + 1, 0);
    vector<char> isShort(m + 1);
    for (int b = 1; b <= m; b++) for (int c = 1; c <= m; c++) {
        int e = abs(c - b); if (c == b || e >= b) continue;
        for (int b2 = b + 1; b2 <= m; b2++) for (int c2 = 1; c2 <= m; c2++) {
            int e2 = abs(c2 - b2); if (c2 == b2 || e2 >= b2) continue;
            if (c == b2 || c2 == b || c2 == c) continue;
            if (e == b2 || e2 == b || e2 == e) continue;   // lengths distinct (b != b2, e != b, e2 != b2 already)
            lens.clear();
            for (int d = m; d >= 1; d--) if (d != b && d != e && d != b2 && d != e2) lens.push_back(d);
            if ((int)lens.size() != L) { fprintf(stderr, "bug\n"); return 1; }
            for (int y : {0, b, c, b2, c2}) used[y] = 1;
            go(0, 0);
            for (int y : {0, b, c, b2, c2}) used[y] = 0;
        }
    }
    printf("(%d,2,2) m=%d deals(b<b2)=%lld\n", L, m, found);
}
