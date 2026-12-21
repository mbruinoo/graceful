// chain.cpp: does every tree have a build chain on which a LINE RULE holds at every line?   ./chain CLASS RULE [CAPSEC=10] [SMIN=2] < trees
// The start edge and the finished line are not tested; SMIN: lines with fewer dots are not tested either. Exhaustive with a memo unless the cap hits.
// prints one line per tree without a chain (NONE = search exhausted, UNDEC = cap) and a summary. Rules: see ruleOf(); join with + (and), / (or).
#define main op_main
#include "../opening/op.cpp"
#undef main
struct Ln { int m; VI dem, kids, dep, spc; int mx; vector<pair<int,int>> sg, B; bool common; int lo, hi, a1, b1; VI ports, per; };
static map<pair<int,int>, int> HGT; static vector<pair<int,int>> HTE;
static int hgt(int c, int p) { auto it = HGT.find({c, p}); if (it != HGT.end()) return it->second; int h = 0; for (int y : A[c]) if (y != p) h = max(h, hgt(y, c)); return HGT[{c, p}] = h + 1; }
static Ln look(const VI& at) { if (HTE != TE) { HGT.clear(); HTE = TE; } Ln L; L.m = at.size(); VI pos; posOf(at, pos); L.dem.assign(L.m, 0); L.kids = L.dep = L.spc = L.dem; L.mx = 0;
  for (int i = 0; i < L.m; i++) { int v = at[i]; for (int y : A[v]) if (pos[y] < 0) { L.kids[i]++; L.dep[i] = max(L.dep[i], hgt(y, v)); L.dem[i] += PAR0[y] == v ? SZ0[y] : n - SZ0[v]; } L.mx = max(L.mx, L.dem[i]); }
  bracketsOf(at, pos, L.B); L.lo = 0; L.hi = L.m; for (auto& b : L.B) { L.lo = max(L.lo, b.first + 1); L.hi = min(L.hi, b.second); if (b.second - b.first == 1) L.a1 = b.first, L.b1 = b.second; } L.common = L.lo <= L.hi; L.spc[0] = L.spc[L.m - 1] = 1; if (L.common) L.spc[L.a1] = L.spc[L.b1] = 1;
  sortedGaps(at, L.sg); L.ports.assign(L.m, 0); L.per = L.ports; for (int i = 0; i < L.m; i++) for (auto& x : L.sg) if (lam(x.first, i) == L.m - x.second) { L.ports[i]++; if (x.second == 0 || x.second == L.m - 1) L.per[i]++; } return L; }
typedef function<bool(const Ln&)> Pred;
static Pred atom(string r) { int t = 0; size_t e = r.find('='); if (e != string::npos) t = stoi(r.substr(e + 1)), r = r.substr(0, e);
  auto anymx = [](const Ln& L, auto f) { for (int i = 0; i < L.m; i++) if (L.dem[i] == L.mx && f(i)) return true; return false; };
  if (r == "none") return [](const Ln&) { return true; };
  if (r == "Q") return [=](const Ln& L) { return max(L.dem[0], L.dem[L.m - 1]) == L.mx; };
  if (r == "Qstar") return [=](const Ln& L) { return L.common && max(L.dem[L.a1], L.dem[L.b1]) == L.mx; };
  if (r == "Qshort") return [=](const Ln& L) { return max(L.dem[L.a1], L.dem[L.b1]) == L.mx; };                 // shortest bracket, common gap or not
  if (r == "common") return [=](const Ln& L) { return L.common; };
  if (r == "port") return [=](const Ln& L) { return anymx(L, [&](int i) { return L.ports[i] > 0; }); };          // some dot of largest demand has a port
  if (r == "allport") return [=](const Ln& L) { for (int i = 0; i < L.m; i++) if (L.dem[i] && !L.ports[i]) return false; return true; };
  if (r == "portless") return [=](const Ln& L) { int c = 0; for (int i = 0; i < L.m; i++) c += L.dem[i] && !L.ports[i]; return c <= t; };  // at most t waiting dots without a port
  if (r == "portlessdem") return [=](const Ln& L) { int c = 0; for (int i = 0; i < L.m; i++) if (!L.ports[i]) c += L.dem[i]; return c <= t; };
  if (r == "bigport") return [=](const Ln& L) { for (int i = 0; i < L.m; i++) if (L.dem[i] >= t && !L.ports[i]) return false; return true; };
  if (r == "waiting") return [=](const Ln& L) { int c = 0; for (int i = 0; i < L.m; i++) c += L.dem[i] > 0; return c <= t; };
  if (r == "inwait") return [=](const Ln& L) { int c = 0; for (int i = 1; i + 1 < L.m; i++) c += L.dem[i] > 0; return c <= t; };       // waiting dots inside
  if (r == "offwait") return [=](const Ln& L) { int c = 0; for (int i = 1; i + 1 < L.m; i++) c += L.dem[i] > 0 && !(L.common && (i == L.a1 || i == L.b1)); return c <= t; }; // waiting dots at neither place
  if (r == "offdem") return [=](const Ln& L) { int c = 0; for (int i = 1; i + 1 < L.m; i++) if (!(L.common && (i == L.a1 || i == L.b1))) c = max(c, L.dem[i]); return c <= t; };
  if (r == "anyend") return [=](const Ln& L) { return L.dem[0] || L.dem[L.m - 1]; };
  if (r == "anyperm") return [=](const Ln& L) { return L.dem[0] || L.dem[L.m - 1] || (L.common && (L.dem[L.a1] || L.dem[L.b1])); };
  if (r == "bur") return [=](const Ln& L) { for (int i = 0; i < L.m; i++) if (!L.spc[i] && L.dep[i] > t) return false; return true; };          // branches missing below buried dots have depth <= t
  if (r == "burdem") return [=](const Ln& L) { int c = 0; for (int i = 0; i < L.m; i++) if (!L.spc[i]) c += L.dem[i]; return c <= t; };       // at most t dots missing below buried dots in all
  if (r == "burone") return [=](const Ln& L) { int c = 0; for (int i = 0; i < L.m; i++) if (!L.spc[i]) c += L.dem[i] > 0; return c <= t; };   // at most t buried dots waiting
  if (r == "endpc") return [=](const Ln& L) { return max(L.dem[0], L.dem[L.m - 1]) * 100 >= t * L.mx; };                                    // an end dot has at least t % of the largest demand
  if (r == "specpc") return [=](const Ln& L) { int c = 0; for (int i = 0; i < L.m; i++) if (L.spc[i]) c = max(c, L.dem[i]); return c * 100 >= t * L.mx; };   // a special dot has
  if (r == "burpc") return [=](const Ln& L) { int c = 0, a = 0; for (int i = 0; i < L.m; i++) { a += L.dem[i]; if (!L.spc[i]) c += L.dem[i]; } return c * 100 <= t * a || c <= 4; };   // buried dots carry at most t % of all demand (or 4 dots)
  if (r == "short") return [=](const Ln& L) { return L.dem[L.a1] || L.dem[L.b1]; };
  cerr << "unknown rule " << r << "\n"; exit(2); }
