# For P_L: which labels r on the HIGH side can be an end of an alpha-labelling whose low side is {0..h-1}, h=floor(L/2)?
# (alpha: every edge joins a label < h to a label >= h.)  Also: is the other end allowed anywhere?
import sys
def run(L):
    h=L//2; res=set()
    def rec(p,used,ds):
        if len(p)==L: res.add(p[0]); return
        for v in range(L):
            if v in used: continue
            if (v<h)==(p[-1]<h): continue
            d=abs(v-p[-1])
            if d not in ds: rec(p+[v],used|{v},ds|{d})
    for s in range(h,L): 
        if s not in res: rec([s],{s},set())
    return sorted(set(range(h,L))-res)
for L in range(1,int(sys.argv[1])+1): print(L,'h=%d'%(L//2),'high ends missing:',run(L))
