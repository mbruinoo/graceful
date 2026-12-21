# mkp.py: makes big32p.h and famp.cpp from ../bigpar: class A plus, with PM=1, the path move (two consecutive dots of a path at once)
s=open('../bigpar/big32.h').read()
a="if (p0 < 0 || p0 >= M || p1 < 0 || p1 >= M || p0 == s1 || p1 == s0) continue;"
assert a in s
s=s.replace(a,"if (p0 < 0 || p0 >= M || p1 < 0 || p1 >= M || (p0 == s1 && p1 == s0) || (!PM && (p0 == s1 || p1 == s0))) continue;")
s=s.replace("// all class-A moves","static const bool PM = getenv(\"PM\") != 0;\n// all class-A moves",1)
open('big32p.h','w').write(s)
f=open('../bigpar/fam32.cpp').read().replace('big32.h','big32p.h')
b="        set<u64> A, O;"
assert b in f
f=f.replace(b,"        if (PM) for (int y : lf) if (!g[y] && X.AD[y][0]) { int q = X.AD[y][0]; if (X.AD[q].size() == 2 && !cut(x, n, 1 << y, 1, z) && cut(x, n, 1 << y | 1 << q, 2, z) && LV[n - 2].count(z)) g[y] = 1; }\n"+b,1)
open('famp.cpp','w').write(f)
