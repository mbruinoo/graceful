// Conveyor class: end insertions anywhere plus insertions at ONE persisting gap ("multi": any gap = all
// buildable; "twins": also adjacent-sibling insertions anywhere). Also checks the conveyor lemma on every insertion.
// Restricted forward generation of buildable placements (insertion catalogue, Lemma IC), to see which
// build orders reach every leafy tree (every non-leaf vertex has a leaf neighbour).
// Placement: a_1..a_m in 4-bit digits (bracket of length d joins a_d and a_d + d), m <= 15.
// Modes (argv[2]):
//   F0  every insertion (= leafy/grow.cpp)
//   F1  every intermediate tree is leafy
//   F2  only end insertions (gap 0 or m+1) and adjacent-sibling insertions (new leaf next to a leaf of
//       the same parent: this contains every twin-lemma insertion)
//   F3  every insertion hangs on a guaranteed receiver (old label 0 or m, or a vertex with a removable leaf)
//   F4  F1 and F3 together
// Output: per n, number of placements kept, shapes kept, leafy shapes kept / leafy shapes in F0 data
// (read from ../leafy/g<n>_shapes.txt), and the missing leafy shapes (first few) to stdout.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
static inline int dig(u64 x, int d) { return (x >> (4 * (d - 1))) & 15; }
static inline u64 setd(u64 x, int d, int v) { x &= ~(15ULL << (4 * (d - 1))); return x | ((u64)v << (4 * (d - 1))); }
string enc(int v, int p, vector<int> *adj) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v, adj)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
string canon(u64 x, int m) {
    int n = m + 1; vector<int> adj[20]; int deg[20] = {0};
    for (int d = 1; d <= m; d++) { int a = dig(x, d); adj[a].push_back(a + d); adj[a + d].push_back(a); }
    if (n == 2) return "(())";
    vector<int> layer; int left = n; bool gone[20] = {0};
    for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { vector<int> nx; left -= layer.size(); for (int v : layer) { gone[v] = 1; for (int w : adj[v]) if (!gone[w] && --deg[w] == 1) nx.push_back(w); } layer = nx; }
    if (layer.size() == 1) return enc(layer[0], -1, adj);
    string a = enc(layer[0], layer[1], adj), b = enc(layer[1], layer[0], adj); return min(a + b, b + a);
}
bool leafy(u64 x, int m) {
    int deg[20] = {0}, n = m + 1; bool hasleaf[20] = {0};
    for (int d = 1; d <= m; d++) { deg[dig(x, d)]++; deg[dig(x, d) + d]++; }
    for (int d = 1; d <= m; d++) { int a = dig(x, d), b = a + d; if (deg[a] == 1) hasleaf[b] = 1; if (deg[b] == 1) hasleaf[a] = 1; }
    for (int v = 0; v < n; v++) if (deg[v] > 1 && !hasleaf[v]) return false;
    return true;
}
// removable leaf test: leaf v with bracket length r: bracket d passes strictly over v iff d > r
bool removable(u64 x, int m, int v) {
    int deg = 0, r = 0;
    for (int d = 1; d <= m; d++) { int a = dig(x, d); if (a == v || a + d == v) { deg++; r = d; } }
    if (deg != 1) return false;
    for (int d = 1; d <= m; d++) { int a = dig(x, d); bool over = a < v && v < a + d; if (over != (d > r)) return false; }
    return true;
}
bool guaranteed(u64 x, int m, int t) {
    if (t == 0 || t == m) return true;
    for (int d = 1; d <= m; d++) { int a = dig(x, d), b = a + d, w = -1; if (a == t) w = b; else if (b == t) w = a; if (w >= 0 && removable(x, m, w)) return true; }
    return false;
}

