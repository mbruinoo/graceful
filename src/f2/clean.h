// clean.h: clean sets. A set D of leaves is CLEAN on a graceful line when every bracket passes over exactly as many dots of D as there are shorter brackets in D.
#include "ln.h"
static bool clean(const L& x, const vector<int>& D, const vector<int>& len) { // len = bracket lengths of D, any order
  for (int d = 1; d < x.m; d++) { int c = 0, r = 0; for (size_t i = 0; i < D.size(); i++) { if (x.a[d] < D[i] && D[i] < x.a[d] + d) c++; if (len[i] < d) r++; } if (c != r) return false; } return true; }
struct Leaf { int s, w, len; };
static vector<Leaf> lvs(const L& x) { int dg[MX + 1] = {0}, nb[MX + 1] = {0}, ln[MX + 1] = {0}; for (int d = 1; d < x.m; d++) { int a = x.a[d], b = a + d; dg[a]++; dg[b]++; nb[a] = b; nb[b] = a; ln[a] = ln[b] = d; } vector<Leaf> r; for (int s = 1; s < x.m; s++) if (dg[s] == 1) r.push_back({s, nb[s], ln[s]}); return r; }
