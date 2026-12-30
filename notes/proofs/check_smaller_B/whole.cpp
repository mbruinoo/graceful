// Reader B's own program for notes/proofs/smaller_B_30dec.md: the construction of
// Theorem 1 carried out on whole trees of the theorem's own size, then recounted
// from the definition.  No outside code.
//
//   whole GROUP MODE FAMILY SCALE SEED [control]
//   GROUP  e.g. 2  5  2,2  2,4  3,3      MODE  sum | diff (diff: cyclic only)
//   FAMILY A1..A6 (many bearers), B1..B5 (few bearers)
//   SCALE  inner nodes = ceil(SCALE * W0 * k);  1 = the theorem's size
//   control: noC1 noC2 notrade noparity nohall
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
using std::vector;
typedef long long ll;

static std::mt19937_64 rng;
static ll R(ll n) { return (ll)(rng() % (uint64_t)n); }

struct Die { std::string why; };
#define CHECK(c, msg) do { if (!(c)) throw Die{msg}; } while (0)

// ---------- the group ----------
struct Group {
    vector<int> d;
    int k = 1, g;
    vector<int> add_, neg_, e;
    void init(const vector<int>& dd) {
        d = dd; g = d.size();
        for (int q : d) k *= q;
        add_.resize((size_t)k * k); neg_.resize(k); e.assign(g + 1, 0);
        for (int a = 0; a < k; a++)
            for (int b = 0; b < k; b++) {
                int x = a, y = b, r = 0, m = 1;
                for (int q : d) { r += m * ((x % q + y % q) % q); x /= q; y /= q; m *= q; }
                add_[(size_t)a * k + b] = r;
            }
        for (int a = 0; a < k; a++)
            for (int b = 0; b < k; b++)
                if (add(a, b) == 0) neg_[a] = b;
        int m = 1;
        for (int i = 0; i < g; i++) { e[i + 1] = m; m *= d[i]; }
    }
    int coord(int a, int i) const { for (int j = 0; j < i - 1; j++) a /= d[j]; return a % d[i - 1]; }  // i = 1..g
    int add(int a, int b) const { return add_[(size_t)a * k + b]; }
    int neg(int a) const { return neg_[a]; }
    int sub(int a, int b) const { return add(a, neg_[b]); }
    int mul(ll n, int a) const {
        int r = 0; n %= k; if (n < 0) n += k;
        for (ll i = 0; i < n; i++) r = add(r, a);
        return r;
    }
    int sigma(const vector<ll>& N) const { int r = 0; for (int a = 0; a < k; a++) r = add(r, mul(N[a], a)); return r; }
} G;

// ---------- Hall 1952: y bijective with y - z bijective, for k values z of sum 0 ----------
static bool hall(const vector<int>& z, vector<int>& y) {
    int k = G.k;
    int s = 0; for (int v : z) s = G.add(s, v);
    if (s != 0) return false;
    y.assign(k, 0);
    vector<int> diff(k, 0), byv(k);
    for (int i = 0; i < k; i++) { y[i] = i; byv[i] = i; }     // diff all 0: v = y
    int junk = k - 1;
    for (int step = 0; step < k - 1; step++) {
        int p = step;
        int dp = z[step], dq = G.add(diff[junk], G.sub(diff[step], z[step]));
        // free the places of p and junk
        int a = y[p], b = y[junk];
        vector<char> vfree(k, 0);
        int va = G.sub(y[p], diff[p]), vb = G.sub(y[junk], diff[junk]);
        byv[va] = -1; byv[vb] = -1; vfree[va] = vfree[vb] = 1;
        int cur = p, dc = dp, use = a, other = b;
        int guard = 0;
        while (true) {
            CHECK(++guard <= 4 * k, "Hall chain did not stop");
            int v = G.sub(use, dc);
            if (vfree[v]) {
                int w = G.sub(other, dq);
                CHECK(vfree[w] && w != v, "Hall chain end");
                y[cur] = use; diff[cur] = dc; byv[v] = cur;
                y[junk] = other; diff[junk] = dq; byv[w] = junk;
                break;
            }
            int r = byv[v];
            int freed = y[r];
            y[cur] = use; diff[cur] = dc; byv[v] = cur;
            cur = r; dc = diff[r]; use = other; other = freed;   // try the other free value next
        }
    }
    vector<char> s1(k, 0), s2(k, 0);
    for (int i = 0; i < k; i++) {
        if (s1[y[i]] || s2[G.sub(y[i], z[i])]) return false;
        s1[y[i]] = s2[G.sub(y[i], z[i])] = 1;
    }
    return true;
}

static bool NOHALL = false;

