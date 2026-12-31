from lem10 import *
def window(S):
    a={img(m,dg,False) for m in S for dg in DIG}
    b={img(m,dg,False) for m in a for dg in DIG}
    return {img(m,dg,True) for m in b for dg in DIG}
def antichain(S):
    mins=[]
    for m in sorted(S,key=lambda x:(bin(x).count('1'),x)):
        if not any(x&m==x for x in mins): mins.append(m)
    return mins
S={1<<ZERO}; allb=set()
for n in range(1,9):
    S=window(S); new=len(S-allb); allb|=S
    A=antichain(S)
    print("window",n,"sets",len(S),"new",new,"minimal here",len(A),"cumulative minimal",len(antichain(allb)), "sizes",sorted(bin(x).count('1') for x in A)[:5])
