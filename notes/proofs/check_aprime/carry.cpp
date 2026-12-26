// Carries the hand proof out: reads "CUT word p q k d.." from recipe.py, labels both pieces (large pieces by further cuts), joins, tests from the definition.
#define main walk_main
#include "walk.cpp"
#undef main
struct Big { Solver s; bool hard = false; Big() : s(T) {}
  static Lab flip(Lab a) { reverse(a.s.begin(), a.s.end()); reverse(a.l.begin(), a.l.end()); return a; }
  bool make(W w, int p, int q, Lab& a, int depth = 0) { if (excluded(w, p, q)) return false; if (w.n() <= 44) { s.budget = 40; s.dead.clear(); return s.solve(w, p, q, a) || s.tries(w, p, q, 3000, 6, 1, a) || (hard && s.tries(w, p, q, 300000, 60, 9, a)); } if (depth > 12) return false;
    vector<pair<int,int>> cs; for (int c = 1; c < w.L; c++) cs.push_back({abs(2 * w.sub(0, c).n() - w.n()), c}); sort(cs.begin(), cs.end()); int tries = 0;
    for (auto& cc : cs) { int c = cc.second; W x = w.sub(0, c), y = w.sub(c, w.L); int A[2]; x.sides(A); int t = q - A[(w.L - 1) & 1]; M m = okxW(x, p) & okyR(y.rev(), t);
      for (int d = 0; d < 64; d++) if (m >> d & 1) { if (tries++ > 6) return false; if (join(w, p, q, c, d, a, depth + 1)) return true; break; } } return false; }
  bool join(W w, int p, int q, int c, int d, Lab& a, int depth) { W x = w.sub(0, c), y = w.sub(c, w.L); int A[2]; x.sides(A); Lab b, g; if (!make(x, p, A[(c - 1) & 1] - 1 - d, b, depth)) return false;
    if (!make(y.rev(), q - A[(w.L - 1) & 1], d, g, depth)) return false; a = Solver::glue(x, y, b, flip(g), true); return true; } };
int main(int c, char** v) { if (!T.load(v[1])) return 1; ifstream f(v[2]); vector<pair<string, vector<int>>> z; string l; while (getline(f, l)) { if (l.rfind("CUT", 0)) continue; istringstream i(l); string a, b; i >> a >> b; vector<int> k; int t; while (i >> t) k.push_back(t); if (b.size() <= 62) z.push_back({b, k}); }
  long ok = 0, no = 0, bad = 0;
  #pragma omp parallel reduction(+:ok,no,bad)
  { Big B; Lab a;
    #pragma omp for schedule(dynamic,1)
    for (size_t i = 0; i < z.size(); i++) { W w = parse(z[i].first); auto& k = z[i].second; bool f = false; for (size_t j = 3; j < k.size() && !f; j++) f = B.join(w, k[0], k[1], k[2], k[j], a, 0); if (!f) { B.hard = true; for (size_t j = 3; j < k.size() && !f; j++) f = B.join(w, k[0], k[1], k[2], k[j], a, 0); B.hard = false; }
      if (!f) { no++; printf("NOT BUILT %s %d %d\n", w.str().c_str(), k[0], k[1]); continue; } if (verify(w, a, k[0], k[1])) ok++; else bad++; } }
  printf("cuts of the hand proof carried out: %zu, built and right %ld, wrong %ld, a piece not built %ld\n", z.size(), ok, bad, no); }
