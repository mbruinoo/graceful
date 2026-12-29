// (copy of ../cubic3 with 67 letters)
// The rows as tries, one per entry place, and one letter of reading.
#pragma once
#include "solve4.h"
struct Nd { int ch[NL]; unsigned out = 0; bool more = false; Nd() { fill(ch, ch + NL, -1); } };
static vector<Nd> T; static int root[32], troot, P = 0;
static int nwn() { T.emplace_back(); return T.size() - 1; }
static void put(int r, const string &w, int q) { for (char c : w) { int l = lid(c); if (T[r].ch[l] < 0) { int x = nwn(); T[r].ch[l] = x; T[r].more = true; } r = T[r].ch[l]; } T[r].out |= 1u << q; }
// words are joined on places 0..Q0-1 only; a later exit place is kept as bit 31: the word is accepted there, nothing is joined on
static int Q0 = getenv("Q0") ? atoi(getenv("Q0")) : 7;
static int ex(int q) { return q < Q0 ? q : 31; }
static void addB(int p, const string &w, int q) { if (p >= Q0) return; put(root[p], w, ex(q)); P = max(P, p + 1); if (q < Q0) P = max(P, q + 1); }
static void addRow(const string &line, const string &al) { istringstream s(line); string k, w; int p, q, r; s >> k; if (k == "B") s >> p >> w >> q; else if (k == "T") s >> w >> q >> r; else return;
  for (char c : w) if (c != 'e' && al.find(c) == string::npos) return; string rw(w.rbegin(), w.rend());
  if (k == "B") { addB(p, w, q); addB(q, rw, p); } else { put(troot, w, ex(q)); if (q < Q0) P = max(P, q + 1); addB(q, rw + 'e', r); } }
static void initT() { T.clear(); for (int p = 0; p < 32; p++) root[p] = nwn(); troot = nwn(); P = 0; }
typedef vector<int> S;
static unsigned step(const S &old, int l, S &o) { o.clear(); unsigned m = 0; for (int x : old) { int y = T[x].ch[l]; if (y >= 0) { m |= T[y].out; if (T[y].more) o.push_back(y); } } for (int p = 0; p < P; p++) if (m >> p & 1) o.push_back(root[p]); sort(o.begin(), o.end()); o.erase(unique(o.begin(), o.end()), o.end()); return m; }
static S start() { S s{root[0], troot}; sort(s.begin(), s.end()); return s; }
