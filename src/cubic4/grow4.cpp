// Grow a small table out of a big one: for each word (ending in e) a chain of rows (ring join, places below Q0) that uses as
// few rows not yet chosen as possible.  ./grow big.rows chosen.rows words.txt...   chosen.rows is read if present and rewritten.
// env WALK=path of the walk program, LETTERS, ROUNDS: then repeat: walk the chosen rows, add chains for every refused word
// and for its one- and two-letter continuations, until nothing is refused (the big table is loaded once).
#include "solve4.h"
struct Tn { int ch[NL]; int head = -1; Tn() { memset(ch, -1, sizeof ch); } };
struct En { unsigned row; int next; int8_t q; };
static vector<Tn> T; static vector<En> E;
int main(int argc, char **argv) { const int Q0 = getenv("Q0") ? atoi(getenv("Q0")) : 16; int root[34]; T.reserve(1 << 20); for (int p = 0; p <= Q0; p++) root[p] = T.size(), T.emplace_back(); const int CAP = Q0;
  int li[256]; memset(li, -1, sizeof li); for (int i = 0; i < NL; i++) li[(int)LT[i]] = i;
  auto ins = [&](int t, const string &w, int q, unsigned row) { for (char c : w) { int l = li[(int)c]; if (T[t].ch[l] < 0) { int x = T.size(); T.emplace_back(); T[t].ch[l] = x; } t = T[t].ch[l]; } E.push_back({row, T[t].head, (int8_t)min(q, 31)}); T[t].head = E.size() - 1; };
  string buf; vector<size_t> off; unordered_map<string,unsigned> key;
  auto kof = [](const string &L) { istringstream s(L); string a, b, c, d; s >> a >> b >> c; if (a == "B") { s >> d; return a + " " + b + " " + c + " " + d; } return a + " " + b + " " + c; };
  set<string> have; { ifstream f(argv[2]); string L; while (getline(f, L)) have.insert(kof(L)); }
  vector<char> chosen; vector<float> cost; mt19937 rng(getenv("SEED") ? atoi(getenv("SEED")) : 1); uniform_real_distribution<float> U(0, 0.02);
  { ifstream f(argv[1]); string L; while (getline(f, L)) { istringstream s(L); string k, w; int p = 0, q, r = 0; s >> k; if (k == "B") s >> p >> w >> q; else if (k == "T") s >> w >> q >> r; else continue;
      unsigned id = off.size(); off.push_back(buf.size()); buf += L; buf += '\n'; bool h = !have.empty() && have.count(kof(L)); chosen.push_back(h); cost.push_back(h ? 0 : 1 + 0.03f * w.size() + U(rng));
      string rw(w.rbegin(), w.rend());
      if (k == "B") { if (p < Q0) ins(root[p], w, q, id); if (q < Q0) ins(root[q], rw, p, id); } else { ins(root[CAP], w, q, id); if (q < Q0) ins(root[q], rw + 'e', r, id); } } }
  off.push_back(buf.size()); fprintf(stderr, "big: %zu rows, trie %zu, chosen %zu\n", chosen.size(), T.size(), have.size());
  long nw = 0, fail = 0;
  static float D[200][34]; static struct { int i, p; unsigned row; } bk[200][34];
  auto solve = [&](const string &w) { int L = w.size(); if (L > 190) return; nw++;
      for (int i = 0; i <= L; i++) for (int p = 0; p <= 32; p++) D[i][p] = 1e9;
      auto run = [&](int t, int i, float base, int p0) { for (int j = i; j < L; j++) { t = T[t].ch[li[(int)w[j]]]; if (t < 0) return; for (int e = T[t].head; e >= 0; e = E[e].next) { int q = E[e].q; if (q >= Q0) { if (j + 1 < L) continue; q = 32; } float d = base + cost[E[e].row]; if (d < D[j+1][q]) D[j+1][q] = d, bk[j+1][q] = {i, p0, E[e].row}; } } };
      run(root[CAP], 0, 0, -1); run(root[0], 0, 0, 0);
      for (int i = 1; i < L; i++) for (int p = 0; p < Q0; p++) if (D[i][p] < 1e8) run(root[p], i, D[i][p], p);
      int best = -1; for (int p = 0; p <= 32; p++) if (D[L][p] < 1e8 && (best < 0 || D[L][p] < D[L][best])) best = p;
      if (best < 0) { fail++; return; }
      int i = L, p = best; while (i > 0) { auto b = bk[i][p]; if (!chosen[b.row]) chosen[b.row] = 1, cost[b.row] = 0; if (b.p < 0) break; i = b.i; p = b.p; } };
  for (int a = 3; a < argc; a++) { ifstream f(argv[a]); string w; while (f >> w) solve(w); }
  auto save = [&] {FILE *f = fopen(argv[2], "w"); long c = 0; for (size_t r = 0; r < chosen.size(); r++) if (chosen[r]) fwrite(buf.data() + off[r], 1, off[r+1] - off[r], f), c++; fclose(f); return c; };
  long c = save(); fprintf(stderr, "words %ld, no chain %ld, chosen rows %ld\n", nw, fail, c);
  if (!getenv("WALK")) return 0; string al = getenv("LETTERS"), ref = string(argv[2]) + ".ref", cmd = "Q0=" + to_string(Q0) + " MAXREF=20000 REF=" + ref + " " + getenv("WALK") + " '" + al + "' " + argv[2] + " >" + argv[2] + ".out 2>/dev/null";
  time_t t0 = time(0); for (int r = 1; r <= atoi(getenv("ROUNDS")); r++) { if (system(cmd.c_str())) { puts("walk failed"); return 1; } ifstream f(ref); string w; vector<string> W; while (f >> w) W.push_back(w);
    if (W.empty()) { printf("round %d: closed, 0 refused; rows %ld, %lds\n", r, c, (long)(time(0) - t0)); return 0; }
    for (auto &w : W) { solve(w); string u = w.substr(0, w.size() - 1); for (char x : al) { solve(u + x + 'e'); solve(u + x + al[(u.size() + x) % al.size()] + 'e'); } }
    c = save(); if (r % 50 == 0) printf("round %d: refused %zu, rows %ld, %lds\n", r, W.size(), c, (long)(time(0) - t0)), fflush(stdout); }
  puts("not closed"); }
