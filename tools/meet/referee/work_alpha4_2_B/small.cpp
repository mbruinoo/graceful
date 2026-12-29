// small missed27.txt: the words without a chain, as trees. Parity from degrees; two complete searches, written for this check.
#include "common.h"
#include <functional>
static std::mt19937 RNG(7);
typedef vector<vector<int>> Adj;
static Adj adj(const Tree &t) { Adj a(t.par.size()); for (size_t i = 1; i < t.par.size(); i++) a[i].push_back(t.par[i]), a[t.par[i]].push_back(i); return a; }
static string ahu(const Adj &a, int v, int p) { vector<string> k; for (int u : a[v]) if (u != p) k.push_back(ahu(a, u, v)); std::sort(k.begin(), k.end()); string s = "("; for (auto &x : k) s += x; return s + ")"; }
static string canon(const Adj &a) {
    int n = a.size(); vector<int> d(n), layer; for (int i = 0; i < n; i++) if ((d[i] = a[i].size()) <= 1) layer.push_back(i);
    int left = n; while (left > 2) { left -= layer.size(); vector<int> nx; for (int v : layer) for (int u : a[v]) if (--d[u] == 1) nx.push_back(u); layer = nx; }
    string best; for (int c : layer) { string s = ahu(a, c, -1); if (best.empty() || s < best) best = s; } return best;
}
static bool parity(const Tree &t) {
    int n = t.par.size(); Adj a = adj(t);
    for (int oc = 0; oc < 2; oc++) {
        bool ok = true; long l = 0; for (int i = 0; i < n; i++) { if ((int)(a[i].size() & 1) != (t.col[i] == oc)) ok = false; l += t.col[i] == oc; }
        long m = n - 1; if (ok && ((m * (m - 1) / 2 - l * (l - 1) / 2) & 1)) return true;
    }
    return false;
}
// search 1 (sum form): numbers inside each colour, node by node, sums all different; returns 1 found, 0 none, -1 node limit
static int sumSearch(const Tree &t, vector<int> &own, long limit, bool random) {
    int n = t.par.size(); Adj a = adj(t); vector<int> order, par(n, -1);
    int root = 0; for (int i = 0; i < n; i++) if (a[i].size() > a[root].size()) root = i;
    order.push_back(root);
    for (size_t h = 0; h < order.size(); h++) { int v = order[h]; vector<int> k; for (int u : a[v]) if (u != par[v]) { par[u] = v; k.push_back(u); }
        std::sort(k.begin(), k.end(), [&](int x, int y) { return a[x].size() > a[y].size(); }); for (int u : k) order.push_back(u); }
    int sz[2] = {0, 0}; for (int c : t.col) sz[c]++;
    uint64_t used[2] = {0, 0}, sums = 0; own.assign(n, -1); long steps = 0;
    std::function<int(int)> go = [&](int i) -> int {
        if (i == n) return 1;
        int v = order[i], c = t.col[v]; vector<int> vals(sz[c]); for (int x = 0; x < sz[c]; x++) vals[x] = x;
        if (random) std::shuffle(vals.begin(), vals.end(), RNG);
        for (int x : vals) {
            if (used[c] >> x & 1) continue;
            if (i) { int s = x + own[par[v]]; if (s >= n - 1 || (sums >> s & 1)) continue; }
            if (limit && ++steps > limit) return -1;
            used[c] |= 1ULL << x; own[v] = x; if (i) sums |= 1ULL << (x + own[par[v]]);
            // every child of an assigned node must still have a number
            bool alive = true;
            for (int j = i + 1; j < n && alive; j++) {
                int u = order[j]; if (own[par[u]] < 0) continue; int cu = t.col[u]; bool any = false;
                for (int y = 0; y < sz[cu] && !any; y++) any = !(used[cu] >> y & 1) && y + own[par[u]] < n - 1 && !(sums >> (y + own[par[u]]) & 1);
                alive = any;
            }
            int r = alive ? go(i + 1) : 0;
            if (r) return r;
            used[c] &= ~(1ULL << x); if (i) sums &= ~(1ULL << (x + own[par[v]])); own[v] = -1;
        }
        return 0;
    };
    return go(0);
}
// search 2 (graceful form): colour `low` gets 0..k; the differences m, m-1, ..., 1 are placed on edges one after another
static bool diffSearch(const Tree &t, int low) {
    int n = t.par.size(), m = n - 1, k = -1; for (int c : t.col) k += c == low;
    vector<int> f(n, -1), used(n, 0), done(n, 0);
    std::function<bool(int)> go = [&](int d) -> bool {
        if (d == 0) return true;
        for (int i = 1; i < n; i++) if (!done[i]) {
            int u = i, v = t.par[i]; if (t.col[u] != low) std::swap(u, v);          // u low, v high
            for (int x = 0; x <= k; x++) {
                int y = x + d; if (y <= k || y > m) continue;
                if (f[u] >= 0 ? f[u] != x : used[x]) continue;
                if (f[v] >= 0 ? f[v] != y : used[y]) continue;
                int fu = f[u], fv = f[v]; f[u] = x; f[v] = y; used[x]++; used[y]++; done[i] = 1;
                bool r = go(d - 1);
                done[i] = 0; f[u] = fu; f[v] = fv; used[x]--; used[y]--;
                if (r) return true;
            }
        }
        return false;
    };
    return go(m);
}
int main(int argc, char **argv) {
    std::ifstream in(argv[1]); string w; std::map<std::pair<int, string>, vector<string>> trees; int words = 0;
    while (in >> w) { words++; Tree t = treeOf(w, true); trees[{(int)t.par.size(), canon(adj(t))}].push_back(w); }
    int par = 0, parW = 0, found = 0; vector<std::pair<int, vector<string>>> none; std::map<int, int> fs; int lo = 99, hi = 0;
    std::ofstream wit("witnesses.txt");
    for (auto &kv : trees) {
        int n = kv.first.first; Tree t = treeOf(kv.second[0], true);
        if (parity(t)) { par++; parW += kv.second.size(); continue; }
        vector<int> own; int r = -1;
        if (n <= 16) r = sumSearch(t, own, 0, false);
        else for (int a = 0; a < 2000000 && r < 0; a++) r = sumSearch(t, own, 20000, true);
        if (r < 0) { printf("UNDECIDED %s %d\n", kv.second[0].c_str(), n); return 1; }
        if (r == 1) {
            if (!isSum(t, own) || !isAlpha(t, own)) { puts("bad witness"); return 1; }
            found++; lo = std::min(lo, n); hi = std::max(hi, n); wit << kv.second[0]; for (int x : own) wit << ' ' << x; wit << '\n';
            if (n <= 15 && !diffSearch(t, 0) && !diffSearch(t, 1)) { puts("searches disagree"); return 1; }
        } else {
            if (diffSearch(t, 0) || diffSearch(t, 1)) { puts("searches disagree"); return 1; }
            none.push_back({n, kv.second});
        }
        fflush(stdout);
    }
    printf("%d words -> %zu different trees; %d with the parity property (%d words); %d with an alpha-labelling (%d to %d nodes, each tested from the definition); %zu with none\n",
           words, trees.size(), par, parW, found, lo, hi, none.size());
    std::ofstream ex("exceptions.txt");
    for (auto &p : none) { fs[p.first]++; ex << p.first; for (auto &x : p.second) ex << ' ' << x; ex << '\n'; }
    for (auto &p : fs) printf("  %d nodes: %d\n", p.first, p.second);
    return 0;
}
