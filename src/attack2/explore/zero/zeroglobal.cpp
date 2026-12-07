// Method B (independent of zero.cpp): enumerate EVERY graceful labelled tree on labels 0..m
// (one bracket of each length l = m..1 at position x, x+l, rejecting cycles), and record the rooted
// canonical code of the tree rooted at label 0.  The rooted trees never reached are exactly the
// (tree, vertex) pairs that cannot carry 0.  Also counts free trees with some unreached vertex.
// usage: zeroglobal mmin mmax
#include <bits/stdc++.h>
using namespace std;
int m; vector<pair<int,int>> E; int comp[32]; vector<int> adj[32];
set<string> reached;
string enc(int v, int p) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
void leaf() { for (int v = 0; v <= m; v++) adj[v].clear(); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); } reached.insert(enc(0, -1)); }
void gen(int l) {
    if (l == 0) { leaf(); return; }
    for (int x = 0; x + l <= m; x++) { int y = x + l; if (comp[x] == comp[y]) continue;
        int save[32]; memcpy(save, comp, sizeof comp); int cy = comp[y], cx = comp[x]; for (int i = 0; i <= m; i++) if (comp[i] == cy) comp[i] = cx;
        E.push_back({x, y}); gen(l - 1); E.pop_back(); memcpy(comp, save, sizeof comp); }
}
// all rooted trees on n vertices, by generating children multisets recursively (codes)
map<int, vector<string>> R;
void rooted(int n) {   // R[n] = sorted codes of rooted trees with n vertices
    R[1] = {"()"};
    for (int k = 2; k <= n; k++) { set<string> S;
        // a rooted tree on k vertices = root + multiset of rooted subtrees with sizes summing to k-1
        function<void(int,int,size_t,vector<string>&)> go = [&](int rem, int maxsz, size_t maxidx, vector<string> &cur) {
            if (rem == 0) { vector<string> c = cur; sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; S.insert(s + ")"); return; }
            for (int sz = min(rem, maxsz); sz >= 1; sz--) { auto &L = R[sz]; size_t top = (sz == maxsz) ? maxidx : L.size() - 1;
                for (size_t i = 0; i <= top && i < L.size(); i++) { cur.push_back(L[i]); go(rem - sz, sz, i, cur); cur.pop_back(); } } };
        vector<string> cur; go(k - 1, k - 1, R[k-1].size() - 1, cur); R[k] = vector<string>(S.begin(), S.end()); }
}
int main(int argc, char **argv) {
    int a = atoi(argv[1]), b = atoi(argv[2]); rooted(b + 1);
    for (m = a; m <= b; m++) { reached.clear(); for (int i = 0; i <= m; i++) comp[i] = i; gen(m);
        long long miss = 0; for (auto &s : R[m+1]) if (!reached.count(s)) { miss++; printf("  unreached rooted tree (root = vertex that cannot carry 0): %s\n", s.c_str()); }
        printf("n=%d rooted trees=%zu reached=%zu cannot_carry_0=%lld\n", m + 1, R[m+1].size(), reached.size(), miss); fflush(stdout); }
}