static Pred ruleOf(const string& s) { vector<vector<Pred>> D(1); string cur; for (char ch : s + "/") { if (ch == '+' || ch == '/') { D.back().push_back(atom(cur)); cur = ""; if (ch == '/') D.push_back({}); } else cur += ch; } D.pop_back();
  return [D](const Ln& L) { for (auto& C : D) { bool ok = true; for (auto& p : C) if (!p(L)) { ok = false; break; } if (ok) return true; } return false; }; }
static Pred RL; static unordered_set<u64> BADL; static long NN; static bool CUT; static int SMIN = 2; static vector<VI> CH;
static bool go(const VI& at) { int m = at.size(); if (m == n) return true; if ((++NN & 255) == 0 && timeUp()) CUT = true; if (CUT) return false; u64 h = lineHash(at, 0); if (BADL.count(h)) return false;
  vector<Mv> mv; genForward(at, 0, mv); vector<pair<double, VI>> ch; for (auto& x : mv) { VI b = applyIns(at, x); if ((int)b.size() < n && (int)b.size() >= SMIN && !RL(look(b))) continue; ch.push_back({-(double)score(b, 0) - rng() % 100, b}); }
  sort(ch.begin(), ch.end()); for (auto& x : ch) { if (go(x.second)) { CH.push_back(x.second); return true; } if (CUT) return false; } BADL.insert(h); return false; }
#ifndef NOMAIN
int main(int c, char** v) { CLS = string("TNBA").find(v[1]); RL = ruleOf(v[2]); double cap = c > 3 ? atof(v[3]) : 10; if (c > 4) SMIN = atoi(v[4]); string ln; long tot = 0, ok = 0, none = 0, un = 0; rng.seed(3); bool show = getenv("CHAINS");
  while (getline(cin, ln)) { string s = ln; for (char& ch : s) if (ch == '-') ch = ' '; stringstream q(s); int a, b; TE.clear(); n = 0; while (q >> a >> b) { TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
    A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear(); Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng(); HUBLEAF.assign(n, 0); initQ();
    BADL.clear(); CUT = false; CH.clear(); DEADLINE = Clock::now() + chrono::milliseconds((long)(cap * 1000)); bool f = false; auto SE = startEdges(); shuffle(SE.begin(), SE.end(), rng); for (auto& e : SE) if (go({e.first, e.second})) { f = true; CH.push_back({e.first, e.second}); break; }
    tot++; if (f) { ok++; if (show) { printf("CHAIN %s |", ln.c_str()); for (int i = CH.size() - 1; i >= 0; i--) { printf(" "); for (size_t j = 0; j < CH[i].size(); j++) printf(j ? ",%d" : "%d", CH[i][j]); } puts(""); } } else if (CUT) { un++; printf("UNDEC n %d %s\n", n, ln.c_str()); } else { none++; printf("NONE n %d %s\n", n, ln.c_str()); } }
  printf("class %s rule %s smin %d: trees %ld chain %ld NONE %ld UNDEC %ld\n", v[1], v[2], SMIN, tot, ok, none, un); }
#endif
