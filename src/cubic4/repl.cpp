// ./repl X rows [SAMPLE] : for every new letter Y (and b..k), how many rows with exactly one X have a version with Y in its
// place and the same end places.  SAMPLE rows are tried per letter.
#include "solve4.h"
struct Row { int p, q; string w; };
static Row rd(const string &L) { istringstream s(L); string k; Row r; s >> k; if (k == "B") s >> r.p >> r.w >> r.q; else { string w; int q, c; s >> w >> q >> c; r = {c, q, "e" + w}; } return r; }
int main(int c, char **v) { char X = v[1][0]; int S = c > 3 ? atoi(v[3]) : 100; vector<Row> R; { ifstream f(v[2]); string L; while (getline(f, L)) { Row r = rd(L); if (count(r.w.begin(), r.w.end(), X) == 1) R.push_back(r); } }
  mt19937 g(3); shuffle(R.begin(), R.end(), g); if ((int)R.size() > S) R.resize(S);
  for (int y = 11; y < NL; y++) { int ok = 0, none = 0, un = 0; for (auto &r : R) { string w = r.w; w[w.find(X)] = LT[y]; Tree t(w, false); if (t.n > 127) { un++; continue; } Search s(t); int z = -1; int q = r.q >= 16 ? -1 : r.q; for (int k = 0; k < 40 && z < 0; k++) z = s.run(r.p, q, 300 + 4 * t.n, 1, k); (z > 0 ? ok : z ? un : none)++; }
    printf("%c %d nodes %d: ok %d none %d undecided %d of %zu\n", LT[y], y, WT[y], ok, none, un, R.size()); fflush(stdout); } }
