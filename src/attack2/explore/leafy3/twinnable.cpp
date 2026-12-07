// All buildable placements of a tree T (any usable gap, every new point mapped into T), and how many
// are "fully twinnable": every non-leaf vertex has a removable leaf neighbour (Lemma LR test).
// By the twin lemma (README §15) a fully twinnable buildable placement of the corona S (.) K1 gives
// a buildable placement of every leafy tree with skeleton S.
// Input lines "<tag> a-b ...". Output: tag, #buildable placements, #fully twinnable, one example.
#include <bits/stdc++.h>
using namespace std;
int n; vector<int> adjT[64]; int degT[64]; string dcode[64][64];
string rcode(int v, int p) { vector<string> c; for (int w : adjT[v]) if (w != p) c.push_back(rcode(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
struct St { int m; vector<int> lo, mp; };
unordered_set<string> seen; set<vector<int>> finals; map<vector<int>,int> zeroOf;
string key(const St &s) { string k; for (int d = 1; d <= s.m; d++) k += char(s.lo[d]); k += '|'; for (int x = 0; x <= s.m; x++) { int v = s.mp[x]; k += char(degT[v] == 1 ? 100 + adjT[v][0] : v); } return k; }
int usable(const St &s, int g) { int k = 0, mn = 999; for (int d = 1; d <= s.m; d++) { int a = s.lo[d], b = a + d; if (a <= g - 1 && b >= g) { k++; mn = min(mn, d); } } int r = s.m + 1 - k; if (k > 0 && mn != r) return -1; return r; }
St ins(const St &s, int g, int t, int r, int newv) { St y; y.m = s.m + 1; y.lo.assign(y.m + 1, 0); y.mp.assign(y.m + 1, 0);
    for (int d = 1; d <= s.m; d++) { int L = d >= r ? d + 1 : d; int a = s.lo[d] >= g ? s.lo[d] + 1 : s.lo[d]; y.lo[L] = a; }
    int tn = t >= g ? t + 1 : t; y.lo[r] = min(tn, g); for (int x = 0; x <= s.m; x++) y.mp[x >= g ? x + 1 : x] = s.mp[x]; y.mp[g] = newv; return y; }
vector<int> cands(const St &s, int v) { vector<char> used(n, 0); for (int x = 0; x <= s.m; x++) used[s.mp[x]] = 1; vector<int> out; set<string> cls; for (int w : adjT[v]) if (!used[w] && cls.insert(dcode[v][w]).second) out.push_back(w); return out; }
void dfs(const St &s) {
    if (!seen.insert(key(s)).second) return;
    if (s.m + 1 == n) { { vector<int> v(s.lo.begin() + 1, s.lo.end()); finals.insert(v); int z0 = -1; for (int x = 0; x <= s.m; x++) if (s.mp[x] == 0) z0 = x; zeroOf[v] = z0; } return; }
    for (int g = 0; g <= s.m + 1; g++) { int r = usable(s, g); if (r < 0) continue;
        for (int side = 0; side < 2; side++) { int t = side ? g + r - 1 : g - r; if (t < 0 || t > s.m) continue;
            for (int w : cands(s, s.mp[t])) dfs(ins(s, g, t, r, w)); } }
}
bool twinnable(const vector<int> &lo, int skip = -1) {
    int m = lo.size(); vector<int> deg(m + 1, 0), nbr(m + 1, -1), len(m + 1, 0);
    for (int d = 1; d <= m; d++) { int a = lo[d - 1], b = a + d; deg[a]++; deg[b]++; nbr[a] = b; nbr[b] = a; len[a] = len[b] = d; }
    vector<char> has(m + 1, 0);
    for (int v = 0; v <= m; v++) if (deg[v] == 1) {
        int r = len[v]; bool ok = true;
        for (int d = 1; d <= m && ok; d++) { int a = lo[d - 1], b = a + d; bool over = a < v && v < b; if (over != (d > r)) ok = false; }
        if (ok) has[nbr[v]] = 1; }
    for (int v = 0; v <= m; v++) if (deg[v] > 1 && !has[v] && v != skip) return false;
    return true;
}
int main() {
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tag, tok; ss >> tag; vector<pair<int,int>> E;
        while (ss >> tok) { int a, b; sscanf(tok.c_str(), "%d-%d", &a, &b); E.push_back({a, b}); }
        n = E.size() + 1; for (int i = 0; i < n; i++) { adjT[i].clear(); degT[i] = 0; }
        for (auto [a, b] : E) { adjT[a].push_back(b); adjT[b].push_back(a); degT[a]++; degT[b]++; }
        for (int v = 0; v < n; v++) for (int w : adjT[v]) dcode[v][w] = rcode(w, v);
        seen.clear(); finals.clear();
        for (auto [a, b] : E) for (int o = 0; o < 2; o++) { St s; s.m = 1; s.lo = {0, 0}; s.mp = {o ? b : a, o ? a : b}; dfs(s); }
        long tw = 0; string ex;
        for (auto &lo : finals) if (twinnable(lo)) { if (!tw) for (int d = 1; d <= (int)lo.size(); d++) ex += to_string(lo[d - 1]) + "-" + to_string(lo[d - 1] + d) + " "; tw++; }
        long tz = 0; string ez; for (auto &lo : finals) { int z = zeroOf[lo]; int m = lo.size(); if ((z == 0 || z == m) && twinnable(lo, z)) { if (!tz) { for (int d = 1; d <= m; d++) { int a = lo[d-1], b = a + d; if (z == m) { int t = m - b; b = m - a; a = t; } ez += to_string(a) + "-" + to_string(b) + " "; } } tz++; } }
        printf("%s buildable=%zu twinnable=%ld armtwin_c_at_0=%ld %s| %s\n", tag.c_str(), finals.size(), tw, tz, ex.c_str(), ez.c_str()); fflush(stdout);
    }
}
