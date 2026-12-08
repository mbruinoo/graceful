// online.cpp : the online induction game.  A rooted placement is on the rail.  The adversary names the parent of
// the next leaf, subject to RULE; the builder must insert that leaf (Lemma IC move) keeping the placement graceful.
// With MODE=LD2 the adversary names two leaves at once (two consecutive RULE-legal parents) and the builder may answer
// with L then L, or with one D move.  win(s, k) = builder survives k more announcements.  Output: for each horizon
// N (final number of vertices), whether the builder wins from some 2-vertex start, and the number of states.
// If the builder loses at N, NO class of placements carries an induction with that rule and move set beyond N-1.
// Usage: ./online RULE MODE NMAX     RULE: ANY DEEP DFS CUR (parent in {root,last}) LAST (parent = last or its parent)
#include <bits/stdc++.h>
using namespace std;
string RULE, MODE;
struct S { int m; signed char par[24]; signed char root, last; };
string key(const S &s) { string k(s.m + 3, 0); k[0] = s.m; k[1] = s.root; k[2] = s.last; for (int i = 0; i <= s.m; i++) k[3 + i] = s.par[i]; return k; }
unordered_map<string, int> winK, loseK; long states = 0;

int depthOf(const S &s, int x) { int d = 0; while (s.par[x] >= 0) { x = s.par[x]; d++; } return d; }
vector<int> advParents(const S &s) {
    vector<int> r; int md = 0; for (int i = 0; i <= s.m; i++) md = max(md, depthOf(s, i));
    for (int p = 0; p <= s.m; p++) {
        bool ok = false;
        if (RULE == "ANY") ok = true;
        else if (RULE == "DEEP") ok = depthOf(s, p) >= md - 1;
        else if (RULE == "DFS") { int x = s.last; while (x >= 0) { if (x == p) ok = true; x = s.par[x]; } }
        else if (RULE == "CUR") ok = (p == s.root || p == s.last);
        else if (RULE == "LAST") ok = (p == s.last || p == s.par[s.last]);
        else if (RULE.rfind("UP", 0) == 0) { int k = atoi(RULE.c_str() + 2); int x = s.last; for (int i = 0; i <= k && x >= 0; i++) { if (x == p) ok = true; x = s.par[x]; } }
        if (ok) r.push_back(p);
    }
    return r;
}
// all L answers: new leaf on parent label p
vector<S> Lmoves(const S &s, int p) {
    vector<S> out; int m = s.m;
    for (int g = 0; g <= m + 1; g++) {
        unsigned bits = 0; bool ok = true;
        for (int c = 0; c <= m; c++) if (s.par[c] >= 0) { int a = c + (c >= g), b = s.par[c] + (s.par[c] >= g); int L = abs(a - b); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
        if (!ok) continue; int pl = p + (p >= g); int L = abs(g - pl); if (bits >> L & 1) continue;
        S t; t.m = m + 1; for (int i = 0; i <= t.m; i++) t.par[i] = -1;
        for (int c = 0; c <= m; c++) { int nc = c + (c >= g); t.par[nc] = s.par[c] < 0 ? -1 : s.par[c] + (s.par[c] >= g); }
        t.par[g] = pl; t.root = s.root + (s.root >= g); t.last = g; out.push_back(t);
    }
    return out;
}
vector<S> Dmoves(const S &s, int p1, int p2) { // new leaf on p1 (first) and on p2 (second, last)
    vector<S> out; int m = s.m;
    for (int g1 = 0; g1 <= m + 1; g1++) for (int g2 = g1; g2 <= m + 1; g2++) {
        auto sh = [&](int z) { return z + (z >= g1) + (z >= g2); };
        unsigned bits = 0; bool ok = true;
        for (int c = 0; c <= m; c++) if (s.par[c] >= 0) { int L = abs(sh(c) - sh(s.par[c])); if (bits >> L & 1) { ok = false; break; } bits |= 1u << L; }
        if (!ok) continue; int X = g1, Y = g2 + 1;
        for (int sw = 0; sw < 2; sw++) { int x1 = sw ? Y : X, x2 = sw ? X : Y; int A = abs(x1 - sh(p1)), B = abs(x2 - sh(p2));
            if (A == B || (bits >> A & 1) || (bits >> B & 1) || A > m + 2 || B > m + 2 || A < 1 || B < 1) continue;
            S t; t.m = m + 2; for (int i = 0; i <= t.m; i++) t.par[i] = -1;
            for (int c = 0; c <= m; c++) t.par[sh(c)] = s.par[c] < 0 ? -1 : sh(s.par[c]);
            t.par[x1] = sh(p1); t.par[x2] = sh(p2); t.root = sh(s.root); t.last = x2; out.push_back(t); }
    }
    return out;
}
bool win(const S &s, int k) {
    if (k <= 0) return true;
    string ky = key(s);
    auto it = winK.find(ky); if (it != winK.end() && it->second >= k) return true;
    auto jt = loseK.find(ky); if (jt != loseK.end() && jt->second <= k) return false;
    states++;
    bool res = true;
    if (MODE == "DPE") { // adversary: two new leaves that end a longest path of the new tree; builder: one D move
        int m = s.m; vector<vector<int>> adjL(m + 1); for (int c = 0; c <= m; c++) if (s.par[c] >= 0) { adjL[c].push_back(s.par[c]); adjL[s.par[c]].push_back(c); }
        vector<vector<int>> d(m + 1, vector<int>(m + 1, -1)); for (int a = 0; a <= m; a++) { vector<int> q = {a}; d[a][a] = 0; for (size_t h = 0; h < q.size(); h++) for (int y : adjL[q[h]]) if (d[a][y] < 0) { d[a][y] = d[a][q[h]] + 1; q.push_back(y); } }
        vector<int> ecc(m + 1, 0); int D = 0; for (int a = 0; a <= m; a++) { for (int b = 0; b <= m; b++) ecc[a] = max(ecc[a], d[a][b]); D = max(D, ecc[a]); }
        for (int p1 = 0; p1 <= m && res; p1++) for (int p2 = p1; p2 <= m && res; p2++) {
            int dd = d[p1][p2] + 2; if (dd < D || dd < ecc[p1] + 1 || dd < ecc[p2] + 1) continue;
            bool any = false; for (auto &t : Dmoves(s, p1, p2)) if (win(t, k - 2)) { any = true; break; }
            if (!any) res = false; }
        if (res) winK[ky] = max(winK[ky], k); else { auto &x = loseK[ky]; if (!x || x > k) x = k; }
        return res;
    }
    if (MODE == "L" || k == 1) {
        for (int p : advParents(s)) { bool any = false; for (auto &t : Lmoves(s, p)) if (win(t, k - 1)) { any = true; break; } if (!any) { res = false; break; } }
    } else { // LD2: adversary names p1 then p2 (p2 legal after the leaf on p1, which may be p2 = new leaf? no: D needs old parents)
        for (int p1 : advParents(s)) {
            // the builder may answer p1 alone if it can then answer every p2 (covers p2 = new leaf)
            vector<S> a1 = Lmoves(s, p1);
            // adversary's p2 choices depend on the tree after p1; compute from a representative (rule uses depth/last/root only)
            bool ok1 = true;
            // enumerate p2 by structure: p2 is an old vertex or the new leaf
            // We check: for every p2, exists answer.  Answers: (i) L on p1 then L on p2 ; (ii) D(p1,p2) if p2 old.
            if (a1.empty()) { // only D can help, for each legal p2 among old vertices; new-leaf p2 impossible
                // p2 legality: evaluate on a virtual tree; approximate using DEEP/ANY/CUR semantics via a fake insertion
            }
            // build a virtual state after p1 (label positions irrelevant for legality): put new leaf at top
            S v = s; v.m = s.m + 1; v.par[v.m] = p1; v.last = v.m;
            for (int q : advParents(v)) {
                bool any = false;
                if (q != v.m) for (auto &t : Dmoves(s, p1, q)) if (win(t, k - 2)) { any = true; break; }
                if (!any) for (auto &t1 : a1) { int q1 = (q == v.m) ? t1.last : (q + (q >= t1.last)); for (auto &t2 : Lmoves(t1, q1)) if (win(t2, k - 2)) { any = true; break; } if (any) break; }
                if (!any) { ok1 = false; break; }
            }
            if (!ok1) { res = false; break; }
        }
    }
    if (res) winK[ky] = max(winK[ky], k); else { auto &x = loseK[ky]; if (!x || x > k) x = k; }
    return res;
}
int main(int argc, char **argv) {
    RULE = argv[1]; MODE = argv[2]; int NMAX = atoi(argv[3]);
    for (int N = 3; N <= NMAX; N++) {
        bool w = false;
        if (MODE == "DPE" && N % 2 == 1) { // start from the path on 3 vertices, centre at 0 or 2
            for (int c = 0; c < 2 && !w; c++) { S s; s.m = 2; s.root = c ? 2 : 0; s.last = 1; for (int i = 0; i < 3; i++) s.par[i] = (i == s.root) ? -1 : s.root; if (win(s, N - 3)) w = true; }
            cout << RULE << " " << MODE << " N=" << N << " builder " << (w ? "WINS" : "LOSES") << " states=" << states << endl; continue; }
        for (int r = 0; r < 2 && !w; r++) { S s; s.m = 1; s.par[0] = s.par[1] = -1; s.root = r; s.par[1 - r] = r; s.last = 1 - r; if (win(s, N - 2)) w = true; }
        cout << RULE << " " << MODE << " N=" << N << " builder " << (w ? "WINS" : "LOSES") << " states=" << states << endl;
        if (!w && MODE != "DPE") break;
    }
}
