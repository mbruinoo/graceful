"""Read lines.cpp output; for every branch and every slot its root reaches, the moves admitted by at least one line
with the root there.  Prints the share of (branch, slot) reached by each move and by small sets of moves."""
import sys,itertools,collections
sys.path.insert(0,'.')
from brk import kids
NAMES=["Rleaf","Rroot","R","D","Dleaf","Lroot","Lkid","L","G"]
def read(fn):
    for L in open(fn):
        p=L.split()
        if len(p)<3: continue
        nm=p[0]; f=int(p[1]); slots={}
        for tok in p[2:]:
            if tok.startswith('nodes='): continue
            q=tok.split(':'); t,c,fe=q[:3]
            if int(c)>0: slots[int(t)]=int(fe,16)
        yield nm,f,slots
def stats(fn,label):
    per=collections.Counter(); tot=0; byk=collections.Counter(); none=[]; masks=collections.Counter()
    for nm,f,slots in read(fn):
        k=kids(nm)
        for t,m in slots.items():
            if t> f-1-t: continue          # one of each mirror pair
            tot+=1; byk[k]+=1; masks[(k,m)]+=1
            for i,nmv in enumerate(NAMES):
                if m>>i&1: per[nmv]+=1
            if m==0: none.append((nm,t))
    print('==',label,': (branch, slot) pairs up to mirror:',tot,' by number of children of the root',dict(byk))
    print('   share admitting each move: '+', '.join('%s %.1f%%'%(x,100*per[x]/tot) for x in NAMES))
    print('   admitting no move at all:',len(none), none[:5])
    # covers by sets of moves
    def cover(S):
        b=sum(1<<NAMES.index(x) for x in S); return sum(c for (k,m),c in masks.items() if m&b)
    best=[]
    for r in (1,2,3):
        res=sorted(((cover(S),S) for S in itertools.combinations(NAMES,r)),reverse=True)[:3]
        print('   best %d-move sets:'%r, '; '.join('%s %.2f%%'%('+'.join(S),100*c/tot) for c,S in res))
    for S in (("R","Rleaf","Rroot"),("R","Rleaf","Rroot","D","Dleaf"),("Lroot","Lkid","L"),("D","Dleaf","R","Rleaf","Rroot","Lroot","Lkid","L","G")):
        print('   %s: %.3f%%'%('+'.join(S),100*cover(S)/tot), ' missed %d'%(tot-cover(S)))
    return masks
if __name__=='__main__':
    for fn in sys.argv[1:]: stats(fn,fn)
