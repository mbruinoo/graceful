// Machine Lemma B: every tree of the class with at most N nodes, complete search.
#include "common.h"
#include <thread>
#include <atomic>
#include <mutex>
static vector<vector<int>> adj_of(const Tree &t) {
    vector<vector<int>> a(t.par.size());
    for (size_t i = 1; i < a.size(); i++) { a[i].push_back(t.par[i]); a[t.par[i]].push_back(i); }
    return a;
}
static string rooted(const vector<vector<int>> &a, int v, int p) {
    vector<string> s; for (int w : a[v]) if (w != p) s.push_back(rooted(a, w, v));
    sort(s.begin(), s.end()); string r = "("; for (auto &x : s) r += x; return r + ")";
}
static string canon(const vector<vector<int>> &a) {
    int n = a.size(); vector<int> deg(n), layer; int left = n;
    for (int i = 0; i < n; i++) { deg[i] = a[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { left -= layer.size(); vector<int> nx; for (int v : layer) for (int w : a[v]) if (--deg[w] == 1) nx.push_back(w); layer = nx; }
    string best; for (int c : layer) { string s = rooted(a, c, -1); if (best.empty() || s < best) best = s; }
    return best;
}
struct Search {
    int n; vector<int> par, col, val, size{0, 0}; uint32_t used[2] = {0, 0}, sums = 0; long budget; mt19937 rng; bool shuffle;
    bool go(int i) {
        if (i == n) return true;
        if (--budget < 0) return false;
        int c = col[i], s = size[c];
        int start = shuffle ? rng() % s : 0;
        for (int j = 0; j < s; j++) {
            int x = (start + j) % s;
            if (used[c] >> x & 1) continue;
            int sm = -1;
            if (i) { sm = x + val[par[i]]; if (sm > n - 2 || (sums >> sm & 1)) continue; sums |= 1u << sm; }
            used[c] |= 1u << x; val[i] = x;
            if (go(i + 1)) return true;
            used[c] &= ~(1u << x); if (i) sums &= ~(1u << sm);
        }
        return false;
    }
};
// A second, faster way to FIND a labelling: swap two numbers inside a colour until no edge sum repeats.
// It can only say "found"; "there is none" always comes from the complete search.
static bool swaps(const Tree &u, const vector<int> &col, mt19937 &rng, vector<int> &val) {
    int n = u.par.size(); auto a = adj_of(u);
    vector<int> cls[2]; for (int i = 0; i < n; i++) cls[col[i]].push_back(i);
    vector<int> cnt(2 * n, 0);
    for (int restart = 0; restart < 30; restart++) {
        for (int c = 0; c < 2; c++) { vector<int> p(cls[c].size()); for (size_t i = 0; i < p.size(); i++) p[i] = i; shuffle(p.begin(), p.end(), rng); for (size_t i = 0; i < p.size(); i++) val[cls[c][i]] = p[i]; }
        fill(cnt.begin(), cnt.end(), 0); int cost = 0;
        for (int i = 1; i < n; i++) cost += cnt[val[i] + val[u.par[i]]]++ > 0;
        vector<int> tabu(n * n, 0);
        for (int it = 1; it < 1500 && cost; it++) {
            int best = 1 << 30, bx = -1, by = -1, ties = 0;
            auto move = [&](int x, int y) {            // swap val[x], val[y]; x,y same colour, never adjacent
                for (int w : a[x]) cost -= --cnt[val[x] + val[w]] > 0;
                for (int w : a[y]) cost -= --cnt[val[y] + val[w]] > 0;
                swap(val[x], val[y]);
                for (int w : a[x]) cost += cnt[val[x] + val[w]]++ > 0;
                for (int w : a[y]) cost += cnt[val[y] + val[w]]++ > 0;
            };
            for (int c = 0; c < 2; c++) for (size_t i = 0; i < cls[c].size(); i++) for (size_t j = i + 1; j < cls[c].size(); j++) {
                int x = cls[c][i], y = cls[c][j];
                move(x, y); int d = cost; move(x, y);
                if (tabu[x * n + y] > it && d > 0) continue;
                if (d < best) { best = d; ties = 1; bx = x; by = y; } else if (d == best && rng() % ++ties == 0) { bx = x; by = y; }
            }
            if (bx < 0) continue;
            move(bx, by); tabu[bx * n + by] = it + 5 + rng() % 10;
        }
        if (!cost) return true;
    }
    return false;
}
// labelling found (tested) -> 1; complete search found none -> 0
static int solve(const Tree &t) {
    auto a = adj_of(t); int n = a.size();
    int r = 0; for (int i = 0; i < n; i++) if (a[i].size() > a[r].size()) r = i;
    vector<int> order{r}, pos(n, -1); pos[r] = 0;
    for (size_t h = 0; h < order.size(); h++) for (int w : a[order[h]]) if (pos[w] < 0) { pos[w] = order.size(); order.push_back(w); }
    Tree u; u.par.assign(n, -1);
    for (int i = 1; i < n; i++) for (int w : a[order[i]]) if (pos[w] < i) u.par[i] = pos[w];
    Search s; s.n = n; s.par = u.par; s.col = colours(u); s.val.assign(n, 0); for (int c : s.col) s.size[c]++;
    s.rng.seed(n);
    auto found = [&] { if (!is_sum(u, s.val)) { fprintf(stderr, "bad labelling\n"); exit(3); } return 1; };
    for (int attempt = 0; attempt < 6; attempt++) {
        s.shuffle = attempt; s.budget = 3000; s.used[0] = s.used[1] = s.sums = 0;
        if (s.go(0)) return found();
        if (s.budget >= 0) return 0;                    // the search ran to the end
    }
    if (swaps(u, s.col, s.rng, s.val)) return found();
    s.shuffle = false; s.budget = 1L << 62; s.used[0] = s.used[1] = s.sums = 0;
    if (s.go(0)) return found();
    return 0;
}
int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 22;
    unordered_map<string, int> seen; vector<string> rep; long words = 0;
    string v;
    auto rec = [&](auto &&self, int nodes) -> void {    // nodes of the tree of v + "e"
        string w = v + "e"; words++;
        string key = canon(adj_of(build(w, true)));
        if (!seen.count(key)) { seen[key] = rep.size(); rep.push_back(w); }
        for (int l = 0; l < 11; l++) if (nodes + lsize(l) <= N) { v += LET[l]; self(self, nodes + lsize(l)); v.pop_back(); }
    };
    rec(rec, 2);
    vector<long> per(N + 1, 0); for (auto &w : rep) per[build(w, true).par.size()]++;
    printf("words %ld, different trees %zu\nper size:", words, rep.size());
    for (int n = 2; n <= N; n++) printf(" %d:%ld", n, per[n]); printf("\n"); fflush(stdout);
    atomic<size_t> next{0}; mutex m; vector<size_t> none;
    vector<thread> th;
    for (int i = 0; i < 4; i++) th.emplace_back([&] {
        for (size_t j; (j = next++) < rep.size();) if (!solve(build(rep[j], true))) { lock_guard<mutex> g(m); none.push_back(j); }
    });
    for (auto &t : th) t.join();
    printf("without a labelling: %zu\n", none.size());
    sort(none.begin(), none.end(), [&](size_t a, size_t b) { return build(rep[a], true).par.size() < build(rep[b], true).par.size(); });
    map<string, vector<string>> names; for (size_t j : none) names[canon(adj_of(build(rep[j], true)))] = {};
    v.clear();
    auto rec2 = [&](auto &&self, int nodes) -> void {
        string w = v + "e"; auto it = names.find(canon(adj_of(build(w, true)))); if (it != names.end()) it->second.push_back(w);
        for (int l = 0; l < 11; l++) if (nodes + lsize(l) <= min(N, 15)) { v += LET[l]; self(self, nodes + lsize(l)); v.pop_back(); }
    };
    rec2(rec2, 2);
    for (size_t j : none) {
        Tree t = build(rep[j], true); auto a = adj_of(t); int n = a.size();
        // parity property and lobster test
        vector<int> c = colours(t); int cnt[2] = {0, 0}, mixed[2][2] = {{0, 0}, {0, 0}};
        for (int i = 0; i < n; i++) { cnt[c[i]]++; mixed[c[i]][a[i].size() % 2] = 1; }
        int parity = 0;
        for (int odd = 0; odd < 2; odd++) if (!mixed[odd][0] && !mixed[1 - odd][1]) { int m_ = n - 1, l = cnt[odd]; if ((m_ * (m_ - 1) / 2 - l * (l - 1) / 2) & 1) parity = 1; }
        auto b = a; vector<int> alive(n, 1);
        for (int r = 0; r < 2; r++) { vector<int> cut; for (int i = 0; i < n; i++) if (alive[i]) { int d = 0; for (int w : a[i]) d += alive[w]; if (d <= 1) cut.push_back(i); } for (int i : cut) alive[i] = 0; }
        int lob = 1; for (int i = 0; i < n; i++) if (alive[i]) { int d = 0; for (int w : a[i]) d += alive[w]; if (d > 2) lob = 0; }
        printf("  %s: %d nodes%s%s; words:", rep[j].c_str(), n, parity ? ", parity" : "", lob ? ", lobster" : "");
        for (auto &w : names[canon(a)]) printf(" %s", w.c_str());
        printf("; edges:"); for (int i = 1; i < n; i++) printf(" %d-%d", t.par[i], i); printf("\n");
    }
}
