// (1) every row from the definition, also turned round; (2) Machine Lemma A; (3) whole trees from the rows.
#include "common.h"
struct Block { int p, q; string w; vector<int> own; bool cap; int r; };   // cap: entry is the cap (p = -1)

static bool row_ok(const Block &b) {
    Tree t = build(b.w, b.cap);
    if (!is_sum(t, b.own)) return false;
    vector<int> c = colours(t); int size[2] = {0, 0}; for (int x : c) size[x]++;
    int last = t.spine.back();
    if (b.own[last] != size[c[last]] - 1 - b.q) return false;
    return b.own[0] == (b.cap ? b.r : b.p);
}
// turn round: flip the numbers inside each colour, read the letters backwards
static Block turn(const Block &b) {
    Tree t = build(b.w, b.cap); vector<int> c = colours(t); int size[2] = {0, 0}; for (int x : c) size[x]++;
    Block o; o.cap = false; o.r = 0;
    o.w = string(b.w.rbegin(), b.w.rend()); if (b.cap) o.w += 'e';
    o.p = b.q; o.q = b.cap ? b.r : b.p;
    for (int k = (int)b.w.size() - 1; k >= 0; k--) {
        int from = t.spine[k], to = (k + 1 < (int)b.w.size()) ? t.spine[k + 1] : (int)t.par.size();
        for (int i = from; i < to; i++) o.own.push_back(size[c[i]] - 1 - b.own[i]);
    }
    if (b.cap) o.own.push_back(size[c[0]] - 1 - b.own[0]);
    return o;
}

