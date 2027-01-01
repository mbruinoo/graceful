// spfix.cpp n : all graceful labellings of all spiders and of the path on n nodes, as sets of arcs, centre number fixed first, longest arc first.
// For each tree and node: how many labellings (copies counted) put the number k on that node.  Then every "merge": leg B (first node y) is taken off the
// centre c and hung on the end e of leg A; S = before (more legs), S' = after.  For each choice of one node v: does S lead S' for every number on v?
// Build: g++ -O2 -std=c++17 -o spfix spfix.cpp      ./spfix n [1 = list failures of y, 2 = print the counts for y]
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef long long ll; typedef vector<ll> C;
int n, B0, dg[32], comp[32], adj_[32][32], cnt[32]; 
struct T { ll sets = 0; map<pair<int,int>, C> at; }; map<V, T> M;   // key: sorted legs (path: {n-1} seen from one end, then place index 0..n-1)
void addarc(int a, int b) { adj_[a][dg[a]++] = b; adj_[b][dg[b]++] = a; }
void out() {
    if (dg[B0] < 3) return; V legs; vector<V> nodes;
    for (int i = 0; i < dg[B0]; i++) { V l; int p = B0, v = adj_[B0][i]; while (1) { l.push_back(v); if (dg[v] == 1) break; int w = adj_[v][0] == p ? adj_[v][1] : adj_[v][0]; p = v; v = w; } nodes.push_back(l); legs.push_back(l.size()); }
    sort(legs.begin(), legs.end()); T& t = M[legs]; t.sets++; auto& c = t.at[{0, 0}]; c.resize(n); c[B0]++;
    for (auto& l : nodes) for (size_t i = 0; i < l.size(); i++) { auto& q = t.at[{(int)l.size(), (int)i + 1}]; q.resize(n); q[l[i]]++; }
}
void outp() { T& t = M[{n - 1}]; t.sets++; int e = 0; while (dg[e] != 1) e++; int p = -1, v = e; V o; while (1) { o.push_back(v); int w = -1; for (int i = 0; i < dg[v]; i++) if (adj_[v][i] != p) w = adj_[v][i]; if (w < 0) break; p = v; v = w; }
    for (int i = 0; i < n; i++) { auto& q = t.at[{n - 1, i}]; q.resize(n); q[o[i]]++; q[o[n - 1 - i]]++; } }
bool pth;
void rec(int d) {
    if (!d) { pth ? outp() : out(); return; }
    // free ends off the centre must serve: each arc still to come has an end off the centre; arcs not at the centre need two
    for (int x = 0; x + d < n; x++) { int y = x + d; if (comp[x] == comp[y] || (x != B0 && dg[x] == 2) || (y != B0 && dg[y] == 2)) continue;
        int cy = comp[y], cx = comp[x]; unsigned ch = 0; for (int i = 0; i < n; i++) if (comp[i] == cy) comp[i] = cx, ch |= 1u << i;
        addarc(x, y); rec(d - 1); dg[x]--; dg[y]--; for (int i = 0; i < n; i++) if (ch >> i & 1) comp[i] = cy; }
}
C F(const V& legs, int L, int i) {  // labellings with k on that node; exact integers
    const T& t = M.at(legs); ll aut = 1; map<int,int> m; for (int l : legs) aut *= ++m[l]; const C& q = t.at.at({L, i}); ll mult = L ? m[L] : 1; C r(n); for (int k = 0; k < n; k++) r[k] = q[k] * aut / mult; return r; }
