// rooted.cpp: step forms of the rooted hypothesis, over ALL lines of all trees at once (enumeration of lines.cpp).
// PORT: (S, v, w): v on an end dot of an X-buildable line of S and w != v has a port, v staying on its end after the insert.
// LAST: (T, v, y): v on an end dot of an X-line of T, y != v a leaf of T, the last move of some X-chain to that line adds y.
// Missing triples are counted by j = leaf children of v (in LAST: other than y).   usage: ./rooted MAXN [EXAMPLES]
#define NOMAIN
#include "lines.cpp"
static vector<vector<int>> AD; static u64 HV[MX + 1]; static int PAR[MX + 1];
static u64 dfsh(int c, int p) { u64 s = 0x1234567; PAR[c] = p; for (int y : AD[c]) if (y != p) s += mix(dfsh(y, c) + 0x9e3779b97f4a7c15ULL); HV[c] = s; return mix(s); }
// rooted hash with w marked (after dfsh(root))
static u64 marked(int w) { u64 old = mix(HV[w]), nw = mix(HV[w] ^ 0x5bd1e995a7c3f1ULL); int c = w; while (PAR[c] >= 0) { int p = PAR[c]; u64 s = HV[p] - mix(old + 0x9e3779b97f4a7c15ULL) + mix(nw + 0x9e3779b97f4a7c15ULL); old = mix(HV[p]); nw = mix(s); c = p; } return nw; }
static string mstr(int c, int p, int w) { vector<string> k; for (int y : AD[c]) if (y != p) k.push_back(mstr(y, c, w)); sort(k.rbegin(), k.rend()); string s = c == w ? "[" : "("; for (auto& x : k) s += x; return s + (c == w ? "]" : ")"); }
int main(int argc, char** argv) { bool FIX = getenv("FIX") != nullptr; int N = atoi(argv[1]), LM = argc > 2 ? atoi(argv[2]) : 2; vector<Set> S(N + 1); L e; memset(e.a, 0, MX); S[2][e] = 15; const char* cn[4] = {"T", "N", "B", "A"};
  vector<unordered_map<u64, u8>> P(N + 1), Q(N + 1);   // triple hash -> class bits
  for (int m = 2; m <= N; m++) {
    for (auto& it : S[m]) { const L& x = it.first; adj(x, m, AD);
      vector<pair<int,int>> pt; for (int g = 0; g <= m; g++) { int c = 0, mn = 99; for (int d = 1; d < m; d++) if (x.a[d] < g && g <= x.a[d] + d) { c++; mn = min(mn, d); } if (!(c == 0 || mn == m - c)) continue; int D = m - c; if (g - D >= 0) pt.push_back({g, g - D}); if (g + D - 1 < m) pt.push_back({g, g + D - 1}); }
      for (int r : {0, m - 1}) { if (FIX && r) break; dfsh(r, -1); for (auto& q : pt) if (q.second != r && !(r == 0 ? q.first == 0 : q.first == m)) P[m][marked(q.second)] |= it.second; } }
    // expected triples
    ifstream f("out/trees" + to_string(m) + ".txt"); string ln; map<string, array<int, 10>> H; map<string, array<string, 10>> ex; unordered_set<u64> sP, sQ; long tP = 0, tQ = 0;
    while (getline(f, ln)) { for (char& ch : ln) if (ch == '-') ch = ' '; stringstream ss(ln); AD.assign(m, {}); int u, v; while (ss >> u >> v) { AD[u].push_back(v); AD[v].push_back(u); }
      for (int r = 0; r < m; r++) { dfsh(r, -1); int lc = 0; for (int y : AD[r]) lc += AD[y].size() == 1;
        for (int w = 0; w < m; w++) if (w != r) { u64 h = marked(w);
          if (m <= N && sP.insert(h).second) { tP++; auto it = P[m].find(h); u8 b = it == P[m].end() ? 0 : it->second; for (int c = 0; c < 4; c++) if (!(b >> c & 1)) { string k = string("PORT ") + cn[c]; int j = min(lc, 9); if (H[k][j]++ < LM) ex[k][j] += " " + mstr(r, -1, w); } }
          if (AD[w].size() == 1 && sQ.insert(h).second) { tQ++; int j = min(9, lc - (int)(AD[w][0] == r)); auto it = Q[m].find(h); u8 b = it == Q[m].end() ? 0 : it->second; for (int c = 0; c < 4; c++) if (!(b >> c & 1)) { string k = string("LAST ") + cn[c]; if (H[k][j]++ < LM) ex[k][j] += " " + mstr(r, -1, w); } } } } }
    if (m >= 5) { printf("%sm=%d  lines %zu  PORT triples %ld  LAST triples %ld   missing by j = 0..6:\n", FIX ? "FIX " : "", m, S[m].size(), tP, tQ);
      for (auto& h : H) { printf("   %s:", h.first.c_str()); for (int j = 0; j <= 6; j++) printf(" %d", h.second[j]); if (h.first.back() != 'T') for (int j = 1; j <= 6; j++) if (h.second[j]) printf("  j%d:%s", j, ex[h.first][j].c_str()); printf("\n"); } fflush(stdout); }
    if (m == N) break;
    for (auto& it : S[m]) moves(it.first, m, [&](const L& y, int bits, int sz, int s0, int s1) { int M = m + sz; if (M > N || !(it.second & bits)) return; u8 b = it.second & bits; if (FIX && s0 == 0) return; S[M][FIX ? y : canon(y, M)] |= b;
      adj(y, M, AD); for (int r : {0, M - 1}) { if (FIX && r) break; dfsh(r, -1); for (int t = 0; t < sz; t++) { int s = t ? s1 : s0; if (s != r) Q[M][marked(s)] |= b; } } });
    if (m >= 3) Set().swap(S[m]); unordered_map<u64,u8>().swap(P[m]); unordered_map<u64,u8>().swap(Q[m]); } }
