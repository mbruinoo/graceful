# cap.py CAPFILE MAXL > lines : the cap rule. Inner line (x1 on slot 0, a centre z on slot 1) -> line with a new first spine node (no leaves, arm of 1 leaf) in front.
import sys
from conelib import *
def cap(line,extra=1):
    A,B=[z.split() for z in line.split('/')];up=lambda t:t[0]+str(int(t[1:])+1);A=[up(t) for t in A];B=[up(t) for t in B]
    z=A[1];w=('k' if z[0]=='x' else 'l')+z[1:]
    # inner near side = A (its outermost slot first). far side B: from the gap outwards. New first node x1 lies on the far side.
    return ' '.join(['x1']+['k2']*extra+[w,'l1']+B[::-1])+' / '+' '.join(A[::-1]+['y1'])
if __name__=='__main__':
    mx=int(sys.argv[2]);seen=set()
    for l in open(sys.argv[1]):
        if not l.startswith('C '):continue
        line=l.split('|')[3].strip();c=cap(line);tok,na=parse(c);assert graceful(tok,na),c
        W=word(tok)
        if max(W[1::2])>mx or min(W[1::2])<0:continue
        for e in (0,1):
            c=cap(line,e);o=show(c,tuple(W[1::2]))
            if o not in seen:seen.add(o);print(o)
