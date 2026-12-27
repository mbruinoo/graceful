// Second program for single trees: complete alpha search of tools/meet/referee/work_degree4_claim/whole.cpp (lengths n-1, n-2, ... in turn; trees as codes, no words).
// ./one < codes     one code a line, as whole.cpp prints them
#define main whole_main
#include "../../../tools/meet/referee/work_degree4_claim/whole.cpp"
#undef main
int main() { string s; vector<string> Q; while (cin >> s) if (s[0] == '(') Q.push_back(s); atomic<size_t> nx{0}; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t i; mt19937 g(7); while ((i = nx++) < Q.size()) { G a = parse(Q[i]); int res = -1; long tot = 0; for (long lim = 100000; res < 0; lim *= 4) { G b = shuf(a, g); Se z(b, true, lim, 1); res = z.run(); tot += z.nodes; if (res == 1 && !test(b, z.f, true)) { puts("BAD"); exit(1); } } string o = to_string(a.size()) + (res ? " alpha " : " none ") + to_string(tot) + " steps " + Q[i] + "\n"; fputs(o.c_str(), stdout); fflush(stdout); } });
  for (auto &x : th) x.join(); }
