// pairs.cpp: is there a small piece S that goes back into EVERY ready labelling of the smaller tree?
// Requests (T, v, p) with no leaf that Lemma 1 covers (none on v keeping 3 neighbours, none on p keeping p inner).
// S is: two leaves (any two places), a pendant path of 2 nodes, or a node with its two leaves.
// For every graceful drawing M of the smaller tree, ready at p, and every place to hang S: can S be put in so that
// the result is graceful and ready at p? Share of a (request, place) = the part of those M where it can.
//   ./pairs n          requests on n nodes        (FINE=1: places told apart by numbers of children)
// Build: g++ -O2 -std=c++17 -o pairs pairs.cpp
#include <bits/stdc++.h>
using namespace std;
#include "common.h"

struct Inst { u64 den = 0, num = 0, req = 0; int desc = -1; };
static unordered_map<u64, Inst> inst;
static vector<string> descs; static map<string, int> descId;
static unordered_map<u64, string> rname;
static int TYPE;          // 0 two leaves, 1 path of 2, 2 node with two leaves
static int n;             // nodes of T

// build T from the drawing M (N nodes) and S hung at w1 (, w2); new nodes are N, N+1(, N+2)
static int grow(int (*F)[2], int w1, int w2) {
    int m = N; memcpy(F, E, sizeof(int) * 2 * (m - 1)); int ne = m - 1;
    auto add = [&](int a, int b) { F[ne][0] = a; F[ne][1] = b; ne++; };
    if (TYPE == 0) { add(w1, m); add(w2, m + 1); }
    else if (TYPE == 1) { add(w1, m); add(m, m + 1); }
    else { add(w1, m); add(m, m + 1); add(m, m + 2); }
    return ne + 1;
}

static string role(Tree& M, int w, int q) {
    string r = w == 0 ? "v" : w == q ? "p" : M.par[w] == 0 && M.par[q] == w ? "child of v above p" : M.par[w] == 0 ? "child of v"
             : M.par[w] == q ? "child of p" : M.par[q] == w ? "parent of p" : "deeper";
    if (w != 0 && w != q) { int kids = M.deg[w] - 1; if (getenv("FINE")) { int lv = 0; for (int i = 0; i < M.deg[w]; i++) { int u = M.nb[w][i]; if (u != M.par[w] && M.deg[u] == 1) lv++; }
            r += " (" + to_string(lv) + " leaves, " + to_string(kids - lv) + " other children)"; }
        else r += kids == 0 ? " (a leaf before)" : kids == 1 ? " (1 child)" : " (2+ children)"; }
    return r;
}

