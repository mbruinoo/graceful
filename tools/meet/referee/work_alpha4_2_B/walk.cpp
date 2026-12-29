// walk rows.txt rows | walk (Lemma A) | short (words to 27 nodes) | whole N SEED (whole trees)
#include "common.h"
#include <array>
#include <cassert>
#include <unordered_map>
const int CAP = 64;                                   // entry "cap"; entries 0..63 are numbers p
struct Block { int h, q; string w; vector<int> own; };   // own in site order; a cap block (h==CAP) lists the cap first
static vector<Block> BL;
// turned round: own -> size-1-own, letters reversed
static vector<int> turnedNums(const Row &r) {
    Tree t = treeOf(r.w, r.T); int sz[2] = {0, 0}; for (int c : t.col) sz[c]++;
    vector<vector<int>> grp; int i = r.T ? 1 : 0;
    for (char c : r.w) { int k = nodes(lid(c)); vector<int> g; for (int j = 0; j < k; j++, i++) g.push_back(sz[t.col[i]] - 1 - r.num[i]); grp.push_back(g); }
    vector<int> out; for (int g = (int)grp.size() - 1; g >= 0; g--) out.insert(out.end(), grp[g].begin(), grp[g].end());
    if (r.T) out.push_back(sz[t.col[0]] - 1 - r.num[0]);
    return out;
}
struct TN { int ch[NL]; uint64_t exit = 0; int blk[1] = {0}; std::map<int, int> ex; TN() { for (int &c : ch) c = -1; } };   // ex: exit place -> block
static vector<TN> TR; static int ROOT[CAP + 1];
static void insert(int b) {
    const Block &B = BL[b]; assert(B.q < 64);
    if (ROOT[B.h] < 0) { ROOT[B.h] = TR.size(); TR.emplace_back(); }
    int x = ROOT[B.h];
    for (char c : B.w) { int l = lid(c); if (TR[x].ch[l] < 0) { TR[x].ch[l] = TR.size(); TR.emplace_back(); } x = TR[x].ch[l]; }
    TR[x].exit |= 1ULL << B.q; TR[x].ex.emplace(B.q, b);
}
static void build(const vector<Row> &R) {
    for (int i = 0; i <= CAP; i++) ROOT[i] = -1;
    for (const Row &r : R) {
        if (!r.T) {
            BL.push_back({r.p, r.q, r.w, r.num});
            BL.push_back({r.q, r.p, string(r.w.rbegin(), r.w.rend()), turnedNums(r)});
        } else {
            BL.push_back({CAP, r.q, r.w, r.num});
            BL.push_back({r.q, r.num[0], string(r.w.rbegin(), r.w.rend()) + "e", turnedNums(r)});
        }
    }
    for (size_t b = 0; b < BL.size(); b++) { assert(BL[b].h <= CAP); insert(b); }
    // every block used, turned ones included, is tested from the definition
    for (const Block &B : BL) { Row r{B.h == CAP, B.h == CAP ? -1 : B.h, B.q, B.w, B.own}; if (!rowOk(r)) { fprintf(stderr, "bad block %s\n", B.w.c_str()); exit(1); } }
}
static int ADD[NL][NL];
// ---- the automaton with identical continuations merged
struct Node { std::array<int, NL> ch; uint64_t exit; bool kids; };
static vector<Node> C; static int CR[CAP + 1];
static void minimise() {
    vector<int> cls(TR.size(), -1); std::map<std::pair<std::array<int, NL>, uint64_t>, int> id;
    for (int x = (int)TR.size() - 1; x >= 0; x--) {            // children have larger indices than parents
        std::array<int, NL> k; bool any = false;
        for (int l = 0; l < NL; l++) { k[l] = TR[x].ch[l] < 0 ? -1 : cls[TR[x].ch[l]]; if (k[l] >= 0) any = true; }
        auto it = id.find({k, TR[x].exit});
        if (it == id.end()) { it = id.emplace(std::make_pair(k, TR[x].exit), (int)C.size()).first; C.push_back({k, TR[x].exit, any}); }
        cls[x] = it->second;
    }
    for (int h = 0; h <= CAP; h++) CR[h] = ROOT[h] < 0 ? -1 : cls[ROOT[h]];
}
typedef vector<int> Set;                               // sorted: 0..63 = done q; 64+c = open class c
static Set stepSet(const Set &S, int lam) {
    static vector<int> src; src.clear();
    for (int x : S) if (x < 64) { if (CR[x] >= 0) src.push_back(CR[x]); } else src.push_back(x - 64);
    unsigned Z = 0;
    for (int s : src) for (int u = 0; u < NL; u++) { int c = C[s].ch[u]; if (c >= 0 && (C[c].exit & 1)) Z |= 1u << u; }
    for (bool more = Z != 0; more;) {
        more = false;
        for (int a = 0; a < NL; a++) if (Z >> a & 1) for (int b = 0; b < NL; b++) {
            int s = ADD[a][b], c = CR[0] < 0 ? -1 : C[CR[0]].ch[b];
            if (s >= 0 && c >= 0 && (C[c].exit & 1) && !(Z >> s & 1)) { Z |= 1u << s; more = true; }
        }
    }
    uint64_t D = 0; static Set O; O.clear();
    auto rd = [&](int s, int k) { int c = C[s].ch[k]; if (c < 0) return; D |= C[c].exit; if (C[c].kids) O.push_back(64 + c); };
    for (int s : src) rd(s, lam);
    if (CR[0] >= 0) for (int a = 0; a < NL; a++) if (Z >> a & 1) for (int b = 0; b < NL; b++) if (ADD[a][b] == lam) rd(CR[0], b);
    std::sort(O.begin(), O.end()); O.erase(std::unique(O.begin(), O.end()), O.end());
    Set N; for (int q = 0; q < 64; q++) if (D >> q & 1) N.push_back(q);
    N.insert(N.end(), O.begin(), O.end()); return N;
}
static bool hasDone(const Set &S) { return !S.empty() && S[0] < 64; }
static Set startSet() { Set S = {0}; if (CR[CAP] >= 0) S.push_back(64 + CR[CAP]); return S; }
// kinds: 0,1 = X-even,X-odd; 2,3 = Y-even,Y-odd; 4 = never
static int kind(int k, int l) {
    char c = LET[l];
    if (k < 2 && (c == 'e' || c == '0')) return 2 + k;
    if ((k == 2 || k == 3) && (c == 'a' || c == 'c')) return 1 - (k - 2);
    return 4;
}
// ---- set-trie: is there a stored set inside S with node count >= n ?
struct ST { vector<std::pair<int, int>> ch; int here = -1, below = -1; };
struct SetTrie {
    vector<ST> a{ST()};
    void add(const Set &S, int n) {
        int x = 0; a[0].below = std::max(a[0].below, n);
        for (int e : S) {
            auto &v = a[x].ch; auto it = std::lower_bound(v.begin(), v.end(), std::make_pair(e, -1)); int y;
            if (it != v.end() && it->first == e) y = it->second; else { y = a.size(); v.insert(it, {e, y}); a.emplace_back(); }
            x = y; a[x].below = std::max(a[x].below, n);
        }
        a[x].here = std::max(a[x].here, n);
    }
    bool find(int x, const Set &S, size_t i, int n) const {
        const ST &t = a[x]; if (t.here >= n) return true;
        size_t j = 0; const auto &v = t.ch;
        while (j < v.size() && i < S.size()) {
            if (v[j].first < S[i]) j = std::lower_bound(v.begin() + j, v.end(), std::make_pair(S[i], -1)) - v.begin();
            else if (v[j].first > S[i]) i = std::lower_bound(S.begin() + i, S.end(), v[j].first) - S.begin();
            else { if (a[v[j].second].below >= n && find(v[j].second, S, i + 1, n)) return true; i++; j++; }
        }
        return false;
    }
};
static int walk() {
    struct St { Set S; int k, n, par, l; };
    vector<St> all; SetTrie T[5]; std::map<int, vector<int>> todo; long bad = 0, done = 0;
    auto word = [&](int i) { string w; for (; all[i].par >= 0; i = all[i].par) w += LET[all[i].l]; return string(w.rbegin(), w.rend()); };
    auto offer = [&](Set &&S, int k, int n, int par, int l) {
        if (T[k].find(0, S, 0, n) || (k != 4 && T[4].find(0, S, 0, n))) return;
        T[k].add(S, n); all.push_back({std::move(S), k, n, par, l}); todo[all.back().S.size()].push_back(all.size() - 1);
        const St &s = all.back();
        if (!(s.n <= 26 || s.k == 3 || hasDone(stepSet(s.S, 0)))) { if (bad++ < 10) printf("REFUSED %se (%d nodes)\n", word(all.size() - 1).c_str(), s.n + 1); }
    };
    offer(startSet(), 0, 1, -1, -1);
    while (!todo.empty()) {
        auto it = todo.begin(); if (it->second.empty()) { todo.erase(it); continue; }
        int i = it->second.back(); it->second.pop_back(); done++;
        for (int l = 0; l < NL; l++) {
            Set N = stepSet(all[i].S, l); offer(std::move(N), kind(all[i].k, l), std::min(28, all[i].n + nodes(l)), i, l);
        }
        if (done % 100000 == 0) fprintf(stderr, "expanded %ld kept %zu bad %ld\n", done, all.size(), bad);
    }
    printf("walk: %zu states kept, all expanded (%ld), %ld refused\n", all.size(), done, bad);
    return bad != 0;
}
// ---- every word v e with at most 27 nodes
struct VH { size_t operator()(const Set &v) const { size_t h = v.size(); for (int x : v) h = h * 1000003u ^ x; return h; } };
static int shortWords() {
    std::unordered_map<Set, int, VH> id; vector<const Set *> sets; vector<std::array<int, NL>> to; vector<char> ok;
    auto intern = [&](Set &&S) {
        auto r = id.emplace(std::move(S), (int)sets.size());
        if (r.second) { sets.push_back(&r.first->first); std::array<int, NL> a; a.fill(-1); to.push_back(a); ok.push_back(hasDone(stepSet(r.first->first, 0))); }
        return r.first->second;
    };
    long total = 0, missed = 0; string v; FILE *out = fopen("missed27.txt", "w");
    auto rec = [&](auto &&self, int s, int n) -> void {
        total++; if (!ok[s]) { missed++; fprintf(out, "%se\n", v.c_str()); }
        for (int l = 0; l < NL; l++) if (n + nodes(l) <= 26) {
            if (to[s][l] < 0) { int t = intern(stepSet(*sets[s], l)); to[s][l] = t; }
            v.push_back(LET[l]); self(self, to[s][l], n + nodes(l)); v.pop_back();
        }
    };
    rec(rec, intern(startSet()), 1); fclose(out);
    printf("words with at most 27 nodes: %ld, without a chain: %ld (%zu distinct sets)\n", total, missed, sets.size());
    return 0;
}
// ---- whole trees: the same reading with back pointers, then the joins of section 4
typedef std::pair<int, int> Cf;                        // (0,q) done q; (1,x) open at trie node x
struct Src { int how; Cf prev; int mu; };              // how 0: open config prev; 1: ring from done prev; 2: shared, after Z(mu)
struct Got { Src src; int blk; };                      // blk: block finished (done configs only)
struct ZW { Src src; int blk; int mu1; };              // Z(mu): either src finishes blk (mu1<0), or Z(mu1) then one-letter blk
struct Level { std::map<Cf, Got> cf; std::map<int, ZW> Z; };
static std::mt19937 RNG;
static Level readLetter(const std::map<Cf, Got> &S, int lam) {
    Level L; vector<std::pair<int, Src>> src;
    for (auto &kv : S) if (kv.first.first == 1) src.push_back({kv.first.second, {0, kv.first, -1}});
        else if (ROOT[kv.first.second] >= 0) src.push_back({ROOT[kv.first.second], {1, kv.first, -1}});
    std::shuffle(src.begin(), src.end(), RNG);
    for (auto &s : src) for (int u = 0; u < NL; u++) { int c = TR[s.first].ch[u]; if (c >= 0 && (TR[c].exit & 1)) L.Z.emplace(u, ZW{s.second, TR[c].ex[0], -1}); }
    for (bool more = !L.Z.empty(); more;) {
        more = false;
        for (int a = 0; a < NL; a++) if (L.Z.count(a)) for (int b = 0; b < NL; b++) {
            int s = ADD[a][b], c = ROOT[0] < 0 ? -1 : TR[ROOT[0]].ch[b];
            if (s >= 0 && c >= 0 && (TR[c].exit & 1) && !L.Z.count(s)) { L.Z.emplace(s, ZW{{2, {0, 0}, a}, TR[c].ex[0], a}); more = true; }
        }
    }
    auto rd = [&](int x, Src s, int k) {
        int c = TR[x].ch[k]; if (c < 0) return;
        for (auto &qb : TR[c].ex) L.cf.emplace(Cf{0, qb.first}, Got{s, qb.second});
        for (int l = 0; l < NL; l++) if (TR[c].ch[l] >= 0) { L.cf.emplace(Cf{1, c}, Got{s, -1}); break; }
    };
    // shared sources get an equal chance of being recorded first
    bool sharedFirst = RNG() & 1;
    auto shared = [&] { if (ROOT[0] >= 0) for (auto &z : L.Z) for (int b = 0; b < NL; b++) if (ADD[z.first][b] == lam) rd(ROOT[0], {2, {0, 0}, z.first}, b); };
    if (sharedFirst) shared();
    for (auto &s : src) rd(s.first, s.second, lam);
    if (!sharedFirst) shared();
    return L;
}
struct Use { int blk; bool shared; };
static int RING, SHARED, SHDC, TURNEDCAP;
// the blocks, in order, of the chain that ends with block `blk`, whose last letter read is letter i (0-based) from source s
static void chain(const vector<Level> &L, int i, Src s, int blk, vector<Use> &out) {
    int j = i;                                          // letter at which the block's source was read
    while (s.how == 0 && j > 0) { const Got &g = L[j - 1].cf.at(s.prev); s = g.src; j--; }   // an open prev was made at letter j-1
    if (s.how == 0) out.push_back({blk, false});   // still open since the start: a cap block
    else if (s.how == 1) { if (j > 0) { const Got &g = L[j - 1].cf.at(s.prev); if (g.blk >= 0) chain(L, j - 1, g.src, g.blk, out); } out.push_back({blk, false}); }
    else {
        const ZW &z = L[j].Z.at(s.mu);
        if (z.mu1 < 0) chain(L, j, z.src, z.blk, out); else chain(L, j, Src{2, {0, 0}, z.mu1}, z.blk, out);
        out.push_back({blk, true});
    }
}
static bool buildTree(const string &word, const vector<Use> &uses) {
    Tree t = treeOf(word, true); int n = t.par.size();
    vector<int> own(n, -1), first;                        // first[i]: first site of spine letter i (1-based); 0 is the cap
    first.push_back(0); { int k = 1; for (char c : word) { first.push_back(k); k += nodes(lid(c)); } }
    vector<vector<char>> taken(word.size() + 1);           // branches of each letter already used
    for (size_t i = 1; i <= word.size(); i++) taken[i].assign(BR[lid(word[i - 1])].size(), 0);
    int pos = 0, cnt[2] = {0, 0}; int lastPlace = 0;        // pos: last spine node of S (letter index)
    auto place = [&](int g, int v) { if (own[g] >= 0) return own[g] == v; own[g] = v; cnt[t.col[g]]++; return true; };
    for (size_t u = 0; u < uses.size(); u++) {
        const Block &B = BL[uses[u].blk];
        bool cap = B.h == CAP, sh = uses[u].shared;
        if (cap != false && u != 0) return false;
        if (u == 0 && !cap) { if (!place(0, 0)) return false; }
        Tree bt = treeOf(B.w, cap);
        int bs[2] = {0, 0}; for (int c : bt.col) bs[c]++;
        if (!cap && !sh && B.h != lastPlace) return false;                      // ring: entry p = current place
        if (sh && (lastPlace != 0 || B.h != 0 || pos == 0)) return false;       // shared: place 0, p = 0, a letter there
        // the block's nodes in the global tree
        vector<int> g(bt.par.size(), -1); int i = 0, letter = sh ? pos : pos + 1;
        if (cap) { g[0] = 0; i = 1; letter = 1; }
        for (size_t c = 0; c < B.w.size(); c++, letter++) {
            if (letter > (int)word.size()) return false;
            int gl = lid(word[letter - 1]), bl = lid(B.w[c]), sp = first[letter];
            g[i++] = sp;
            for (int k : BR[bl]) {                                            // match by number of leaves
                int off = sp + 1, z = -1;
                for (size_t x = 0; x < BR[gl].size(); x++) { if (z < 0 && BR[gl][x] == k && !taken[letter][x]) { z = x; taken[letter][x] = 1; g[i] = off; } off += 1 + BR[gl][x]; }
                if (z < 0) return false;
                for (int a = 1; a <= k; a++) g[i + a] = g[i] + a;
                i += 1 + k;
            }
        }
        // shifts of section 4
        int fnode = cap ? 0 : first[sh ? pos : pos + 1];
        int F = t.col[fnode], E = 1 - F;                        // ring: f's colour is F
        int shiftF, shiftO;                                     // added to block nodes of f's colour / the other
        if (cap) { shiftF = shiftO = 0; }
        else if (!sh) { shiftF = cnt[F]; shiftO = cnt[E]; }
        else { shiftF = cnt[F] - 1; shiftO = cnt[E]; }          // here F is the shared node's colour
        vector<std::pair<int, int>> put;
        for (size_t x = 0; x < bt.par.size(); x++) put.push_back({g[x], B.own[x] + (bt.col[x] == bt.col[bt.spine[0]] ? shiftF : shiftO)});
        for (auto &pv : put) if (!place(pv.first, pv.second)) return false;
        if (sh) { SHARED++; if (word[pos - 1] == '3') SHDC++; } else if (!cap) RING++;
        pos = sh ? pos + (int)B.w.size() - 1 : (cap ? (int)B.w.size() : pos + (int)B.w.size());
        lastPlace = B.q;
        
    }
    if (pos != (int)word.size()) return false;
    for (int x : own) if (x < 0) return false;
    return isSum(t, own) && isAlpha(t, own);
}
static int nodeCount(const string &w) { int n = 1; for (char c : w) n += nodes(lid(c)); return n; }
static bool parityFromDegrees(const Tree &t) {
    int n = t.par.size(); if (n < 2) return false; vector<int> d(n, 0); for (int i = 1; i < n; i++) d[i]++, d[t.par[i]]++;
    for (int oc = 0; oc < 2; oc++) {
        bool ok = true; long l = 0; for (int i = 0; i < n; i++) { if ((d[i] & 1) != (t.col[i] == oc)) ok = false; if (t.col[i] == oc) l++; }
        long m = n - 1; if (ok && ((m * (m - 1) / 2 - l * (l - 1) / 2) & 1)) return true;
    }
    return false;
}
static int whole(int N, unsigned seed) {
    RNG.seed(seed); int built = 0, wrong = 0, skipped = 0, maxn = 0, byKind[4] = {0, 0, 0, 0};
    for (int tries = 0; built + wrong < N && tries < 4 * N; tries++) {
        int typ = tries % 4; string w; int target = 28 + RNG() % (tries % 20 == 0 ? 1973 : 273);
        string alpha = LET, motif;
        if (typ == 1) { int k = 1 + RNG() % 6; for (int i = 0; i < k; i++) motif += LET[RNG() % NL]; }
        if (typ == 2) { alpha.clear(); int k = 1 + RNG() % 3; for (int i = 0; i < k; i++) alpha += LET[RNG() % NL]; alpha += '3'; alpha += 'd'; }
        for (int i = 0; nodeCount(w) + 1 < target; i++) {
            if (typ == 0) w += LET[RNG() % NL];
            else if (typ == 1) w += motif[i % motif.size()];
            else if (typ == 2) w += alpha[RNG() % alpha.size()];
            else w += (RNG() % 8 ? 'e' : LET[RNG() % NL]);
        }
        w += 'e';
        if (parityFromDegrees(treeOf(w, true))) { skipped++; continue; }
        vector<Level> L; std::map<Cf, Got> S; S.emplace(Cf{0, 0}, Got{{1, {0, 0}, -1}, -1}); S.emplace(Cf{1, ROOT[CAP]}, Got{{1, {0, 0}, -1}, -1});
        for (size_t i = 0; i < w.size() && !S.empty(); i++) { L.push_back(readLetter(S, lid(w[i]))); S = L.back().cf; }
        vector<std::pair<Cf, Got>> fin; for (auto &kv : S) if (kv.first.first == 0) fin.push_back(kv);
        bool ok = false;
        if (L.size() == w.size() && !fin.empty()) {
            auto &f = fin[RNG() % fin.size()]; vector<Use> uses; chain(L, w.size() - 1, f.second.src, f.second.blk, uses);
            ok = buildTree(w, uses);
        }
        if (ok) { built++; byKind[typ]++; maxn = std::max(maxn, nodeCount(w) + 1); } else { wrong++; if (wrong < 5) printf("WRONG %s\n", w.c_str()); }
    }
    printf("whole trees: %d built and tested from the definition (random %d, periodic %d, few letters %d, long bare %d), %d wrong; up to %d nodes; %d parity words skipped\n",
           built, byKind[0], byKind[1], byKind[2], byKind[3], wrong, maxn, skipped);
    printf("joins used: %d ring, %d shared; %d shared joins that make or complete a letter `3`\n", RING, SHARED, SHDC);
    return wrong != 0 || built < N;
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "walk rows.txt rows|walk|short|whole [N SEED]\n"); return 1; }
    for (int a = 0; a < NL; a++) for (int b = 0; b < NL; b++) ADD[a][b] = addl(a, b);
    vector<Row> R = readRows(argv[1]); string mode = argv[2];
    if (mode == "rows") {
        long bad = 0, nb = 0, nt = 0; for (const Row &r : R) { (r.T ? nt : nb)++; bool ok = rowOk(r); if (ok) { Tree t = treeOf(r.w, r.T); ok = isAlpha(t, r.num); } bad += !ok; }
        printf("rows: %zu (%ld B, %ld T), tested from the definition as sum and as alpha labellings: %ld wrong\n", R.size(), nb, nt, bad);
        return bad != 0;
    }
    build(R);
    printf("blocks with the turned ones: %zu, each tested from the definition\n", BL.size());
    if (mode == "whole") return whole(atoi(argv[3]), atoi(argv[4]));
    minimise();
    if (mode == "walk") return walk();
    return shortWords();
}
