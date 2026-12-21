// static.cpp: rooted trees (S, v) with NO graceful line at all having v on an end dot, against those with no A-buildable one.
// Enumerates every graceful line on m dots (product of m-d positions with a union-find cut). usage: ./static M
#define NOMAIN
#include "lines.cpp"
static int M; static L cur; static unordered_set<u64> R; static long CNT = 0; static vector<vector<int>> AD;
static void rec(int d, array<signed char, MX> c) { if (d == 0) { CNT++; adj(cur, M, AD); R.insert(rhash(AD, 0, -1)); return; }   // mirror images are both enumerated, so the left end suffices
  for (int a = 0; a + d < M; a++) { int x = c[a], y = c[a + d]; if (x == y) continue; auto e = c; for (int i = 0; i < M; i++) if (e[i] == y) e[i] = x; cur.a[d] = a; rec(d - 1, e); } }
int main(int argc, char** argv) { M = atoi(argv[1]); array<signed char, MX> c; for (int i = 0; i < MX; i++) c[i] = i; memset(cur.a, 0, MX); rec(M - 1, c);
  ifstream f("out/trees" + to_string(M) + ".txt"); string ln; map<u64, string> all; while (getline(f, ln)) { for (char& ch : ln) if (ch == '-') ch = ' '; stringstream ss(ln); AD.assign(M, {}); int u, v; while (ss >> u >> v) { AD[u].push_back(v); AD[v].push_back(u); } for (int r = 0; r < M; r++) all[rhash(AD, r, -1)] = rstr(AD, r, -1); }
  long k = 0; string s; for (auto& x : all) if (!R.count(x.first)) { k++; s += " " + x.second; } printf("m=%d graceful lines %ld rooted trees %zu, none with the root on an end: %ld:%s\n", M, CNT, all.size(), k, s.c_str()); }