static void onM() {
    static Tree M, T;
    M.build(N, E);
    if (M.deg[0] < 3) return;
    unsigned R = ready(N, E, N - 1), Q = 0;
    for (int q = 1; q < N; q++) if ((R >> q & 1) && M.deg[q] >= 2) Q |= 1u << q;
    if (!Q) return;
    int k = TYPE == 2 ? 3 : 2, m = N + k;
    static unsigned ok[MX][MX];
    memset(ok, 0, sizeof ok);
    // every choice of new numbers for the nodes of S (v stays on 0)
    int s[3];
    for (s[0] = 1; s[0] < m; s[0]++) for (s[1] = s[0] + 1; s[1] < m; s[1]++) for (s[2] = (k == 3 ? s[1] + 1 : m); k == 3 ? s[2] < m : s[2] == m; s[2]++) {
        int pos[MX], j = 0;
        for (int x = 0; x < m; x++) { bool nw = x == s[0] || x == s[1] || (k == 3 && x == s[2]); if (!nw) pos[j++] = x; }
        int F[MX][2]; unsigned long long used = 0; bool good = true;
        for (int e = 0; e < N - 1; e++) { F[e][0] = pos[E[e][0]]; F[e][1] = pos[E[e][1]]; int d = abs(F[e][0] - F[e][1]); if (used >> d & 1) { good = false; break; } used |= 1ULL << d; }
        if (!good) continue;
        int at[32]; memset(at, -1, sizeof at); for (int x = 0; x < N; x++) at[pos[x]] = x;
        auto old = [&](int x) { return x >= 0 && x < m ? at[x] : -1; };
        auto missing = [&](int d) { return d >= 1 && !(used >> d & 1); };
        auto finish = [&](int w1, int w2) {          // F already holds the k new edges
            unsigned RL = ready(m, F, m - 1);
            for (int q = 1; q < N; q++) if ((Q >> q & 1) && (RL >> pos[q] & 1)) ok[w1][w2] |= 1u << q;
        };
        int L[3], nl = 0; for (int d = 1; d < m; d++) if (!(used >> d & 1)) L[nl++] = d;
        if (TYPE == 0) {
            for (int t = 0; t < 2; t++) for (int a = -1; a <= 1; a += 2) for (int b = -1; b <= 1; b += 2) {
                int w1 = old(s[0] + a * L[t]), w2 = old(s[1] + b * L[1 - t]);
                if (w1 < 0 || w2 < 0) continue;
                F[N - 1][0] = pos[w1]; F[N - 1][1] = s[0]; F[N][0] = pos[w2]; F[N][1] = s[1];
                int x = min(w1, w2), y = max(w1, w2); finish(x, y);
            }
        } else if (TYPE == 1) {
            for (int t = 0; t < 2; t++) {
                int x = s[t], y = s[1 - t], d = abs(x - y); if (!missing(d)) continue;
                int o = L[0] == d ? L[1] : L[0];
                for (int a = -1; a <= 1; a += 2) { int w = old(x + a * o); if (w < 0) continue;
                    F[N - 1][0] = pos[w]; F[N - 1][1] = x; F[N][0] = x; F[N][1] = y; finish(w, 0); }
            }
        } else {
            for (int t = 0; t < 3; t++) {
                int x = s[t], y = s[(t + 1) % 3], z = s[(t + 2) % 3], d1 = abs(x - y), d2 = abs(x - z);
                if (d1 == d2 || !missing(d1) || !missing(d2)) continue;
                int o = L[0] != d1 && L[0] != d2 ? L[0] : L[1] != d1 && L[1] != d2 ? L[1] : L[2];
                for (int a = -1; a <= 1; a += 2) { int w = old(x + a * o); if (w < 0) continue;
                    F[N - 1][0] = pos[w]; F[N - 1][1] = x; F[N][0] = x; F[N][1] = y; F[N + 1][0] = x; F[N + 1][1] = z; finish(w, 0); }
            }
        }
    }
    // the denominators: every ready node and every place for S
    for (int w1 = 0; w1 < N; w1++) for (int w2 = (TYPE == 0 ? w1 : 0); w2 < (TYPE == 0 ? N : 1); w2++) {
        for (int q = 1; q < N; q++) if (Q >> q & 1) {
            // hash of M with p and the places marked
            u64 h = mix(M.hash(q, w1, TYPE == 0 ? w2 : -1) + 77 * TYPE);
            Inst& x = inst[h];
            if (x.desc < 0) {
                int F[MX][2]; int nt = grow(F, w1, w2);
                T.build(nt, F); T.keys();
                bool lemma = false;
                for (int u = N; u < nt; u++) (void)u;
                for (int u = 1; u < nt; u++) if (T.deg[u] == 1 && ((T.par[u] == 0 && T.deg[0] >= 4) || (T.par[u] == q && T.deg[q] >= 3))) lemma = true;
                string d;
                if (TYPE == 0) { string a = role(M, w1, q), b = role(M, w2, q);
                    if (w1 == w2) d = "two leaves on one node: " + a;
                    else { if (b < a) swap(a, b); d = "two leaves on two nodes: " + a + " + " + b; } }
                else d = string(TYPE == 1 ? "path of 2 on " : "node with two leaves on ") + role(M, w1, q);
                if (!descId.count(d)) { descId[d] = descs.size(); descs.push_back(d); }
                x.desc = lemma ? -2 : descId[d];
                x.req = T.key[q];
                if (!lemma && !rname.count(x.req)) rname[x.req] = T.name(0, -1, q);
            }
            if (x.desc == -2) continue;
            x.den++; x.num += ok[w1][TYPE == 0 ? w2 : 0] >> q & 1;
        }
    }
}

int main(int argc, char** argv) {
    n = atoi(argv[1]);
    for (TYPE = 0; TYPE < 3; TYPE++) if (n - (TYPE == 2 ? 3 : 2) >= 4) drawings(n - (TYPE == 2 ? 3 : 2), onM);
    // per description: instances, with share 1, least share; per request: does it have a place of share 1
    struct D { u64 all = 0, one = 0; double least = 2; string ex, no; };
    vector<D> ds(descs.size()); unordered_map<u64, double> best;
    for (auto& kv : inst) { const Inst& x = kv.second; if (x.desc < 0) continue;
        double f = (double)x.num / x.den; D& d = ds[x.desc]; d.all++; if (x.num == x.den) { d.one++; if (d.ex.empty() || rname[x.req] < d.ex) d.ex = rname[x.req]; }
        d.least = min(d.least, f); double& b = best[x.req]; b = max(b, f); }
    u64 full = 0; for (auto& kv : best) full += kv.second >= 1;
    printf("n=%d: requests outside Lemma 1 that hold such a piece: %zu; with a place of share 1: %llu\n", n, best.size(), full);
    vector<int> o(descs.size()); iota(o.begin(), o.end(), 0);
    sort(o.begin(), o.end(), [&](int a, int b) { return (double)ds[a].one / max<u64>(1, ds[a].all) > (double)ds[b].one / max<u64>(1, ds[b].all); });
    for (int i : o) if (ds[i].all) printf("  %llu/%llu share 1, least %.3f | %s%s%s\n", ds[i].one, ds[i].all, ds[i].least, descs[i].c_str(),
        ds[i].one ? " | e.g. " : "", ds[i].ex.c_str());
}
