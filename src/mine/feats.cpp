// feats.cpp: a wide table of integer features for openings (line L of a subtree S of T).
// stdin rows: class <tab> live <tab> size <tab> v0,v1,... <tab> n <tab> tree edges     (fetch.sh, op2tsv.py)
// stdout: header line of names, then one row of integers per input row (same order).
// Move generation and sorted gaps are those of src/opening/op.cpp, included as is.
#define main op_main
#include "../opening/op.cpp"
#undef main
static vector<vector<int>> SUBS; // SUBS[v][i] = size of the component of T - v holding neighbour i
static vector<int> CENT; static int DIAM, MAXD, NLEAF, IMBT; static vector<int> COL;
static int subsz(int c, int p) { int s = 1; for (int y : A[c]) if (y != p) s += subsz(y, c); return s; }
static void setTree(const string& tr) { string s = tr; for (char& c : s) if (c == '-') c = ' '; stringstream q(s); int a, b; TE.clear(); n = 0;
  while (q >> a >> b) { TE.push_back({a, b}); n = max(n, max(a, b) + 1); }
  A.assign(n, {}); for (auto& e : TE) { A[e.first].push_back(e.second); A[e.second].push_back(e.first); } RHm.clear();
  DIST.assign(n, vector<short>(n, -1)); DIAM = 0; for (int s0 = 0; s0 < n; s0++) { VI qq = {s0}; DIST[s0][s0] = 0; for (size_t i = 0; i < qq.size(); i++) for (int y : A[qq[i]]) if (DIST[s0][y] < 0) { DIST[s0][y] = DIST[s0][qq[i]] + 1; qq.push_back(y); } DIAM = max<int>(DIAM, DIST[s0][qq.back()]); }
  SUBS.assign(n, {}); MAXD = NLEAF = 0; int best = 1 << 20; VI mc(n, 0); for (int v = 0; v < n; v++) { for (int y : A[v]) { SUBS[v].push_back(subsz(y, v)); mc[v] = max(mc[v], SUBS[v].back()); } best = min(best, mc[v]); MAXD = max<int>(MAXD, A[v].size()); NLEAF += A[v].size() == 1; }
  CENT.clear(); for (int v = 0; v < n; v++) if (mc[v] == best) CENT.push_back(v);
  COL.assign(n, 0); int c = 0; for (int v = 0; v < n; v++) { COL[v] = DIST[0][v] & 1; c += COL[v] ? 1 : -1; } IMBT = abs(c);
  Z.assign(n, vector<u64>(n)); for (auto& r : Z) for (auto& x : r) x = rng(); }
