from common import *
import glob, re, collections
def moves(bl, trivial):
    mv=[]
    for (x1,x2,x3) in bl:
        if trivial: mv.append((x1,0,x1))          # x1 = 0 + L1  (big, small, L)
        mv.append((max(x1,x2),min(x1,x2),abs(x1-x2)))
        mv.append((max(x2,x3),min(x2,x3),abs(x2-x3)))
    return mv
def is_split(bl,T,trivial=False):
    for big,sm,L in moves(bl,trivial):
        if (sm>T)+(L>T) != (big>T): return False
    return True
def splits(bl,m,trivial=False):
    k=len(bl); return [T for T in range(m,m+3*k+1) if is_split(bl,T,trivial)]
if __name__=='__main__':
    for fn in sorted(glob.glob('/tmp/claude-0/zz/b_*.txt')):
        mm=re.match(r'.*b_(\d+)_(\d+)\.txt',fn); m=int(mm.group(1)); k=int(mm.group(2))
        bl=read_blocks(fn)
        if not bl: continue
        c=collections.Counter(); bad=0; diff=0
        for b in bl:
            s=splits(b,m); s2=splits(b,m,True)
            if s!=s2: diff+=1
            for T in s:
                c[T]+=1
                if not (2*k<=3*(T-m)): bad+=1
        print(f'm={m} k={k} blocks={len(bl)} splits by T: {dict(sorted(c.items()))}  bound violations={bad} trivial-move-changes={diff}')
