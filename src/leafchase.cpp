// Exact, damage-following: the fewest dots that must change slot to turn the start line into a graceful line.
// Input: m (dots), m-1 edges "a b", m start slots. Same answer as leafexact, found by search instead of enumeration:
// a dot is lifted only because (1) a repeated number among settled brackets forces one of its ends to move, or
// (2) it sits on the slot a lifted dot is put down on. Lifted dots go down on empty slots or on occupied ones.
// Iterative deepening on the number of lifted dots, so the first answer is the least.   usage: leafchase K [leaves] < instance   (with a second argument, only dots of degree 1 may move)
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m, K; vector<vector<int>> adj; vector<int> s0, s, at, cnt; vector<char> lifted, placed, can;
vector<int> hand; int moved = 0, conflicts = 0; long long nodes = 0;
inline void addE(int a, int b) { if (cnt[abs(s[a] - s[b])]++) conflicts++; }
inline void remE(int a, int b) { if (--cnt[abs(s[a] - s[b])]) conflicts--; }
void lift(int d) { for (int w : adj[d]) if (!lifted[w] || placed[w]) remE(d, w); at[s[d]] = -1; lifted[d] = 1; hand.push_back(d); moved++; }
void unlift(int d) { hand.pop_back(); moved--; lifted[d] = 0; s[d] = s0[d]; at[s[d]] = d; for (int w : adj[d]) if (!lifted[w] || placed[w]) addE(d, w); }
void put(int d, int x) { s[d] = x; at[x] = d; placed[d] = 1; for (int w : adj[d]) if (!lifted[w] || placed[w]) addE(d, w); }
void unput(int d) { for (int w : adj[d]) if (!lifted[w] || placed[w]) remE(d, w); placed[d] = 0; at[s[d]] = -1; }
bool go() {
    nodes++;
    if (conflicts > 0) {
        if (moved + 1 > K) return false;
        // find a repeated number and two settled brackets carrying it; one of their unmoved ends must be lifted
        int e[4], ne = 0; static vector<int> first; first.assign(m, -1); static vector<int> fa, fb; fa.assign(m, 0); fb.assign(m, 0);
        for (int a = 0; a < m && !ne; a++) { if (lifted[a] && !placed[a]) continue; for (int w : adj[a]) if (a < w && (!lifted[w] || placed[w])) { int d = abs(s[a] - s[w]); if (cnt[d] > 1) { if (first[d] < 0) { first[d] = 1; fa[d] = a; fb[d] = w; } else { e[0] = fa[d]; e[1] = fb[d]; e[2] = a; e[3] = w; ne = 4; break; } } } }
        for (int i = 0; i < ne; i++) { int d = e[i]; bool dup = false; for (int j = 0; j < i; j++) if (e[j] == d) dup = true; if (dup || lifted[d] || !can[d]) continue; lift(d); bool r = go(); if (r) return true; hand.pop_back(); hand.push_back(d); unlift(d); }
        return false;
    }
    if (hand.empty()) return true;
    int d = hand.back(); hand.pop_back(); bool ok = false;
    for (int x = 0; x < m && !ok; x++) {
        if (x == s0[d]) continue;
        int b = at[x];
        if (b >= 0) { if (lifted[b] || !can[b] || moved + 1 > K) continue; lift(b); int keep = hand.back(); (void)keep; put(d, x); if (!(conflicts > 0 && moved + 1 > K)) ok = go(); if (!ok) { unput(d); unlift(b); } }
        else { put(d, x); if (!(conflicts > 0 && moved + 1 > K)) ok = go(); if (!ok) unput(d); }
    }
    if (!ok) hand.push_back(d);
    return ok;
}
int main(int argc, char** argv) {
    int KM = atoi(argv[1]); if (scanf("%d", &m) != 1) return 1;
    adj.resize(m); s0.resize(m); at.assign(m, -1); cnt.assign(m, 0); lifted.assign(m, 0); placed.assign(m, 0);
    for (int i = 0; i < m - 1; i++) { int a, b; if (scanf("%d %d", &a, &b) != 2) return 1; adj[a].push_back(b); adj[b].push_back(a); }
    for (int& x : s0) if (scanf("%d", &x) != 1) return 1;
    s = s0; for (int d = 0; d < m; d++) at[s[d]] = d;
    bool leavesOnly = argc > 2; can.assign(m, 1); if (leavesOnly) for (int d = 0; d < m; d++) can[d] = adj[d].size() == 1;   // second argument: only tree-leaves may move
    for (int a = 0; a < m; a++) for (int w : adj[a]) if (a < w) addE(a, w);
    for (K = 0; K <= KM; K++) if (go()) { printf("%d  moved dots:", moved); for (int d = 0; d < m; d++) if (lifted[d]) printf(" %d(%d->%d)", d, s0[d], s[d]); printf("  [%lld steps]\n", nodes); return 0; }
    printf("more than %d  [%lld steps]\n", KM, nodes);
}