// usable-gap test: returns r (crossing set {r..m}) or -1
int usable(u64 x, int m, int g) {
    int k = 0, mn = 99;
    for (int d = 1; d <= m; d++) { int lo = dig(x, d), hi = lo + d; if (lo <= g - 1 && hi >= g) { k++; mn = min(mn, d); } }
    int r = m + 1 - k; if (k > 0 && mn != r) return -1; return r;
}
// insert at gap g onto old label t with length r (assumed valid); returns new placement
u64 ins(u64 x, int m, int g, int t, int r) {
    u64 y = 0;
    for (int d = 1; d <= m; d++) { int L = d >= r ? d + 1 : d; int lo = dig(x, d); int a = lo >= g ? lo + 1 : lo; y = setd(y, L, a); }
    int tn = t >= g ? t + 1 : t; y = setd(y, r, min(tn, g)); return y;
}
// state: placement x (bits 0..63) and phase/gap packed separately
struct S { u64 x; int g; bool operator==(const S &o) const { return x == o.x && g == o.g; } };
struct H { size_t operator()(const S &s) const { return s.x * 1000003ULL ^ (u64)s.g; } };
// g >= 0: active conveyor gap; g = -1: not started; g = -2: finished (no conveyor any more)
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); bool twins = argc > 2 && string(argv[2]) == "twins"; bool multi = argc > 2 && string(argv[2]) == "multi"; int KC = argc > 2 && argv[2][0] == 'k' ? atoi(argv[2] + 1) : 1;
    vector<S> cur = {{0, KC > 1 ? 0 : -1}}; long lemmafail = 0, lemmachecks = 0, twinadds = 0;
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1;
        set<string> shapes, ls; set<string> all, alll;
        for (auto &s : cur) { string c = canon(s.x, m); shapes.insert(c); if (leafy(s.x, m)) ls.insert(c); }
        { ifstream in("../leafy/g" + to_string(n) + "_shapes.txt"); string line;
          while (getline(in, line)) { istringstream ss(line); string c; long cnt; ss >> c >> cnt; string tok; u64 x = 0;
              while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); x = setd(x, b - a, a); }
              all.insert(c); if (leafy(x, m)) alll.insert(c); } }
        printf("n=%d states %zu shapes %zu/%zu leafy %zu/%zu  (conveyor lemma checks %ld fails %ld, twin moves %ld)\n", n, cur.size(), shapes.size(), all.size(), ls.size(), alll.size(), lemmachecks, lemmafail, twinadds);
        int shown = 0; for (auto &c : alll) if (!ls.count(c) && shown++ < 2) printf("   missing leafy %s\n", c.c_str());
        fflush(stdout);
        if (n == NMAX) break;
        unordered_set<S, H> nxt;
        for (auto &s : cur) {
            u64 x = s.x;
            auto add = [&](u64 y, int g) { nxt.insert({y, g}); };
            // end insertions: gap 0 (onto old m) and gap m+1 (onto 0)
            if (KC > 1) {
                int cnt = s.g / 64, gc = s.g % 64, gap = gc - 1;
                { u64 y = ins(x, m, 0, m, m + 1); add(y, cnt * 64 + (gap >= 0 ? gap + 2 : 0)); }
                { u64 y = ins(x, m, m + 1, 0, m + 1); add(y, s.g); }
                for (int g = 0; g <= m + 1; g++) {
                    int r = usable(x, m, g); if (r < 0) continue;
                    bool cont = gap == g, start = cnt < KC;
                    if (!cont && !start) continue;
                    for (int side = 0; side < 2; side++) {
                        int t = side ? g + r - 1 : g - r; if (t < 0 || t > m) continue;
                        u64 y = ins(x, m, g, t, r); int ng = side ? g + 1 : g;
                        add(y, (cont ? cnt : cnt + 1) * 64 + ng + 1);
                    }
                }
                continue;
            }
            if (!(getenv("NOENDS") && s.g >= 0) && !(getenv("STARSEED"))) { int ng = s.g >= 0 ? s.g + 1 : s.g; u64 y = ins(x, m, 0, m, m + 1); if (ng >= 0 && usable(y, m + 1, ng) < 0) { printf("end kills gap?!\n"); } add(y, ng); }
            if (!(getenv("NOENDS") && s.g >= 0)) { u64 y = ins(x, m, m + 1, 0, m + 1); if (s.g >= 0 && usable(y, m + 1, s.g) < 0) printf("end kills gap?!\n"); add(y, s.g); }
            // conveyor insertions
            for (int g = 0; g <= m + 1; g++) {
                int r = usable(x, m, g); if (r < 0) continue;
                bool allowed = (s.g == g) || (s.g == -1) || multi;
                for (int side = 0; side < 2; side++) {
                    int t = side ? g + r - 1 : g - r; if (t < 0 || t > m) continue;
                    u64 y = ins(x, m, g, t, r);
                    int ng = side ? g + 1 : g;           // half-gap on the receiver's side
                    lemmachecks++; if (usable(y, m + 1, ng) != r) lemmafail++;
                    if (allowed) add(y, ng);
                    else if (twins) {
                        // adjacent-sibling insertion elsewhere: keep conveyor if its gap survives, else finish it
                        int tn = t >= g ? t + 1 : t; int deg[20] = {0}; for (int d = 1; d <= m + 1; d++) { deg[dig(y, d)]++; deg[dig(y, d) + d]++; }
                        bool sib = false; for (int d = 1; d <= m + 1; d++) { int a = dig(y, d), b = a + d; int w = a == tn ? b : (b == tn ? a : -1); if (w >= 0 && w != g && (w == g - 1 || w == g + 1) && deg[w] == 1) sib = true; }
                        if (!sib) continue;
                        int og = s.g; if (og >= 0) { int sh = og > g ? og + 1 : og; if (og == g) sh = -2; og = (sh >= 0 && usable(y, m + 1, sh) >= 0) ? sh : -2; }
                        add(y, og); twinadds++;
                    }
                }
            }
        }
        cur.assign(nxt.begin(), nxt.end());
    }
}