// ---------- zero-sum blocks (Erdos-Ginzburg-Ziv) then Hall ----------
// c[z] free nodes with pattern z, total a multiple of k and sum 0.  Calls
// put(y, z, times) for the numbering.
template <class F>
static void blocks(vector<ll> c, F put) {
    int k = G.k;
    ll tot = 0; int s = 0;
    for (int z = 0; z < k; z++) { CHECK(c[z] >= 0, "negative pattern count"); tot += c[z]; s = G.add(s, G.mul(c[z], z)); }
    CHECK(tot % k == 0, "free count not a multiple of k");
    CHECK(s == 0, "free patterns do not add to 0");
    vector<int> Y;
    // k equal patterns add to 0
    for (int z = 0; z < k; z++) {
        ll m = c[z] / k;
        if (m) for (int y = 0; y < k; y++) put(y, z, m);
        c[z] %= k; tot -= m * k;
    }
    while (tot > 0) {
        vector<int> blk;
        if (tot == k) {
            for (int z = 0; z < k; z++) for (ll t = 0; t < c[z]; t++) blk.push_back(z);
        } else {
            vector<int> pool;
            for (int z = 0; z < k; z++) for (ll t = 0; t < c[z] && (int)pool.size() < 2 * k - 1; t++) pool.push_back(z);
            CHECK((int)pool.size() == 2 * k - 1, "pool");
            // reach[j][s]: index of the last item of a j-subset with sum s (first found)
            int n = pool.size();
            vector<int> reach((size_t)(k + 1) * k, -2);
            reach[0] = -1;
            for (int i = 0; i < n; i++)
                for (int j = k - 1; j >= 0; j--)
                    for (int a = 0; a < k; a++) {
                        int r = reach[(size_t)j * k + a];
                        if (r == -2 || r >= i) continue;
                        int nb = G.add(a, pool[i]);
                        int& t = reach[(size_t)(j + 1) * k + nb];
                        if (t == -2) t = i;
                    }
            CHECK(reach[(size_t)k * k] != -2, "no zero-sum block (EGZ)");
            int j = k, a = 0;
            while (j > 0) {
                int i = reach[(size_t)j * k + a];
                blk.push_back(pool[i]);
                a = G.sub(a, pool[i]); j--;
            }
        }
        CHECK((int)blk.size() == k, "block size");
        vector<int> y;
        if (NOHALL) { y.resize(k); for (int i = 0; i < k; i++) y[i] = i; }
        else CHECK(hall(blk, y), "Hall failed");
        for (int i = 0; i < k; i++) { put(y[i], blk[i], 1); c[blk[i]]--; CHECK(c[blk[i]] >= 0, "block reuse"); }
        tot -= k;
    }
}

// ---------- swap lemma ----------
static void swaplemma(vector<int>& y, const vector<int>& l, int beta, int beta2) {
    int k = G.k; size_t D = y.size(); int K = beta + beta2 + 2;
    {
        vector<ll> a(k, 0), b(k, 0);
        for (size_t i = 0; i < D; i++) { a[y[i]]++; b[l[i]]++; }
        for (int v = 0; v < k; v++) CHECK(a[v] <= beta && b[v] <= beta2, "swap lemma hypothesis");
    }
    vector<vector<size_t>> bk(k); vector<size_t> pos(D);
    auto df = [&](size_t i) { return G.sub(y[i], l[i]); };
    for (size_t i = 0; i < D; i++) { pos[i] = bk[df(i)].size(); bk[df(i)].push_back(i); }
    auto rem = [&](size_t i) { auto& b = bk[df(i)]; size_t last = b.back(); b[pos[i]] = last; pos[last] = pos[i]; b.pop_back(); };
    auto ins = [&](size_t i) { pos[i] = bk[df(i)].size(); bk[df(i)].push_back(i); };
    for (int z0 = 0; z0 < k; z0++)
        while ((int)bk[z0].size() > K) {
            size_t i = bk[z0][R(bk[z0].size())];
            ll tries = 0;
            while (true) {
                CHECK(++tries < 200 + 4 * (ll)D, "no swap found");
                size_t j = R(D);
                if (j == i) continue;
                int n1 = G.sub(y[j], l[i]), n2 = G.sub(y[i], l[j]);
                if ((int)bk[n1].size() >= K - 1 || (int)bk[n2].size() >= K - 1) continue;
                rem(i); rem(j); std::swap(y[i], y[j]); ins(i); ins(j);
                break;
            }
        }
}

// ---------- trees ----------
struct Tree {
    int i = 0;                 // inner nodes 0..i-1, parent[v] < v
    vector<int> par;
    vector<int> lc;            // leaves at v
    vector<int> deg;           // degree in the inner tree
    ll leaves = 0, b = 0, n = 0;
};

static void finish(Tree& T) {
    T.i = T.par.size();
    T.deg.assign(T.i, 0);
    for (int v = 1; v < T.i; v++) { T.deg[v]++; T.deg[T.par[v]]++; }
    for (int v = 0; v < T.i; v++)
        if (T.deg[v] <= 1 && T.lc[v] == 0) T.lc[v] = 1;       // every leaf of R bears a leaf
    T.leaves = 0; T.b = 0;
    for (int v = 0; v < T.i; v++) { T.leaves += T.lc[v]; T.b += T.lc[v] > 0; }
    T.n = T.i + T.leaves;
}

