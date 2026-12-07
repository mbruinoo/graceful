import math, itertools, sympy as sp
# algebra
H,E,O=sp.symbols('H E O')
k=E+O; N=2*H+E+k
g=lambda r: 0
S=4*H*(H+1)/2+3*(E*H+E*(E+1)/2)+O*(H+E)+O*(O+1)/2
F=N*(N+1)/2-S
print(sp.simplify(2*F-((k-1)*(N-k)+E*O)))
# counterexample
legs=[(16,5,10),(14,4,11),(17,8),(15,7),(13,9),(12,6)]
labs=[x for l in legs for x in l]; lens=[abs(a-b) for l in legs for a,b in zip((0,)+l,l)]
print(sorted(labs)==list(range(4,18)),sorted(lens)==list(range(4,18)))
# min k from integer form, legs>=2: Nk=E+2O minimal best
for m in range(1,41):
    best=None
    for k in range(1,200):
        ok=False
        for Ee in range(0,k+1):
            Oo=k-Ee; Nk=Ee+2*Oo
            if Nk==0: continue
            # any Nk' >= Nk allowed; RHS minimized slack at Nk'=Nk ; check feasibility for Nk
            if 2*m*Nk<=(k-1)*Nk+Ee*Oo: ok=True
        if ok: best=k;break
    c=math.ceil((2+2**.5)*(2*m+1)/4-1e-12)
    if best!=c: print("mismatch",m,best,c)
print("done")
