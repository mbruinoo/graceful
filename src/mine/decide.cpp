// decide.cpp: live / dead verdict of given openings by restarted depth-first search (class moves of src/opening/op.cpp).
// ./decide CAPSEC < rows (class live size line n tree); prints the row with the verdict in field 2: 1 live, 0 dead (exhausted), U undecided.
#define main op_main
#include "../opening/op.cpp"
#undef main
int main(int c, char** v) { double cap = c > 1 ? atof(v[1]) : 1; string ln, last; rng.seed(9);
  while (getline(cin, ln)) { vector<string> p; { stringstream q(ln); string x; while (getline(q, x, '\t')) p.push_back(x); } if (p.size() < 6) continue; int cl = string("TNBA").find(p[0]);
    if (p[5] != last || cl != CLS) { last = p[5]; CLS = cl; string s = last; for (char& ch : s) if (ch == '-') ch = ' '; stringstream q(s); int a, b; TE.clear(); n = 0; while (q >> a >> b) { TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
      A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear(); DEAD.clear();
      DIST.assign(n, vector<short>(n, -1)); for (int s0 = 0; s0 < n; s0++) { VI qq = {s0}; DIST[s0][s0] = 0; for (size_t i = 0; i < qq.size(); i++) for (int y : A[qq[i]]) if (DIST[s0][y] < 0) { DIST[s0][y] = DIST[s0][qq[i]] + 1; qq.push_back(y); } }
      Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng(); HUBLEAF.assign(n, 0); initQ(); }
    VI at; { string s = p[3]; for (char& ch : s) if (ch == ',') ch = ' '; stringstream q(s); int x; while (q >> x) at.push_back(x); } if (!graceful(at)) { cerr << "NOT GRACEFUL\n"; return 1; }
    auto t1 = Clock::now(); DEADLINE = t1 + chrono::milliseconds((long)(cap * 1000)); string res = "U"; for (int r = 0; !timeUp(); r++) { PATH = {at}; DFSCAP = NODES + 1000 * luby(r); DFSCAPPED = false; if (dfs(at, 0)) { res = "1"; break; } if (!DFSCAPPED && !timeUp()) { res = "0"; break; } }
    cout << p[0] << '\t' << res; for (int i = 2; i < 6; i++) cout << '\t' << p[i]; cout << '\n'; } }