static Tree make(const std::string& fam, int i) {
    int k = G.k;
    Tree T; T.par.assign(i, -1); T.lc.assign(i, 0);
    auto path = [&] { for (int v = 1; v < i; v++) T.par[v] = v - 1; };
    if (fam == "A1") { path(); for (int v = 0; v < i; v++) T.lc[v] = 1; }
    else if (fam == "A2") { path(); for (int v = 0; v < i; v++) T.lc[v] = R(2 * k + 1); }
    else if (fam == "A3") { for (int v = 1; v < i; v++) T.par[v] = 0; for (int v = 1; v < i; v++) T.lc[v] = 1 + R(k > 2 ? k - 1 : 1); }
    else if (fam == "A4") {          // as few bearers as case A allows, one leaf each
        path(); ll b = i / 20 + 3;
        for (ll t = 0; t < b; t++) T.lc[(size_t)(t * (i - 1) / (b - 1))] = 1;
    } else if (fam == "A5") {
        for (int v = 1; v < i; v++) T.par[v] = R(2) ? v - 1 : (int)R(v);
        for (int v = 0; v < i; v++) if (R(4) == 0) T.lc[v] = 1 + R(3 * k);
        T.lc[0] += i / 2;
    } else if (fam == "A6") {        // bearers almost all of one colour, one giant bunch
        path(); for (int v = 0; v < i; v += 2) T.lc[v] = 1;
        T.lc[i / 2 / 2 * 2] += 3 * i;
    } else if (fam == "B1") { path(); T.lc[0] = i + k - 1; T.lc[i - 1] = 2 * i + 1; }
    else if (fam == "B2") {          // bare path, bearers at the limit, evenly spread
        path(); ll b = i / 20;
        for (ll t = 0; t < b; t++) T.lc[(size_t)(t * (i - 1) / (b - 1))] = 1 + (t % (k + 1));
    } else if (fam == "B3") {        // spider
        int legs = i / 45, len = (i - 1) / legs, v = 1;
        for (int a = 0; a < legs; a++) {
            int p = 0;
            for (int t = 0; t < len || (a == legs - 1 && v < i); t++) { T.par[v] = p; p = v; v++; }
        }
    } else if (fam == "B4") {        // binary tree with long edges
        int len = 90; vector<int> ends{0}; int v = 1; size_t head = 0, used = 0;
        while (v < i) {
            int p = ends[head];
            for (int t = 0; t < len && v < i; t++) { T.par[v] = p; p = v; v++; }
            ends.push_back(p);
            if (++used == 2) { used = 0; head++; }
        }
    } else if (fam == "B5") {        // caterpillar-like long core, a few random bunches
        path(); T.lc[0] = 5 * k; for (ll t = 0; t < i / 40; t++) T.lc[R(i)] += 1 + R(2 * k);
    } else throw Die{"unknown family"};
    finish(T);
    return T;
}

static double L_, W0;
static std::string CTL;

struct Result { ll n; ll b; char cse; ll s; double maxdev; };