static vector<pair<string,int>> F; static void put(const char* k, int v) { F.push_back({k, v}); }
static void compute(VI at) {
  F.clear(); int m = at.size(); VI pos; posOf(at, pos);
  auto demOf = [&](int v) { int d = 0; for (size_t i = 0; i < A[v].size(); i++) if (pos[A[v][i]] < 0) d += SUBS[v][i]; return d; };
  VI dem(m); for (int i = 0; i < m; i++) dem[i] = demOf(at[i]);
  if (vector<int>(dem.rbegin(), dem.rend()) > dem) { reverse(at.begin(), at.end()); reverse(dem.begin(), dem.end()); posOf(at, pos); }   // larger end demand on the left
  put("n", n); put("s", m); put("r", n - m);
  int e0 = dem[0], e1 = dem[m - 1], imax = 0, isum = 0, iw = 0, W = 0, mx = 0, second = 0;
  for (int i = 0; i < m; i++) { if (dem[i]) W++; if (i && i < m - 1) { imax = max(imax, dem[i]); isum += dem[i]; iw += dem[i] > 0; } if (dem[i] > mx) { second = mx; mx = dem[i]; } else second = max(second, dem[i]); }
  put("e0", e0); put("e1", e1); put("imax", imax); put("isum", isum); put("iw", iw); put("W", W); put("mx", mx); put("mx2", second); put("Q", max(e0, e1) >= mx); put("mxgap", max(e0, e1) - imax);
  int comps = 0, lc = 0, maxc = 0, minc = 1 << 20, ml = 0, depth = 0, allpath = 1, kids0 = 0, kids1 = 0, ikids = 0, maxkids = 0, ileafk = 0, sib = 0;
  for (int i = 0; i < m; i++) { int k = 0, lk = 0; for (size_t j = 0; j < A[at[i]].size(); j++) { int y = A[at[i]][j]; if (pos[y] >= 0) continue; k++; int sz = SUBS[at[i]][j]; if (sz == 1) { lc++; lk++; } maxc = max(maxc, sz); minc = min(minc, sz); }
    comps += k; maxkids = max(maxkids, k); sib = max(sib, lk); if (i == 0) kids0 = k; if (i == m - 1) kids1 = k; if (i && i < m - 1) { ikids += k; ileafk += lk; } }
  for (int v = 0; v < n; v++) if (pos[v] < 0) { ml += A[v].size() == 1; if (A[v].size() > 2) allpath = 0; int d = 1 << 20; for (int u : at) d = min<int>(d, DIST[u][v]); depth = max(depth, d); }
  put("comps", comps); put("leafcomps", lc); put("maxc", maxc); put("minc", minc > n ? 0 : minc); put("mleaf", ml); put("mdeep", n - m - comps); put("depth", depth); put("allpath", allpath); put("kids0", kids0); put("kids1", kids1); put("ikids", ikids); put("maxkids", maxkids); put("sibleaf", sib); put("ileafk", ileafk);
  vector<pair<int,int>> sg; sortedGaps(at, sg); int nsgi = 0, kmin = 99, kmax = 0; for (auto& x : sg) if (x.first > 0 && x.first < m) { nsgi++; kmin = min(kmin, x.second); kmax = max(kmax, x.second); }
  put("nsgi", nsgi); put("kmin", nsgi ? m - 1 - kmin : -1); put("kmax", nsgi ? m - 1 - kmax : -1);
  int P0 = 0, PD = 0, PK = 0, NM = 0, offmax = 0, offsum = 0, mxport = 0, P0i = 0, ports = 0;
  for (int i = 0; i < m; i++) if (dem[i]) { int b = 99; int kk = 0; for (int y : A[at[i]]) kk += pos[y] < 0; for (auto& x : sg) { int o = lam(x.first, i) - (m - x.second); b = min(b, abs(o)); ports += o == 0; } if (b) { P0++; PD += dem[i]; PK += kk; } if (b == 1) NM++; offmax = max(offmax, b); offsum += b; if (!b && dem[i] == mx) mxport = 1; }
  put("P0", P0); put("PD", PD); put("PK", PK); put("ported", W - P0); put("nearm", NM); put("offmax", offmax); put("offsum", offsum); put("mxport", mxport); put("ports", ports);
  vector<Mv> mv; genForward(at, 0, mv); int nT = 0; vector<char> has(n, 0); for (auto& x : mv) { nT += x.nv == 1; for (int t = 0; t < x.nv; t++) for (int y : A[x.v[t]]) if (pos[y] >= 0) has[y] = 1; }
  int W0 = 0, W0D = 0; for (int i = 0; i < m; i++) if (dem[i] && !has[at[i]]) { W0++; W0D += dem[i]; }
  put("nT", nT); put("n2", mv.size() - nT); put("nM", mv.size()); put("W0", W0); put("W0D", W0D);
  vector<pair<int,int>> B; bracketsOf(at, pos, B); vector<pair<int,int>> bl(m, {0, 0}); for (auto& b : B) bl[b.second - b.first] = b;
  int stair = 0; for (int L = m - 1; L >= 1; L--) { if (bl[L].first == 0 || bl[L].second == m - 1) stair++; else break; }
  put("stair", stair); int d0 = 0, d1 = 0; for (auto& b : B) { d0 += b.first == 0; d1 += b.second == m - 1; } put("dS0", d0); put("dS1", d1); put("dT0", A[at[0]].size()); put("dT1", A[at[m - 1]].size());
  put("nb0", dem[1]); put("nb1", dem[m - 2]); put("nbmax", max(dem[1], dem[m - 2])); int pd = 99; for (int i = 0; i < m; i++) if (dem[i] == mx) pd = min(pd, min(i, m - 1 - i)); put("posmx", pd);
  int cov = 0, lo = 0, hi = m; for (auto& b : B) { lo = max(lo, b.first + 1); hi = min(hi, b.second); } cov = lo <= hi; put("alpha", cov);
  int sh = 0; { auto b = bl[1]; sh = dem[b.first] + dem[b.second]; } put("shortdem", sh); put("longdem", e0 + e1);
  int mom = 0; for (int i = 0; i < m; i++) mom += dem[i] * (2 * i - m + 1); put("moment", abs(mom)); int spread = 0; for (int i = 0; i < m; i++) spread += dem[i] * min(i, m - 1 - i); put("inward", spread);
  int cin = 0, cend = 0, cd = 99; for (int c : CENT) { if (pos[c] >= 0) { cin = 1; if (pos[c] == 0 || pos[c] == m - 1) cend = 1; cd = 0; } else for (int u : at) cd = min<int>(cd, DIST[u][c]); } put("centin", cin); put("centend", cend); put("centd", cd);
  int imb = 0; for (int u : at) imb += COL[u] ? 1 : -1; put("imbS", abs(imb)); put("imbT", IMBT); put("imbR", abs((IMBT) - abs(imb)));
  int lS = 0, sat = 0, dSm = 0, fin = 0; for (int i = 0; i < m; i++) { int g = 0; for (int y : A[at[i]]) g += pos[y] >= 0; lS += g == 1; dSm = max(dSm, g); sat += dem[i] == 0; fin += g == 1 && A[at[i]].size() == 1; } put("leafS", lS); put("sat", sat); put("dSmax", dSm); put("tleafin", fin);
  put("dTmax", MAXD); put("diam", DIAM); put("nleaf", NLEAF);
  int alt = 0; for (int i = 0; i + 1 < m; i++) alt += COL[at[i]] != COL[at[i + 1]]; put("alt", alt); put("endcol", COL[at[0]] != COL[at[m - 1]]);
  long wt = 0; for (int i = 0; i < m; i++) if (i & 1) wt += A[at[i]].size(); put("wpar", wt & 1); int od = 0; for (int i = 0; i < m; i++) od += dem[i] & 1; put("odddem", od);
  int inert = 0; for (int i = 0; i < m && !dem[i]; i++) inert++; for (int i = m - 1; i >= 0 && !dem[i]; i--) inert++; put("deadrim", inert); int win = m; for (int i = 0; i < m; i++) if (dem[i]) for (int j = i; j < m; j++) if (dem[j]) win = min(win, m); (void)win;
  // E: the build can be finished by end inserts alone: all demand on one end dot, and from there at most one non-leaf child per dot
  int E = isum == 0 && e1 == 0; if (E) { int u = at[0], par = -1; while (u >= 0) { int nx = -1; for (int y : A[u]) if (y != par && (par >= 0 || pos[y] < 0) && A[y].size() > 1) { if (nx >= 0) { E = 0; break; } nx = y; } if (!E) break; par = u; u = nx; } } put("E", E);
  int smx = max(dem[bl[1].first], dem[bl[1].second]); put("shmax", smx); put("handle", [&]() { if (comps != 1) return 0; int u = -1, p = -1, h = 0; for (int x : at) for (int y : A[x]) if (pos[y] < 0) u = y, p = x; while (true) { h++; if (A[u].size() != 2) return h; int nx = A[u][0] == p ? A[u][1] : A[u][0]; p = u; u = nx; } }());   // forced one-by-one steps
  put("spec", [&]() { int q = 0, w = 0; for (int i = 0; i < m; i++) if (dem[i]) { w++; q += i == 0 || i == m - 1 || (cov && (i == bl[1].first || i == bl[1].second)); } return w == q; }());   // every waiting dot at a special place
  { int dn = 0, db = 0; for (int v = 0; v < n; v++) if (pos[v] < 0) { int d = 1 << 20, w = -1; for (int u : at) if (DIST[u][v] < d) d = DIST[u][v], w = pos[u]; bool sp = w == 0 || w == m - 1 || (cov && (w == bl[1].first || w == bl[1].second)); (sp ? db : dn) = max(sp ? db : dn, d); } put("dburied", dn); put("dspec", db); }   // deepest missing dot below a buried / a special dot
  put("Qs", cov && smx == mx); put("Qany", (cov && smx == mx) || max(e0, e1) == mx); put("shfree", isum + e0 + e1 - sh); put("inner", isum - (cov ? (bl[1].first > 0 ? dem[bl[1].first] : 0) + (bl[1].second < m - 1 ? dem[bl[1].second] : 0) : 0));
}
int main() { ios::sync_with_stdio(false); string ln, last; bool head = false; rng.seed(5);
  while (getline(cin, ln)) { vector<string> p; { stringstream q(ln); string x; while (getline(q, x, '\t')) p.push_back(x); } if (p.size() < 6) continue;
    CLS = string("TNBA").find(p[0]); if (p[5] != last) { setTree(p[5]); last = p[5]; } VI at; { string s = p[3]; for (char& c : s) if (c == ',') c = ' '; stringstream q(s); int v; while (q >> v) at.push_back(v); }
    if (!graceful(at)) { cerr << "NOT GRACEFUL " << ln << "\n"; return 1; }
    compute(at); if (!head) { cout << "cls\tlive"; for (auto& f : F) cout << '\t' << f.first; cout << '\n'; head = true; }
    cout << CLS << '\t' << p[1]; for (auto& f : F) cout << '\t' << f.second; cout << '\n'; } }
