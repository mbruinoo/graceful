// lookahead.cpp : online induction game with lookahead K.  The adversary keeps a queue of K announced future leaves
// (each one's parent is a placed vertex or an earlier announced leaf, subject to RULE); the builder places the head of the
// queue by L, or the first two by one D move (MOVES=LD, only if the second hangs on a placed vertex); the adversary then
// tops the queue up.  The game ends at N vertices.  Builder wins iff some start edge lets it always answer.
// K = 0 is the plain online game; K = N-2 is the existential ("builder knows the tree") test.
// Usage: ./lookahead RULE MOVES K NMAX    RULE: ANY | DEEP (parent depth >= current max depth - 1, root fixed)
#include <bits/stdc++.h>
using namespace std;
string RULE, MOVES; int K, N;
struct S { int m; signed char par[24]; signed char root; vector<int> pend; }; // pend: >=0 label, <0 -(j+1) pending j
string key(const S &s, int placedTarget) { string k; k += char(s.m); k += char(s.root); for (int i = 0; i <= s.m; i++) k += char(s.par[i]); k += '|'; for (int x : s.pend) k += char(x + 64); return k; }
unordered_map<string, char> memo; long states;
int depthL(const S &s, int x) { int d = 0; while (s.par[x] >= 0) { x = s.par[x]; d++; } return d; }
int depthP(const S &s, int j) { int x = s.pend[j]; return x >= 0 ? depthL(s, x) + 1 : depthP(s, -x - 1) + 1; }
vector<int> advChoices(const S &s) { // parent refs for a new announcement
    vector<int> r; int md = 0; for (int i = 0; i <= s.m; i++) md = max(md, depthL(s, i)); for (size_t j = 0; j < s.pend.size(); j++) md = max(md, depthP(s, j));
    for (int x = 0; x <= s.m; x++) if (RULE == "ANY" || depthL(s, x) >= md - 1) r.push_back(x);
    for (size_t j = 0; j < s.pend.size(); j++) if (RULE == "ANY" || depthP(s, j) >= md - 1) r.push_back(-(int)j - 1);
    return r;
}
bool fill(const S &s); // adversary to move: tops up then builder
bool builder(const S &s);
int total(const S &s) { return s.m + 1 + s.pend.size(); }
bool fill(const S &s) {
    if ((int)s.pend.size() >= K + 1 || total(s) == N) { if (s.pend.empty()) return true; return builder(s); }
    for (int p : advChoices(s)) { S t = s; t.pend.push_back(p); if (!fill(t)) return false; }
    return true;
}
bool builder(const S &s) {
    string ky = key(s, 0); auto it = memo.find(ky); if (it != memo.end()) return it->second; states++;
    bool res = false; int m = s.m;
    // L on head
    int p = s.pend[0];
    for (int g = 0; g <= m + 1 && !res; g++) {
        unsigned bits = 0; bool ok = true;
        for (int c = 0; c <= m; c++) if (s.par[c] >= 0) { int a = c + (c >= g), b = s.par[c] + (s.par[c] >= g); int L = abs(a - b); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
        if (!ok) continue; int pl = p + (p >= g); if (bits >> abs(g - pl) & 1) continue;
        S t; t.m = m + 1; t.root = s.root + (s.root >= g); for (int i = 0; i <= t.m; i++) t.par[i] = -1;
        for (int c = 0; c <= m; c++) t.par[c + (c >= g)] = s.par[c] < 0 ? -1 : s.par[c] + (s.par[c] >= g); t.par[g] = pl;
        for (size_t j = 1; j < s.pend.size(); j++) { int x = s.pend[j]; if (x >= 0) x += (x >= g); else if (x == -1) x = g; else x += 1; t.pend.push_back(x); }
        if (fill(t)) res = true;
    }
    if (!res && MOVES == "LD" && s.pend.size() >= 2 && s.pend[1] >= 0) {
        int p1 = s.pend[0], p2 = s.pend[1];
        for (int g1 = 0; g1 <= m + 1 && !res; g1++) for (int g2 = g1; g2 <= m + 1 && !res; g2++) {
            auto sh = [&](int z) { return z + (z >= g1) + (z >= g2); }; unsigned bits = 0; bool ok = true;
            for (int c = 0; c <= m; c++) if (s.par[c] >= 0) { int L = abs(sh(c) - sh(s.par[c])); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
            if (!ok) continue; int X = g1, Y = g2 + 1;
            for (int sw = 0; sw < 2 && !res; sw++) { int x1 = sw ? Y : X, x2 = sw ? X : Y; int A = abs(x1 - sh(p1)), B = abs(x2 - sh(p2));
                if (A == B || (bits >> A & 1) || (bits >> B & 1)) continue;
                S t; t.m = m + 2; t.root = sh(s.root); for (int i = 0; i <= t.m; i++) t.par[i] = -1;
                for (int c = 0; c <= m; c++) t.par[sh(c)] = s.par[c] < 0 ? -1 : sh(s.par[c]); t.par[x1] = sh(p1); t.par[x2] = sh(p2);
                for (size_t j = 2; j < s.pend.size(); j++) { int x = s.pend[j]; if (x >= 0) x = sh(x); else if (x == -1) x = x1; else if (x == -2) x = x2; else x += 2; t.pend.push_back(x); }
                if (fill(t)) res = true; } }
    }
    memo[ky] = res; return res;
}
int main(int argc, char **argv) {
    RULE = argv[1]; MOVES = argv[2]; K = atoi(argv[3]); int NMAX = atoi(argv[4]);
    for (N = 4; N <= NMAX; N++) { memo.clear(); states = 0;
        bool w = true; // adversary picks the first announcements; builder picks the start edge placement (root at 0 or 1)
        // builder chooses root label after seeing announcements? No: start edge placed first, then queue filled.
        bool any = false; for (int r = 0; r < 2 && !any; r++) { S s; s.m = 1; s.par[0] = s.par[1] = -1; s.root = r; s.par[1 - r] = r; if (fill(s)) any = true; }
        w = any;
        cout << RULE << " " << MOVES << " K=" << K << " N=" << N << " builder " << (w ? "WINS" : "LOSES") << " states=" << states << endl;
        if (!w) break; }
}