static Result run(const Tree& T, bool diff) {
    int k = G.k, g = G.g, i = T.i;
    ll n = T.n, m = n - 1;
    // wanted totals N*, M*
    vector<ll> Ns(k, n / k), Ms;
    for (ll t = 0; t < n % k; t++) Ns[t]++;              // element 0 first
    Ms = Ns; Ms[0]--;
    CHECK(G.sigma(Ns) == G.sigma(Ms), "sigma N* != sigma M*");
    bool caseA = 20 * T.b > i;
    vector<char> col(i, 0);
    for (int v = 1; v < i; v++) col[v] = !col[T.par[v]];

    // colour of the leaf at v is !col[v].  "top" = the colour of the free nodes.
    int top = 0;
    int w0v = -1;
    if (caseA) {
        ll c[2] = {0, 0};
        for (int v = 0; v < i; v++) if (T.lc[v]) c[(int)col[v]]++;
        top = c[0] >= c[1] ? 1 : 0;                        // leaves opposite the commoner bearers
    } else {
        for (int v = 0; v < i; v++) if (T.lc[v]) { w0v = v; break; }
        top = !col[w0v];
    }
    auto leafTop = [&](int v) { return !diff || (!col[v]) == top; };
    auto coreTop = [&](int v) { return col[v] == top; };
    auto zof = [&](int v, const vector<unsigned char>& x) { return diff ? (int)x[v] : G.neg(x[v]); };
    auto eval = [&](int a, int b, const vector<unsigned char>& x) {   // value of core edge ab
        if (!diff) return G.add(x[a], x[b]);
        return coreTop(a) ? G.sub(x[a], x[b]) : G.sub(x[b], x[a]);
    };
    auto leafval = [&](int y, int z, bool isTop) { int v = G.sub(y, z); return isTop ? v : G.neg(v); };

    // how many top and bottom leaves
    ll nt = 0, nb = 0;
    for (int v = 0; v < i; v++) (leafTop(v) ? nt : nb) += T.lc[v];

    vector<unsigned char> x(i, 0);
    vector<ll> nodecnt(k, 0), edgecnt(k, 0);             // recount
    vector<ll> Nw, Mw;                                  // wanted from the free nodes
    ll s = 0; double maxdev = 0;
    auto note_dev = [&](const vector<ll>& a, double mean, double D) {
        for (ll v : a) maxdev = std::max(maxdev, std::fabs(v - mean) / D);
    };

    if (caseA) {
        ll nE = nb % k;
        // E: the first nE bottom leaves met, as (parent, number)
        vector<std::pair<int, int>> E;
        for (int v = 0; v < i && (ll)E.size() < nE; v++)
            if (!leafTop(v)) for (int t = 0; t < T.lc[v] && (ll)E.size() < nE; t++) E.push_back({v, 0});
        ll beta = (nb - nE) / k;
        // J: one top leaf at each bearer of the commoner colour (sums: every bearer)
        vector<int> J;
        for (int v = 0; v < i; v++) if (T.lc[v] && leafTop(v) && (!diff || col[v] != top)) J.push_back(v);
        ll q = J.size(), qt = nt;
        CHECK(2 * q >= T.b, "J too small");
        // linear forms F1 = sum of free bottom patterns, F2 = top patterns - sigma(N) + sigma(M)
        vector<ll> freeB(i, 0), topc(i, 0);
        for (int v = 0; v < i; v++) (leafTop(v) ? topc[v] : freeB[v]) = T.lc[v];
        for (auto& p : E) freeB[p.first]--;
        for (int v = 0; v < i; v++) x[v] = R(k);
        for (auto& p : E) p.second = R(k);
        vector<ll> nu(k, 0), mu(k, 0);
        auto wanted = [&] {
            nu.assign(k, 0); mu.assign(k, 0);
            for (int v = 0; v < i; v++) nu[x[v]]++;
            for (int v = 1; v < i; v++) mu[eval(v, T.par[v], x)]++;
            for (auto& p : E) { nu[p.second]++; mu[leafval(p.second, zof(p.first, x), false)]++; }
            Nw.assign(k, 0); Mw.assign(k, 0);
            for (int a = 0; a < k; a++) { Nw[a] = Ns[a] - nu[a] - beta; Mw[a] = Ms[a] - mu[a] - beta; }
        };
        auto F = [&](int& f1, int& f2) {
            wanted();
            f1 = 0; int P = 0;
            for (int v = 0; v < i; v++) {
                f1 = G.add(f1, G.mul(freeB[v], zof(v, x)));
                P = G.add(P, G.mul(topc[v], zof(v, x)));
            }
            f2 = G.add(G.sub(P, G.sigma(Nw)), G.sigma(Mw));
        };
        // coefficients of x[v] in F1, F2 (integers), for cheap rejection sampling
        vector<ll> c1(i, 0), c2(i, 0), e2(E.size(), 0);
        int zs = diff ? 1 : -1;
        for (int v = 0; v < i; v++) { c1[v] = zs * freeB[v]; c2[v] = zs * topc[v] + 1; }
        for (int v = 1; v < i; v++) {              // minus sigma(mu)
            int p = T.par[v];
            int sv = diff ? (coreTop(v) ? 1 : -1) : 1, sp = diff ? -sv : 1;
            c2[v] -= sv; c2[p] -= sp;
        }
        for (size_t t = 0; t < E.size(); t++) {    // bottom leaf: value x(parent) - y
            int p = E[t].first;
            c2[p] -= 1; e2[t] = 1 + 1;             // +y from nu, -(-y) from mu
        }
        int f1, f2; F(f1, f2);
        int want1 = CTL == "noC1" ? G.e[1] : 0, want2 = CTL == "noC2" ? G.e[1] : 0;
        if (nb == 0) want1 = 0;
        // places grouped by coefficients, so that rare ones are drawn often enough
        vector<vector<ll>> cl((size_t)k * k * 0 + 1);
        {
            std::vector<std::pair<std::pair<ll, ll>, ll>> key;
            auto md = [&](ll a) { return ((a % k) + k) % k; };
            vector<int> id((size_t)k * k, -1);
            cl.clear();
            for (ll v = 0; v < (ll)i + (ll)E.size(); v++) {
                size_t h = v < i ? md(c1[v]) * k + md(c2[v]) : md(e2[v - i]);
                if (id[h] < 0) { id[h] = cl.size(); cl.push_back({}); }
                cl[id[h]].push_back(v);
            }
        }
        for (ll it = 0; f1 != want1 || f2 != want2; it++) {
            CHECK(it < 4000000, "conditions not met by sampling");
            auto& cc = cl[R(cl.size())];
            ll v = cc[R(cc.size())];
            int old, nw = R(k);
            ll a, b;
            if (v < i) { old = x[v]; x[v] = nw; a = c1[v]; b = c2[v]; }
            else { old = E[v - i].second; E[v - i].second = nw; a = 0; b = e2[v - i]; }
            int d = G.sub(nw, old);
            f1 = G.add(f1, G.mul(a, d)); f2 = G.add(f2, G.mul(b, d));
        }
        int g1, g2; F(g1, g2);
        CHECK(g1 == want1 && g2 == want2, "linear forms wrong");
        double Dl = std::sqrt(2.3 * ((double)i / k) * L_);
        note_dev(Nw, (double)qt / k, Dl + 2); note_dev(Mw, (double)qt / k, Dl + 2);
        s = *std::min_element(Nw.begin(), Nw.end());
        s = std::min(s, *std::min_element(Mw.begin(), Mw.end()));
        CHECK(s > 0, "s not positive");
        vector<int> ys, ls;
        ll ba = 0, bb = 0;
        for (int a = 0; a < k; a++) {
            for (ll t = 0; t < Nw[a] - s; t++) ys.push_back(a);
            for (ll t = 0; t < Mw[a] - s; t++) ls.push_back(a);
            ba = std::max(ba, Nw[a] - s); bb = std::max(bb, Mw[a] - s);
        }
        CHECK(ys.size() == ls.size() && (ll)ys.size() == qt - k * s, "excess totals");
        swaplemma(ys, ls, ba, bb);
        vector<vector<int>> bucket(k);
        for (int v : J) bucket[zof(v, x)].push_back(v);
        vector<ll> pat(k, 0);                              // top patterns still free
        for (int v = 0; v < i; v++) if (leafTop(v)) pat[zof(v, x)] += T.lc[v];
        for (size_t t = 0; t < ys.size(); t++) {
            int z = G.sub(ys[t], ls[t]);
            CHECK(!bucket[z].empty(), "not enough free leaves with a pattern");
            bucket[z].pop_back(); pat[z]--;
            nodecnt[ys[t]]++; edgecnt[leafval(ys[t], z, true)]++;
        }
        blocks(pat, [&](int y, int z, ll t) { nodecnt[y] += t; edgecnt[leafval(y, z, true)] += t; });
        vector<ll> patb(k, 0);
        for (int v = 0; v < i; v++) if (!leafTop(v)) patb[zof(v, x)] += T.lc[v];
        for (auto& p : E) patb[zof(p.first, x)]--;
        blocks(patb, [&](int y, int z, ll t) { nodecnt[y] += t; edgecnt[leafval(y, z, false)] += t; });
        for (auto& p : E) { nodecnt[p.second]++; edgecnt[leafval(p.second, zof(p.first, x), false)]++; }
        for (int v = 0; v < i; v++) nodecnt[x[v]]++;
        for (int v = 1; v < i; v++) edgecnt[eval(v, T.par[v], x)]++;
    } else {
        // ---- case B ----
        // good nodes, and a greedy choice of q of them of the top colour
        vector<char> X(i, 0), bad(i, 0);
        for (int v = 0; v < i; v++) X[v] = T.lc[v] > 0 || T.deg[v] >= 3;
        for (int v = 0; v < i; v++) if (X[v]) bad[v] = 1;
        for (int v = 1; v < i; v++) { if (X[v]) bad[T.par[v]] = 1; if (X[T.par[v]]) bad[v] = 1; }
        ll nbad = 0, good[2] = {0, 0};
        for (int v = 0; v < i; v++) { if (bad[v]) nbad++; else { CHECK(T.deg[v] == 2, "good node degree"); good[(int)col[v]]++; } }
        CHECK(nbad <= 7 * T.b, "more than 7b nodes not good");
        CHECK(40 * good[0] >= 11LL * i && 40 * good[1] >= 11LL * i, "colour of good nodes");
        vector<int> nbr1(i, -1), nbr2(i, -1);
        for (int v = 1; v < i; v++) {
            int p = T.par[v];
            (nbr1[v] < 0 ? nbr1[v] : nbr2[v]) = p;
            (nbr1[p] < 0 ? nbr1[p] : nbr2[p]) = v;
        }
        ll q = (i + 10) / 11;
        vector<char> used(i, 0);
        vector<int> I;
        for (int u = 0; u < i && (ll)I.size() < q; u++) {
            if (bad[u] || col[u] != top) continue;
            int a = nbr1[u], b = nbr2[u];
            if (used[u] || used[a] || used[b]) continue;
            used[u] = used[a] = used[b] = 1; I.push_back(u);
        }
        CHECK((ll)I.size() == q, "greedy found too few");
        vector<ll> nj(g + 1, 0);
        for (int j = 1; j <= g; j++) { ll t = (q + 4 * g - 1) / (4 * g); nj[j] = (t + k - 1) / k * k; nj[0] -= nj[j]; }
        nj[0] += q;
        CHECK(2 * nj[0] >= q, "class 0 too small");
        vector<int> cls(q);
        { size_t p = 0; for (int j = 0; j <= g; j++) for (ll t = 0; t < nj[j]; t++) cls[p++] = j; }
        // E (top leaves, with w0) and E' (bottom leaves)
        ll nE = nt % (2 * k); if (nE == 0) nE = 2 * k;
        ll nE2 = nb % (2 * k);
        vector<std::pair<int, int>> E, E2;
        E.push_back({w0v, 0});
        for (int v = 0; v < i; v++) {
            if (!T.lc[v]) continue;
            vector<std::pair<int, int>>& S = leafTop(v) ? E : E2;
            ll cap = leafTop(v) ? nE : nE2;
            for (int t = (v == w0v); t < T.lc[v] && (ll)S.size() < cap; t++) S.push_back({v, 0});
        }
        CHECK((ll)E.size() == nE && (ll)E2.size() == nE2, "E sizes");
        CHECK((nt - nE) % (2 * k) == 0 && (nb - nE2) % (2 * k) == 0 && nt >= nE, "block parity");
        ll beta = (nt - nE + nb - nE2) / k;
        CHECK(beta % 2 == 0, "block number odd");
        vector<ll> freeT(i, 0), freeB(i, 0);
        for (int v = 0; v < i; v++) (leafTop(v) ? freeT : freeB)[v] = T.lc[v];
        for (auto& p : E) freeT[p.first]--;
        for (auto& p : E2) freeB[p.first]--;
        vector<int> bearers;
        for (int v = 0; v < i; v++) if (T.lc[v]) bearers.push_back(v);
        // v' of each u is nbr2, v is nbr1
        vector<int> twin(i, -1), twinj(i, 0);
        vector<char> isI(i, 0);
        for (ll t = 0; t < q; t++) { int u = I[t]; isI[u] = 1; twin[nbr2[u]] = nbr1[u]; twinj[nbr2[u]] = cls[t]; }
        for (int v = 0; v < i; v++) if (!isI[v] && twin[v] < 0) x[v] = R(k);
        for (auto& p : E) p.second = R(k);
        for (auto& p : E2) p.second = R(k);
        auto settwins = [&] {
            for (int v = 0; v < i; v++) if (twin[v] >= 0) {
                int a = twin[v];
                int z = G.add(zof(a, x), G.e[twinj[v]]);
                x[v] = diff ? z : G.neg(z);
            }
        };
        // (C1),(C1'): only the bearers' numbers enter; rejection
        for (ll it = 0;; it++) {
            CHECK(it < 100000, "C1 not met by sampling");
            int f1 = 0, f1b = 0;
            for (int v : bearers) {
                f1 = G.add(f1, G.mul(freeT[v], zof(v, x)));
                f1b = G.add(f1b, G.mul(freeB[v], zof(v, x)));
            }
            if (CTL == "noC1" ? (f1 != 0) : (f1 == 0 && f1b == 0)) break;
            for (int v : bearers) x[v] = R(k);
        }
        settwins();
        vector<ll> nu, mu;
        auto wanted = [&] {
            nu.assign(k, 0); mu.assign(k, 0);
            for (int v = 0; v < i; v++) if (!isI[v]) nu[x[v]]++;
            for (int v = 1; v < i; v++) if (!isI[v] && !isI[T.par[v]]) mu[eval(v, T.par[v], x)]++;
            for (auto& p : E) { nu[p.second]++; mu[leafval(p.second, zof(p.first, x), true)]++; }
            for (auto& p : E2) { nu[p.second]++; mu[leafval(p.second, zof(p.first, x), false)]++; }
            Nw.assign(k, 0); Mw.assign(k, 0);
            for (int a = 0; a < k; a++) { Nw[a] = Ns[a] - nu[a] - beta; Mw[a] = Ms[a] - mu[a] - beta; }
        };
        auto sumz = [&] { int r = 0; for (ll t = 0; t < q; t++) r = G.add(r, zof(nbr1[I[t]], x)); return r; };
        auto F2 = [&] {                                  // 2 Sz - 2 sigma N + sigma M
            wanted();
            int sz = sumz();
            return G.add(G.sub(G.add(sz, sz), G.add(G.sigma(Nw), G.sigma(Nw))), G.sigma(Mw));
        };
        // (C2) by the number y on w0 alone: it enters F2 as +y and enters nothing else
        {
            E[0].second = 0;
            int f = F2();
            E[0].second = G.neg(f);
            if (CTL == "noC2") E[0].second = G.add(G.neg(f), G.e[1]);
            CHECK(F2() == (CTL == "noC2" ? G.e[1] : 0), "w0 does not solve C2");
        }
        wanted();
        ll qq = 0, qm = 0; for (int a = 0; a < k; a++) { qq += Nw[a]; qm += Mw[a]; }
        CHECK(qq == q && qm == 2 * q, "wanted totals");
        double Dl = std::sqrt(3.0 * ((double)i / k) * L_);
        note_dev(Nw, (double)q / k, Dl + 1); note_dev(Mw, 2.0 * q / k, Dl + 1);
        s = Nw[0];
        for (int a = 0; a < k; a++) s = std::min(s, std::min(Nw[a], Mw[a] >= 0 ? Mw[a] / 2 : -1));
        s -= 6 * g;
        CHECK(s > 0, "s not positive");
        vector<ll> a(k), b(k);
        ll D = 0;
        for (int c = 0; c < k; c++) { a[c] = Nw[c] - s; b[c] = Mw[c] - 2 * s; D += a[c]; }
        ll Db = 0; for (ll v : b) Db += v; CHECK(Db == 2 * D && D == q - k * s && D >= 6 * g * k, "excess totals");
        // pairs
        struct Pair { int type, top; };
        vector<Pair> P;
        vector<ll> left = b;
        auto use = [&](int type, int t) {
            P.push_back({type, t});
            left[t]--; left[G.sub(t, G.e[type])]--;
        };
        // odd counts: the tree a -> a - e_i, i the first nonzero coordinate
        {
            vector<std::pair<int, int>> order;
            for (int c = 1; c < k; c++) { int h = 0; for (int j = 1; j <= g; j++) h += G.coord(c, j); order.push_back({-h, c}); }
            std::sort(order.begin(), order.end());
            for (auto& o : order) {
                int c = o.second, j = 1; while (G.coord(c, j) == 0) j++;
                if (left[c] & 1) use(j, c);
            }
            CHECK(!(left[0] & 1), "odd count left at 0");
        }
        vector<ll> t_(g + 1, 0);
        for (auto& p : P) t_[p.type]++;
        for (int j = 1; j <= g; j++)
            if (k % 2 == 0 && G.d[j - 1] % 2 == 1 && (t_[j] - nj[j]) % 2 != 0 && CTL != "noparity")
                for (int h = 0; h < G.d[j - 1]; h++) use(j, G.mul(h, G.e[j]));
        t_.assign(g + 1, 0); for (auto& p : P) t_[p.type]++;
        // moves
        for (int j = 1; j <= g; j++) {
            // cycles of the even factors add d_j pairs
            ll c = t_[j] + (G.d[j - 1] % 2 == 0 ? G.d[j - 1] : 0);
            int r = 0;
            for (int h = 1; h <= k; h++) if ((c + 2 * h - nj[j]) % k == 0) { r = h; break; }
            if (!r) { CHECK(CTL == "noparity", "no r for type count"); r = 1; }
            for (int c0 = 0; c0 < r; c0++) for (int twice = 0; twice < 2; twice++) use(j, G.add(c0, G.e[j]));
        }
        // full cycles, then trade to half where needed
        vector<size_t> cyc(g + 1, 0);
        for (int j = 1; j <= g; j++) if (G.d[j - 1] % 2 == 0) {
            cyc[j] = P.size();
            for (int h = 0; h < G.d[j - 1]; h++) use(j, G.mul(h, G.e[j]));
        }
        for (int c = 0; c < k; c++) CHECK(left[c] >= 0 && !(left[c] & 1), "values overused");
        for (int c = 0; c < k; c++) while (left[c] > 0) { use(0, c); }
        CHECK((ll)P.size() == D, "number of pairs");
        t_.assign(g + 1, 0); for (auto& p : P) t_[p.type]++;
        if (CTL != "noparity") for (int j = 1; j <= g; j++) CHECK((t_[j] - nj[j]) % k == 0 && t_[j] >= 2 && t_[j] <= 5 * k, "type count");
        int Sz = sumz();
        auto Zof = [&] { int z = G.sigma(a); for (auto& p : P) z = G.sub(z, p.top); return z; };
        int dz = G.sub(Zof(), Sz);
        if (CTL != "noparity") CHECK(G.add(dz, dz) == 0, "2(Z - Sz) != 0");
        if (CTL != "notrade")
            for (int j = 1; j <= g; j++) if (G.coord(dz, j) != 0) {
                int dj = G.d[j - 1];
                if (CTL == "noparity" && dj % 2) continue;
                CHECK(dj % 2 == 0, "odd coordinate off");
                for (int h = 0; h < dj; h++) P[cyc[j] + h].top = G.mul(2 * (h / 2) + 1, G.e[j]);
            }
        if (CTL == "") CHECK(Zof() == Sz, "Z != Sz");
        {   // the values are still used exactly
            vector<ll> u(k, 0);
            for (auto& p : P) { u[p.top]++; u[G.sub(p.top, G.e[p.type])]++; }
            for (int c = 0; c < k; c++) CHECK(u[c] == b[c], "pair values");
        }
        // supply by (class, pattern)
        vector<vector<vector<int>>> bucket(g + 1, vector<vector<int>>(k));
        for (ll t = 0; t < q; t++) bucket[cls[t]][zof(nbr1[I[t]], x)].push_back(I[t]);
        vector<int> patI(g + 1, 0);
        for (ll t = 0; t < q; t++) patI[cls[t]] = G.add(patI[cls[t]], zof(nbr1[I[t]], x));
        vector<ll> arem = a;
        auto place = [&](int j, int y, int top_) {
            int z = G.sub(y, top_);
            CHECK(!bucket[j][z].empty(), "not enough free nodes with a pattern");
            int u = bucket[j][z].back(); bucket[j][z].pop_back();
            x[u] = y;
        };
        // types 1..g
        for (int j = 1; j <= g; j++) {
            vector<int> tops; for (auto& p : P) if (p.type == j) tops.push_back(p.top);
            if (tops.empty()) continue;
            vector<int> ys, mult(k, 0);
            int sum = patI[j];
            for (int t : tops) sum = G.add(sum, t);
            int c = 0;
            for (size_t h = 0; h + 1 < tops.size(); h++) {
                while (mult[c % k] >= 5 || arem[c % k] <= 0) { c++; CHECK(c < 100 * k, "values short"); }
                ys.push_back(c % k); mult[c % k]++; arem[c % k]--; sum = G.sub(sum, c % k); c++;
            }
            if (CTL != "") { if (arem[sum] <= 0) for (int h = 0; h < k; h++) if (arem[h] > 0) { sum = h; break; } }
            CHECK(arem[sum] > 0, "last value not available");
            ys.push_back(sum); arem[sum]--;
            swaplemma(ys, tops, 6, 5);
            for (size_t h = 0; h < ys.size(); h++) place(j, ys[h], tops[h]);
        }
        // type 0
        {
            vector<int> ys, tops;
            for (auto& p : P) if (p.type == 0) tops.push_back(p.top);
            for (int c = 0; c < k; c++) for (ll h = 0; h < arem[c]; h++) ys.push_back(c);
            CHECK(ys.size() == tops.size(), "type 0 totals");
            vector<ll> u(k, 0), v(k, 0);
            for (int c : ys) u[c]++; for (int c : tops) v[c]++;
            ll bu = *std::max_element(u.begin(), u.end()), bv = *std::max_element(v.begin(), v.end());
            swaplemma(ys, tops, bu, bv);
            for (size_t h = 0; h < ys.size(); h++) place(0, ys[h], tops[h]);
        }
        // the rest of I: blocks, class by class
        for (int j = 0; j <= g; j++) {
            vector<ll> c(k, 0);
            for (int z = 0; z < k; z++) c[z] = bucket[j][z].size();
            blocks(c, [&](int y, int z, ll t) {
                for (ll h = 0; h < t; h++) { CHECK(!bucket[j][z].empty(), "block"); x[bucket[j][z].back()] = y; bucket[j][z].pop_back(); }
            });
        }
        // free leaves in blocks
        vector<ll> pt(k, 0), pb(k, 0);
        for (int v = 0; v < i; v++) (leafTop(v) ? pt : pb)[zof(v, x)] += T.lc[v];
        for (auto& p : E) pt[zof(p.first, x)]--;
        for (auto& p : E2) pb[zof(p.first, x)]--;
        blocks(pt, [&](int y, int z, ll t) { nodecnt[y] += t; edgecnt[leafval(y, z, true)] += t; });
        blocks(pb, [&](int y, int z, ll t) { nodecnt[y] += t; edgecnt[leafval(y, z, false)] += t; });
        for (auto& p : E) { nodecnt[p.second]++; edgecnt[leafval(p.second, zof(p.first, x), true)]++; }
        for (auto& p : E2) { nodecnt[p.second]++; edgecnt[leafval(p.second, zof(p.first, x), false)]++; }
        for (int v = 0; v < i; v++) nodecnt[x[v]]++;
        for (int v = 1; v < i; v++) edgecnt[eval(v, T.par[v], x)]++;
    }
    // ---- recount against the definition ----
    ll tn = 0, te = 0; for (int c = 0; c < k; c++) { tn += nodecnt[c]; te += edgecnt[c]; }
    CHECK(tn == n && te == m, "recount totals");
    if (diff) {
        for (int c = 0; c < k; c++) {
            ll wn = m / k + (c <= m % k ? 1 : 0);                 // c among 0..m
            ll we = wn - (c == 0 ? 1 : 0);                        // c among 1..m
            CHECK(nodecnt[c] == wn, "node residues wrong");
            CHECK(edgecnt[c] == we, "edge residues wrong");
        }
    } else {
        ll a = *std::min_element(nodecnt.begin(), nodecnt.end()), b = *std::max_element(nodecnt.begin(), nodecnt.end());
        CHECK(b - a <= 1, "node counts differ by 2");
        a = *std::min_element(edgecnt.begin(), edgecnt.end()), b = *std::max_element(edgecnt.begin(), edgecnt.end());
        CHECK(b - a <= 1, "edge counts differ by 2");
    }
    return {n, T.b, caseA ? 'A' : 'B', s, maxdev};
}

