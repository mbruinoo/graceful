// dual.cpp: the turn-over of a line with a gap under every bracket (reverse left block, reverse right block; length d -> m-d).
// ./dual CLASS SMAX < trees : for every reachable opening with a common gap, compare its verdict with that of the turned line.
// prints by (n, dots missing): lines, agree, live->dead or dead->live, and the smallest disagreement.
#define main op_main
#include "../opening/op.cpp"
#undef main
static int commonGap(const VI& at) { VI pos; posOf(at, pos); vector<pair<int,int>> B; bracketsOf(at, pos, B); int lo = 0, hi = at.size(); for (auto& b : B) { lo = max(lo, b.first + 1); hi = min(hi, b.second); } return lo <= hi ? lo : -1; }
int main(int c, char** v) { CLS = string("TNBA").find(v[1]); int smax = atoi(v[2]); string line; map<pair<int,int>, array<long,5>> S; string ex; int exk = 1 << 20;
  while (getline(cin, line)) { string s = line; for (char& ch : s) if (ch == '-') ch = ' '; stringstream q(s); int a, b; TE.clear(); n = 0; while (q >> a >> b) { TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
    A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear(); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng();
    ST.clear(); OPEN.clear(); FULL.clear(); FULLSEEN.clear(); RMAX = 0; OPSMAX = smax; for (auto& e : startEdges()) clsLive({e.first, e.second});
    auto O = OPEN; OPSMAX = 0; for (auto& x : O) { int m = x.first.size(); if (m < 3 || m >= n) continue; auto& z = S[{n, n - m}]; int g = commonGap(x.first); if (g < 0) { z[4]++; continue; }
      VI d = x.first; reverse(d.begin(), d.begin() + g); reverse(d.begin() + g, d.end()); if (!graceful(d)) { puts("BUG"); return 1; }
      u64 h = lineHash(d, 0); bool seen = ST.count(h); int l2 = clsLive(d); z[0]++; z[1] += l2 == x.second; z[2] += x.second && !l2; z[3] += !x.second && l2; (void)seen;
      if (l2 != x.second && n * 100 + m < exk) { exk = n * 100 + m; ex = line + "| line"; for (int u : x.first) ex += " " + to_string(u); ex += x.second ? " live" : " dead"; ex += " | turned"; for (int u : d) ex += " " + to_string(u); ex += l2 ? " live" : " dead"; } } }
  printf("class %s\n   n miss  with-gap    agree  live>dead dead>live  no-gap\n", v[1]); for (auto& z : S) printf("%4d %4d %9ld  %.4f %9ld %9ld %8ld\n", z.first.first, z.first.second, z.second[0], z.second[0] ? (double)z.second[1] / z.second[0] : 0, z.second[2], z.second[3], z.second[4]); printf("smallest disagreement: %s\n", ex.c_str()); }
