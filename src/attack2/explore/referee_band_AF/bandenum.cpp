// Independent referee enumerator (referee_band_AF).
// Enumerates all "blocks": k = 2m+1 legs of length L from centre 0,
// labels exactly m+1..m+N once (N = kL), lengths |x_{j-1}-x_j| exactly
// m+1..m+N once, lengths strictly decreasing outward along each leg.
// Blocks are counted as unordered sets of legs.
// Also counts "band blocks": for every position j the k labels x_j
// form one band {qk-m..qk+m}.
//
// Method: assign lengths in decreasing order. Because lengths decrease
// outward, a length is always the next edge of some leg. Unstarted legs
// are interchangeable, so a length may start only one fresh leg; started
// legs have distinct tips, so every unordered block is produced once
// (legs are canonically ordered by their first length).
//
// Usage: ./bandenum m L
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;

int m, L, k, N, lo, hi;
vector<int> tip, len;            // per leg
vector<vector<int>> lab;         // labels per leg
vector<char> used;               // label used
long long blocks = 0, bands = 0, bad = 0;

bool verify() {
    // re-check everything from the definition
    vector<int> cl(hi + 2, 0), cn(hi + 2, 0);
    for (int i = 0; i < k; i++) {
        if ((int)lab[i].size() != L) return false;
        int prev = 0, pl = 1 << 30;
        for (int j = 0; j < L; j++) {
            int x = lab[i][j];
            if (x < lo || x > hi) return false;
            int l = abs(prev - x);
            if (l < lo || l > hi) return false;
            if (l >= pl) return false;
            cl[x]++; cn[l]++; prev = x; pl = l;
        }
    }
    for (int v = lo; v <= hi; v++) if (cl[v] != 1 || cn[v] != 1) return false;
    return true;
}

bool isBand() {
    for (int j = 0; j < L; j++) {
        int mn = 1 << 30, mx = -1;
        for (int i = 0; i < k; i++) { mn = min(mn, lab[i][j]); mx = max(mx, lab[i][j]); }
        // k distinct labels with max-min = k-1 fill an interval; band iff centred at multiple of k
        if (mx - mn != k - 1) return false;
        if ((mn + m) % k != 0) return false;
    }
    return true;
}

void dfs(int l) {
    if (l < lo) {
        if (!verify()) { bad++; return; }
        blocks++;
        if (isBand()) bands++;
        return;
    }
    bool freshTried = false;
    for (int i = 0; i < k; i++) {
        if (len[i] == L) continue;
        if (len[i] == 0) {
            if (freshTried) continue;
            freshTried = true;
            int x = l;               // first label equals first length
            if (x < lo || x > hi || used[x]) continue;
            used[x] = 1; tip[i] = x; len[i] = 1; lab[i].push_back(x);
            dfs(l - 1);
            lab[i].pop_back(); len[i] = 0; tip[i] = 0; used[x] = 0;
            continue;
        }
        for (int s = -1; s <= 1; s += 2) {
            int x = tip[i] + s * l;
            if (x < lo || x > hi || used[x]) continue;
            int ot = tip[i];
            used[x] = 1; tip[i] = x; len[i]++; lab[i].push_back(x);
            dfs(l - 1);
            lab[i].pop_back(); len[i]--; tip[i] = ot; used[x] = 0;
        }
    }
}

long long ipow(long long b, int e) { long long r = 1; while (e--) r *= b; return r; }

int main(int argc, char** argv) {
    m = atoi(argv[1]); L = atoi(argv[2]);
    k = 2 * m + 1; N = k * L; lo = m + 1; hi = m + N;
    tip.assign(k, 0); len.assign(k, 0); lab.assign(k, {}); used.assign(hi + 2, 0);
    dfs(hi);
    // #CP(m,0) by brute force over permutations of [-m,m]
    vector<int> p(k); for (int i = 0; i < k; i++) p[i] = i - m;
    long long cp = 0;
    // simple permutation enumeration
    vector<int> idx(k); for (int i = 0; i < k; i++) idx[i] = i;
    auto check = [&]() {
        vector<char> seen(k, 0);
        for (int y = 0; y < k; y++) {
            int d = (y - m) - (idx[y] - m);
            if (d < -m || d > m || seen[d + m]) return false;
            seen[d + m] = 1;
        }
        return true;
    };
    // next_permutation without <algorithm> include issues
    while (true) {
        if (check()) cp++;
        int a = k - 2; while (a >= 0 && idx[a] >= idx[a + 1]) a--;
        if (a < 0) break;
        int b = k - 1; while (idx[b] <= idx[a]) b--;
        swap(idx[a], idx[b]);
        for (int x = a + 1, y = k - 1; x < y; x++, y--) swap(idx[x], idx[y]);
    }
    long long pred = ipow(cp, L - 1);
    printf("m=%d L=%d k=%d N=%d blocks=%lld band=%lld CP=%lld CP^(L-1)=%lld %s verifyfail=%lld\n",
           m, L, k, N, blocks, bands, cp, pred, bands == pred ? "MATCH" : "MISMATCH", bad);
    return 0;
}
