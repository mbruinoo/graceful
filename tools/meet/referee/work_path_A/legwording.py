# Is "another leg" right in Corollary 2? Look for a chain of single inserts of a spider in which a buried leg tip grows and the
# very next move is at the other, inner tip of the same leg (the centre is not placed yet).
from collections import deque
def ins(B,g,v):
    C=[(a+(a>=g),b+(b>=g)) for a,b in B]; w=v+(v>=g); return C+[(min(w,g),max(w,g))]
def ok(B): return sorted(b-a for a,b in B)==list(range(1,len(B)+1))
def fits(B,v): return [g for g in range(len(B)+2) if ok(ins(B,g,v))]
def special(B,v):
    if v in(0,len(B)): return True
    a=[x for x,y in B if y-x==1][0]
    return v in(a,a+1) and all(x<=a<y for x,y in B)
def mv(s,g): return s+(s>=g)
q=deque([([(0,1)],0,1,[])]); seen=set(); found=False
while q and not found:
    B,x,y,h=q.popleft()                      # a path line with tips x, y
    if len(B)>13: break
    for x,y in((x,y),(y,x)):
        for g in fits(B,x):
            C=ins(B,g,x); y1=mv(y,g); k=(tuple(sorted(C)),g)
            if k not in seen: seen.add(k); q.append((C,g,y1,h+[C]))
            if special(B,x): continue
            for g2 in fits(C,y1):            # next move: the other tip, new tip z
                D=ins(C,g2,y1)
                for g3 in fits(D,g2):        # z becomes the centre: two leaves on it
                    E=ins(D,g3,g2)
                    for g4 in fits(E,mv(g2,g3)):
                        if not found:
                            found=True; print('buried tip on slot',x,'of',sorted(B)); print('it grows:',sorted(C)); print('other tip grows:',sorted(D)); print('spider, legs 1, 1 and',len(D),':',sorted(ins(E,g4,mv(g2,g3)))); print('chain before:',[sorted(t) for t in h])
print('found' if found else 'none; path lines seen %d'%len(seen))
