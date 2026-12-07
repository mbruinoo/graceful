// Band-frame gadget search (hairs45 frame) for legs of length L.
// k = 2m+1+s, bands B_b.r = m+(b-1)k+r (b=1..L, r=1..k). Core: 2m k-step legs on columns R = [a0, a0+2m] \ {a0+m}
// (any punctured-window permutation). Gadget: s+1 legs of length L on the columns P = [1,k] \ R: first labels B_L.p,
// other labels B_b.p (b < L), non-first lengths {c + jk : c in {m+1..m+s} u {k}, j = 0..L-2}.
// Lengths are dealt from the largest down; each extends a leg from its tip by +-length.
// Usage: gadget L m s a0     prints FOUND <legs> | NONE, and the node count.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;
int L, m, s, a0, k, G; vector<int> W; vector<int> tip, cnt; vector<vector<int>> legs; set<int> freeLab; long long nodes = 0;
bool go(int i) {
    nodes++;
    if (i == (int)W.size()) return true;
    int w = W[i];
    for (int g = 0; g < G; g++) if (cnt[g] < L) {
        for (int sg = -1; sg <= 1; sg += 2) {
            int y = tip[g] + sg * w;
            if (!freeLab.count(y)) continue;
            freeLab.erase(y); int old = tip[g]; tip[g] = y; cnt[g]++; legs[g].push_back(y);
            if (go(i + 1)) return true;
            legs[g].pop_back(); cnt[g]--; tip[g] = old; freeLab.insert(y);
        }
    }
    return false;
}
int main(int c, char** v) {
    L = atoi(v[1]); m = atoi(v[2]); s = atoi(v[3]); a0 = atoi(v[4]); k = 2 * m + 1 + s;
    vector<int> P; set<int> R;
    for (int r = a0; r <= a0 + 2 * m; r++) if (r != a0 + m) R.insert(r);
    for (int r = 1; r <= k; r++) if (!R.count(r)) P.push_back(r);
    G = P.size();
    auto B = [&](int b, int r) { return m + (b - 1) * k + r; };
    for (int g = 0; g < G; g++) { legs.push_back({B(L, P[g])}); tip.push_back(B(L, P[g])); cnt.push_back(1); }
    for (int b = 1; b < L; b++) for (int p : P) freeLab.insert(B(b, p));
    vector<int> bases; for (int cc = m + 1; cc <= m + s; cc++) bases.push_back(cc); bases.push_back(k);
    for (int cc : bases) for (int j = 0; j <= L - 2; j++) W.push_back(cc + j * k);
    sort(W.rbegin(), W.rend());
    bool ok = go(0);
    if (ok) { printf("FOUND"); for (auto& l : legs) { printf(" ("); for (size_t j = 0; j < l.size(); j++) printf(j ? ",%d" : "%d", l[j]); printf(")"); } printf("\n"); }
    else printf("NONE\n");
    printf("nodes %lld\n", nodes);
}
