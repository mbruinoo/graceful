import sys
def parts(n,mx):
    if n==0: yield []; return
    for i in range(min(n,mx),0,-1):
        for r in parts(n-i,i): yield [i]+r
def spider(legs):
    par=[]; c=1
    for L in legs:
        prev=0
        for i in range(L): par.append(prev); prev=c; c+=1
    return par
def dspider(a,b,legs):  # two centres
    pass
n=int(sys.argv[1])
for p in parts(n-1,n-1):
    if len(p)>2 or len(p)==1: print(' '.join(map(str,spider(p))))