int main(int argc, char** argv) {
    if (argc > 1 && !strcmp(argv[1], "hall")) {
        // Hall on its own: random zero-sum sequences in many groups
        const char* gs[] = {"2","3","4","5","6","7","8","9","12","16","31","32","2,2","2,4","3,3","2,6","4,4","2,2,2","2,2,2,2","5,5","3,9","2,2,8"};
        rng.seed(5);
        ll tot = 0;
        for (const char* s : gs) {
            vector<int> d; for (const char* p = s; *p;) { d.push_back(atoi(p)); p = strchr(p, ','); if (!p) break; p++; }
            G = Group(); G.init(d);
            for (int it = 0; it < 3000; it++) {
                vector<int> z(G.k), y; int sum = 0;
                int spread = 1 + R(G.k);
                for (int i = 0; i + 1 < G.k; i++) { z[i] = R(spread); sum = G.add(sum, z[i]); }
                z[G.k - 1] = G.neg(sum);
                try { if (!hall(z, y)) { printf("hall FAIL in %s\n", s); return 1; } }
                catch (Die& e) { printf("hall FAIL in %s: %s\n", s, e.why.c_str()); return 1; }
                tot++;
            }
        }
        printf("hall: %lld sequences in 22 groups OK\n", tot);
        return 0;
    }
    if (argc < 6) { fprintf(stderr, "usage\n"); return 2; }
    vector<int> d; for (const char* p = argv[1]; *p;) { d.push_back(atoi(p)); p = strchr(p, ','); if (!p) break; p++; }
    G.init(d);
    bool diff = !strcmp(argv[2], "diff");
    std::string fam = argv[3];
    double scale = atof(argv[4]);
    rng.seed(atoi(argv[5]));
    CTL = argc > 6 ? argv[6] : "";
    NOHALL = CTL == "nohall";
    int k = G.k;
    L_ = std::log(32.0 * pow(k, 4));
    W0 = std::max(4e5 * L_, 400.0 * G.g * std::log(16.0 * G.g * pow(k, 4)));
    int i = (int)std::ceil(scale * W0 * k);
    try {
        Tree T = make(fam, i);
        Result r = run(T, diff);
        printf("OK   %-7s %-4s %s x%g k=%d i=%d n=%lld b=%lld case %c s=%lld dev/Delta=%.2f\n",
               argv[1], argv[2], argv[3], scale, k, T.i, r.n, r.b, r.cse, r.s, r.maxdev);
    } catch (Die& e) {
        printf("FAIL %-7s %-4s %s x%g i=%d %s: %s\n", argv[1], argv[2], argv[3], scale, i, CTL.c_str(), e.why.c_str());
        return 1;
    }
    return 0;
}
