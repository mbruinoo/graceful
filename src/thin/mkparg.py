# mkparg.py: makes parg.cpp from ../bigpar/par.cpp. Changes: a leaf counts as off when the rest is graceful (no buildability); the leaves of v are asked for as well; classes up to symmetry (ORB) always on
s=open('../bigpar/par.cpp').read()
def r(a,b,k=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r('for (int i = 0; i < n; i++) if (i != v) for (int y : CH[i]) if (ISL[y]) ks.insert(OW[i]);','for (int i = 0; i < n; i++) for (int y : CH[i]) if (ISL[y]) ks.insert(OW[i]);')
r('if (w != v && def[w] < 999 && def[w] > 0)','if (def[w] < 999 && def[w] > 0)')
r('for (int x : lf) if (P[(int)L.s[x]] != v) by[','for (int x : lf) by[')
r('if (buildable(r, c.down)) { c.y = L.s[x]; c.z = -1; ok = true; }','{ c.y = L.s[x]; c.z = -1; ok = true; }')
r('if (buildable(r, c.down)) { c.y = L.s[x]; c.z = L.s[z]; ok = true; }','{ c.y = L.s[x]; c.z = L.s[z]; ok = true; }')
r('EV("ORB", 0) > 0','true')
r('for (int t = 0; t < 20 && !buildable(bestL, dn, 20000); t++); ','dn.clear(); ')
# START: a graceful start line may follow the tree, after '|' (dots by slot); no line has to be buildable any more
r('bool buildable(const Line& L0, vector<pair<int,int>>& down, int nodes = 3000) {','bool buildable(const Line& L0, vector<pair<int,int>>& down, int nodes = 3000) { down.clear(); return true;')
r('double cap; int id;','double cap; int id; vector<int> START;')
r('if (EV("BB", 1) > 0) { if (!build(cur)) continue; }','if (START.size()) { cur.m = n; for (int i = 0; i < n; i++) cur.s[i] = START[i]; } else if (!build(cur)) continue;')
r('while (getline(cin, l)) if (!l.empty()) in.push_back(l);','vector<vector<int>> SL; while (getline(cin, l)) if (!l.empty()) { size_t b = l.find("|"); vector<int> z; if (b != string::npos) { stringstream q(l.substr(b + 1)); int x; while (q >> x) z.push_back(x); l = l.substr(0, b); } in.push_back(l); SL.push_back(z); }')
r('J->id = i;','J->id = i; J->START = SL[i];')
open('parg.cpp','w').write('// parg.cpp: made by mkparg.py from ../bigpar/par.cpp; searches a line for P(T, v): every leaf class comes off, the rest graceful\n'+s)