struct Node { int kid[11]; uint32_t ex = 0; int blk_of[32]; bool any = false; int depth = 0; int cls = -1; };
static vector<Block> blocks;
static vector<Node> trie;
static int new_node(int depth) { Node n; for (int &k : n.kid) k = -1; for (int &k : n.blk_of) k = -1; n.depth = depth; trie.push_back(n); return trie.size() - 1; }

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: walk rows.txt [-nok]\n"); return 2; }
    bool nok = argc > 2 && !strcmp(argv[2], "-nok");   // control: drop every row containing k
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("rows"); return 2; }
    static char line[4096];
    long nB = 0, nT = 0, bad = 0;
    while (fgets(line, sizeof line, f)) {
        vector<string> tok; for (char *s = strtok(line, " \n"); s; s = strtok(0, " \n")) tok.push_back(s);
        if (tok.empty()) continue;
        Block b; b.cap = tok[0] == "T";
        if (tok.size() < 5 || (tok[0] != "B" && tok[0] != "T")) { bad++; continue; }
        if (b.cap) { b.w = tok[1]; b.q = atoi(tok[2].c_str()); b.r = atoi(tok[3].c_str()); b.p = -1; nT++; }
        else { b.p = atoi(tok[1].c_str()); b.w = tok[2]; b.q = atoi(tok[3].c_str()); b.r = 0; nB++; }
        for (size_t i = 4; i < tok.size(); i++) b.own.push_back(atoi(tok[i].c_str()));
        if (b.w.empty() || !row_ok(b)) { bad++; continue; }
        if (nok && b.w.find('k') != string::npos) continue;
        Block o = turn(b);
        if (!row_ok(o)) { bad++; continue; }
        blocks.push_back(b); blocks.push_back(o);   // a turned cap block is an ordinary block
    }
    fclose(f);
    printf("rows: %ld B, %ld T, %ld wrong%s\n", nB, nT, bad, nok ? " (control: k rows dropped)" : "");
    if (bad) return 1;

    int maxp = 0; for (auto &b : blocks) maxp = max(maxp, max(b.p, b.q));
    if (maxp >= 32) { printf("place too large\n"); return 1; }
    vector<int> root(maxp + 2);                       // root[maxp+1] = cap
    for (int h = 0; h <= maxp + 1; h++) root[h] = new_node(0);
    for (int i = 0; i < (int)blocks.size(); i++) {
        Block &b = blocks[i]; int x = root[b.cap ? maxp + 1 : b.p];
        for (char c : b.w) {
            int l = lid(c);
            if (trie[x].kid[l] < 0) { int y = new_node(trie[x].depth + 1); trie[x].kid[l] = y; }
            trie[x].any = true; x = trie[x].kid[l];
        }
        trie[x].ex |= 1u << b.q; trie[x].blk_of[b.q] = i;
    }
    // classes: two trie nodes with the same future are one. Children have larger indices than parents.
    map<vector<int64_t>, int> sig; vector<vector<pair<uint32_t, int>>> T;
    for (int x = (int)trie.size() - 1; x >= 0; x--) {
        if (!trie[x].any) continue;                   // no proper extension: never an open state
        vector<pair<uint32_t, int>> row(11, {0u, -1}); vector<int64_t> key;
        for (int l = 0; l < 11; l++) {
            int y = trie[x].kid[l];
            if (y >= 0) row[l] = {trie[y].ex, trie[y].cls};
            key.push_back(((int64_t)row[l].first << 32) | (uint32_t)row[l].second);
        }
        auto it = sig.find(key);
        if (it == sig.end()) { it = sig.emplace(key, T.size()).first; T.push_back(row); }
        trie[x].cls = it->second;
    }
    printf("blocks (both ways round) %zu, largest place %d, open classes %zu\n", blocks.size(), maxp, T.size());
    int nc = T.size();
    vector<int> rootcls(maxp + 1); for (int h = 0; h <= maxp; h++) rootcls[h] = trie[root[h]].cls;
    int capcls = trie[root[maxp + 1]].cls;

    // ----- Machine Lemma A -----
    vector<uint32_t> mark(nc, 0); uint32_t stamp = 0;
    auto step = [&](const vector<int> &S, int l, vector<int> &out) {
        stamp++; out.clear(); uint32_t m = 0;
        auto add = [&](int c) { if (c >= 0 && mark[c] != stamp) { mark[c] = stamp; out.push_back(c); } };
        for (int c : S) { m |= T[c][l].first; add(T[c][l].second); }
        for (uint32_t r = m; r; r &= r - 1) add(rootcls[__builtin_ctz(r)]);
        sort(out.begin(), out.end()); return m;
    };
    auto kap = [](int k, int l) {                      // 0 A-even 1 A-odd 2 B-even 3 B-odd 4 never
        if (k == 4) return 4;
        if (k < 2) return l == 0 ? k + 2 : 4;
        return l == 2 ? 1 - (k - 2) : 4;
    };
    // set-trie per kind: is there a kept subset with at least n nodes?
    struct SN { vector<pair<int, int>> ch; int here = -1, below = -1; };
    static vector<SN> st[5]; for (int k = 0; k < 5; k++) st[k].assign(1, SN());
    vector<char> in(nc, 0);
    auto insert = [&](int k, const vector<int> &S, int n) {
        auto &V = st[k]; int x = 0; V[0].below = max(V[0].below, n);
        for (int e : S) {
            auto it = lower_bound(V[x].ch.begin(), V[x].ch.end(), make_pair(e, -1));
            int y;
            if (it != V[x].ch.end() && it->first == e) y = it->second;
            else { y = V.size(); V[x].ch.insert(it, {e, y}); V.push_back(SN()); }
            x = y; V[x].below = max(V[x].below, n);
        }
        V[x].here = max(V[x].here, n);
    };
    auto covered = [&](int k, const vector<int> &S, int n) {
        for (int e : S) in[e] = 1;
        bool found = false;
        for (int kk : {k, 4}) {
            auto &V = st[kk]; vector<int> todo{0};
            int top = S.empty() ? -1 : S.back();
            while (!todo.empty() && !found) {
                int x = todo.back(); todo.pop_back();
                if (V[x].here >= n) { found = true; break; }
                for (auto &pr : V[x].ch) { if (pr.first > top) break; if (in[pr.first] && V[pr.second].below >= n) todo.push_back(pr.second); }
            }
            if (found || k == 4) break;
        }
        for (int e : S) in[e] = 0;
        return found;
    };
    struct State { vector<int> S; int kind, n; vector<int> word; };
    vector<vector<int>> sets; vector<int> kinds, ns, par, via;
    typedef pair<pair<size_t, long>, int> Q;           // smallest set first
    priority_queue<Q, vector<Q>, greater<Q>> todo;
    long refused = 0;
    auto keep = [&](vector<int> &S, int k, int n, int from, int l) {
        if (covered(k, S, n)) return;
        insert(k, S, n);
        int id = sets.size(); sets.push_back(S); kinds.push_back(k); ns.push_back(n); par.push_back(from); via.push_back(l);
        vector<int> out; uint32_t m = step(S, 0, out);
        if (!(m || n <= 21 || k == 3)) {
            if (refused++ < 5) { string w; for (int x = id; par[x] >= 0; x = par[x]) w += LET[via[x]]; reverse(w.begin(), w.end()); printf("REFUSED %se\n", w.c_str()); }
        }
        todo.push({{S.size(), id}, id});
    };
    vector<int> S0; if (rootcls[0] >= 0) S0.push_back(rootcls[0]); if (capcls >= 0) S0.push_back(capcls);
    sort(S0.begin(), S0.end()); S0.erase(unique(S0.begin(), S0.end()), S0.end());
    keep(S0, 0, 1, -1, -1);
    long expanded = 0, emptyseen = 0;
    while (!todo.empty()) {
        int id = todo.top().second; todo.pop(); expanded++;
        vector<int> S = sets[id]; int k = kinds[id], n = ns[id];
        if (S.empty()) emptyseen++;
        for (int l = 0; l < 11; l++) {
            vector<int> out; step(S, l, out);
            keep(out, kap(k, l), min(22, n + lsize(l)), id, l);
        }
        if (nok && refused) break;
    }
    printf("walk: %zu states kept, %ld expanded, %ld refused, empty sets %ld\n", sets.size(), expanded, refused, emptyseen);
    if (nok) return refused ? 0 : 1;
    if (refused) return 1;

    // ----- whole trees from the rows -----
    mt19937 rng(29122026);
    int built = 0, wrong = 0, unspelled = 0, minn = 1 << 30, maxn = 0; long letters = 0, ks = 0;
    for (int trial = 0; trial < 1000; trial++) {
        int target = 23 + (trial < 2 ? (trial ? 979 : 0) : (int)(rng() % 980));   // 23..1002 nodes
        int pk = 5 + rng() % 95;
        string w; int nodes = 2;                        // cap and far leaf
        while (nodes < target) {
            int l = (int)(rng() % 100) < pk ? 10 : rng() % 11;
            if (nodes + lsize(l) > target) l = (target - nodes >= 2 && rng() % 2) ? 1 : 0;
            w += LET[l]; nodes += lsize(l);
        }
        w += 'e';
        int L = w.size();
        vector<vector<int>> done(L + 1, vector<int>(maxp + 1, -2));   // block used; -1 = the cap alone
        done[0][0] = -1;
        vector<int> open{root[maxp + 1]};
        for (int i = 0; i < L; i++) {
            vector<int> next;
            for (int h = 0; h <= maxp; h++) if (done[i][h] != -2) open.push_back(root[h]);
            sort(open.begin(), open.end()); open.erase(unique(open.begin(), open.end()), open.end());
            for (int x : open) {
                int y = trie[x].kid[lid(w[i])]; if (y < 0) continue;
                if (trie[y].any) next.push_back(y);
                for (uint32_t r = trie[y].ex; r; r &= r - 1) { int q = __builtin_ctz(r); if (done[i + 1][q] == -2) done[i + 1][q] = trie[y].blk_of[q]; }
            }
            open = next;
        }
        int q = -1; for (int h = 0; h <= maxp; h++) if (done[L][h] != -2) { q = h; break; }
        if (q < 0) { unspelled++; continue; }
        vector<int> chain; int pos = L;
        while (true) {
            int b = done[pos][q]; chain.push_back(b); if (b == -1) break;
            pos -= blocks[b].w.size(); if (blocks[b].cap) break;
            q = blocks[b].p;
        }
        reverse(chain.begin(), chain.end());
        // ring joins
        vector<int> par2, col, own; int last = -1, place = 0;
        bool ok = true; string spelled;
        for (int b : chain) {
            if (b == -1) { par2 = {-1}; col = {0}; own = {0}; last = 0; place = 0; continue; }
            Block &B = blocks[b]; Tree t = build(B.w, B.cap); vector<int> c = colours(t);
            spelled += B.w;
            if (B.cap) { par2 = t.par; col = c; own = B.own; last = t.spine.back(); place = B.q; continue; }
            if (B.p != place) ok = false;
            int size[2] = {0, 0}; for (int x : col) size[x]++;
            int E = col[last], Fc = 1 - E, off = par2.size();
            for (size_t i = 0; i < t.par.size(); i++) {
                int nc_ = c[i] ^ Fc;                        // block node 0 goes into colour F
                par2.push_back(i ? t.par[i] + off : last);
                col.push_back(nc_);
                own.push_back(B.own[i] + size[nc_]);
            }
            last = off + t.spine.back(); place = B.q;
        }
        Tree want = build(w, true);
        if (spelled != w || par2 != want.par || !is_sum(want, own)) ok = false;
        if (ok) {                                       // alpha-labelling, from the definition
            vector<int> c = colours(want); int n = c.size(), sz = 0; for (int x : c) sz += x == 0;
            int k = sz - 1; vector<char> v(n, 0), d(n, 0); vector<int> fv(n);
            for (int i = 0; i < n; i++) { fv[i] = c[i] == 0 ? k - own[i] : k + 1 + own[i]; if (fv[i] < 0 || fv[i] >= n || v[fv[i]]) ok = false; else v[fv[i]] = 1; }
            for (int i = 1; i < n && ok; i++) {
                int a = fv[i], bb = fv[want.par[i]], df = abs(a - bb);
                if (df < 1 || df >= n || d[df] || !(min(a, bb) <= k && max(a, bb) > k)) ok = false; else d[df] = 1;
            }
        }
        if (ok) { built++; minn = min(minn, (int)want.par.size()); maxn = max(maxn, (int)want.par.size());
            for (size_t i = 0; i + 1 < w.size(); i++) { letters++; ks += w[i] == 'k'; } }
        else wrong++;
    }
    printf("whole trees: %d built (%d to %d nodes, %.0f%% of letters k), %d wrong, %d not spelled\n", built, minn, maxn, 100.0 * ks / letters, wrong, unspelled);
    return (wrong || unspelled) ? 1 : 0;
}