int main(int c, char** a) {
    n = atoi(a[1]); iota(comp, comp + 32, 0); B0 = -1; pth = true; rec(n - 1); pth = false;
    for (B0 = 0; B0 < n; B0++) rec(n - 1);
    map<string, array<ll, 4>> R; map<string, array<ll, 2>> E; ll pairs = 0, worse = 0; map<V, map<string, int>> ok;
    auto path = [&](int i) { return M.at({n - 1}).at.at({n - 1, i}); };
    for (auto& [s, t] : M) { if (s.size() < 3) continue;
        for (size_t i = 0; i < s.size(); i++) for (size_t j = 0; j < s.size(); j++) { if (i == j || (i && s[i] == s[i - 1] && j != i - 1) || (j && s[j] == s[j - 1] && i != j - 1)) continue;
            int A = s[i], B = s[j]; V o; for (size_t k = 0; k < s.size(); k++) if (k != i && k != j) o.push_back(s[k]); V u = o; u.push_back(A + B); sort(u.begin(), u.end());
            bool p = u.size() == 2; int O = o[0];   // path: other leg end is place 0, centre is place O, leg A from O+1, y = O+A+1
            auto G = [&](int L, int k, int side) { return p ? path(side ? O + k : O - k) : F(u, L, k); };  // side 1: on the merged leg
            C c1 = F(s, 0, 0); ll N1 = accumulate(c1.begin(), c1.end(), 0LL); vector<tuple<string, C, C>> Q;
            Q.emplace_back("c centre", c1, G(0, 0, 1)); Q.emplace_back("e end of A", F(s, A, A), G(A + B, A, 1)); Q.emplace_back("y first of B", F(s, B, 1), G(A + B, A + 1, 1));
            Q.emplace_back("last of B", F(s, B, B), G(A + B, A + B, 1)); Q.emplace_back("first of A", F(s, A, 1), G(A + B, 1, 1)); if (B > 1) Q.emplace_back("second of B", F(s, B, 2), G(A + B, A + 2, 1));
            Q.emplace_back("last of longest other leg", F(s, o.back(), o.back()), G(o.back(), o.back(), 0)); Q.emplace_back("first of longest other leg", F(s, o.back(), 1), G(o.back(), 1, 0));
            {   // every node, not only the named ones; and "0 on node u" with u running over all nodes
                set<int> Ls(o.begin(), o.end()); auto cmp = [&](string nm, const C& x, const C& y) { int b = 0; for (int k = 0; k < n; k++) b += x[k] < y[k]; for (string q : {string("all"), string(A == s.back() ? "A longest" : "")}) if (q.size()) { auto& r = E[q + " | " + nm]; r[0]++; r[1] += b > 0; auto& z = E[q + " | 0 on: " + nm]; z[0]++; z[1] += x[0] < y[0]; } };
                C c0 = F(s, 0, 0), c0p = G(0, 0, 1), e0 = F(s, A, A), e0p = G(A + B, A, 1), x(n), y(n); for (int k = 0; k < n; k++) x[k] = c0[k] + e0[k], y[k] = c0p[k] + e0p[k];
                cmp("centre", c0, c0p); cmp("e", e0, e0p); cmp("centre and e together", x, y);
                for (int i = 1; i < A; i++) { C f = F(s, A, i), g = G(A + B, i, 1); for (int k = 0; k < n; k++) x[k] += f[k], y[k] += g[k]; } cmp("centre and all of A together", x, y);
                for (int k = 1; k <= B; k++) cmp("a node of B", F(s, B, k), G(A + B, A + k, 1)); for (int k = 1; k < A; k++) cmp(k == A - 1 ? "node of A next to e" : "other node of A", F(s, A, k), G(A + B, k, 1));
                for (int L : Ls) for (int k = 1; k <= L; k++) cmp("a node of another leg", F(s, L, k), G(L, k, 0)); }
            pairs++; bool first = true;
            bool lB = B == s.back(), lA = A == s.back(), sA = A == s[0], sB = B == s[0]; vector<string> cond = {"all"}; if (lB) cond.push_back("B longest"); if (lA) cond.push_back("A longest"); if (sB) cond.push_back("B shortest"); if (lB && sA) cond.push_back("B longest, A shortest"); if (lA && sB) cond.push_back("A longest, B shortest"); if (lB && A == *max_element(o.begin(), o.end()) ) cond.push_back("B, A two longest"); if (B == 1) cond.push_back("B one leaf"); if (A == 1) cond.push_back("A one leaf"); if (p) cond.push_back("S' path");
            for (auto& [nm, x, y] : Q) { ll X = accumulate(x.begin(), x.end(), 0LL), Y = accumulate(y.begin(), y.end(), 0LL); if (X != N1) { puts("SUM ERROR"); return 1; } if (first && Y > X) worse++; first = false;
                int bad = 0; ll def = 0; for (int k = 0; k < n; k++) if (x[k] < y[k]) bad++, def += y[k] - x[k];
                for (auto& q : cond) { auto& r = R[q + " | " + nm]; r[0]++; r[1] += bad > 0; r[2] += bad; r[3] = max(r[3], 10000 * def / max(1LL, Y)); }
                if (!bad) ok[s][nm]++; else ok[s][nm] += 0;
                if (c > 2 && atoi(a[2]) == 2 && nm[0] == 'y') { printf("Y"); for (int l : s) printf(" %d", l); printf(" | %d %d |", A, B); for (ll q : x) printf(" %lld", q); printf(" |"); for (ll q : y) printf(" %lld", q); puts(""); }
                if (bad && c > 2 && atoi(a[2]) == 1 && nm[0] == 'y') { printf("   y fails: legs"); for (int l : s) printf(" %d", l); printf(", A %d B %d at", A, B); for (int k = 0; k < n; k++) if (x[k] < y[k]) printf(" %d(%lld<%lld)", k, x[k], y[k]); puts(""); } } } }
    printf("n=%d spiders %zu merges %lld, count raised by merging %lld\n", n, M.size() - 1, pairs, worse);
    for (auto& [k, r] : R) printf("  %-52s merges %lld, fail %lld, (number, merge) pairs %lld, worst share %.2f%%\n", k.c_str(), r[0], r[1], r[2], r[3] / 100.0);
    for (auto& [k, r] : E) printf("  every node: %-48s cases %lld, fail %lld\n", k.c_str(), r[0], r[1]);
    map<string, int> no; for (auto& [s, m] : ok) for (auto& [k, v] : m) no[k] += v == 0; printf("  spiders with NO good merge, by node:"); for (auto& [k, v] : no) printf(" %s %d;", k.c_str(), v); puts("");
}
