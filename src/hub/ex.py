# ex.py: the two worked examples of WRITEUP.md section 2, every slot printed.
from build import *
load('rings1_12.txt')
def show(S,Ed,name):
    o=S[0]+S[1][::-1];n=len(o);pos={u:i for i,u in enumerate(o)}
    print('   slot '+' '.join('%3d'%i for i in range(n)));print('   node '+' '.join('%3s'%name[u] for u in o)+'     throat after slot %d'%(len(S[0])-1))
    L=sorted((abs(pos[a]-pos[b]),name[a]+'-'+name[b]) for a,b in Ed);print('   lengths: '+', '.join('%d %s'%x for x in reversed(L)));return check(o,Ed)
def names(w,h,v0=False):
    r=[];
    for i,c in enumerate(w):
        k='v' if v0 and i==0 else h+str(i if v0 else i+1);r+=[k]+[("v'" if k=='v' else k+"'")]*int(c)
    return r
if __name__=='__main__':
    # 1. a hub with four arms, one after the other
    first,arms='0010',['010','0100','0101'];w=first
    for t0 in range(3):
        f=sum(1 for c in cols(w) if c==0)
        H=Tree(w,f-1-t0)
        if not H.ok: continue
        nm=names(w,'a',True);out=[]
        ok=True
        for h,a in zip('bc',arms[:2]):
            d=H.depth(0);
            if not H.hang(0,a): ok=False;break
            nm+=names(a,h);out.append((h,d[1],[x[:] for x in H.S],list(H.Ed),nm[:]))
        if not ok: continue
        D=H.depth(0)[1];z=H.last(0,arms[2])
        if not z: continue
        T=Tree(w,f-1-t0);print('t0 =',t0);print('first line, v at depth',t0);show(T.S,T.Ed,names(w,'a',True))
        for h,d,S,Ed,m in out: print('arm',h,'goes on at depth',d);print(show(S,Ed,m))
        nm+=names(arms[2],'d');o,Ed=z;print('last arm, v at depth',D);pos={u:i for i,u in enumerate(o)}
        print('   slot '+' '.join('%3d'%i for i in range(len(o))));print('   node '+' '.join('%3s'%nm[u] for u in o))
        print('   lengths: '+', '.join('%d %s'%x for x in sorted(((abs(pos[a]-pos[b]),nm[a]+'-'+nm[b]) for a,b in Ed),reverse=True)),check(o,Ed));break
    # 2. any slot, by one chip
    w='010001010001';t=3;a=Arm(w);nm=names(w,'x')
    D=a.chains(0);l=a.line(0,t);print('word',w,'nodes',nodes(w),'x1 on slot',t,'of',a.L[0]);print(show(l,edges(w,0,None),nm))
    # say which chip was used
    lx=0
    for c in range(1,a.k):
        lx=sum(1 for i,q in enumerate(cols(w[:c])) if q==0);z=lx-1-t
        if 0<=z<4 and D[c][z]:
            for e in sorted(D[c][z]):
                cy=sum(1 for q in cols(w[:c]) if q==(c-1)%2);t2=cy-1-e
                if t2<a.L[c] and a.line(c,t2):
                    A,B=a.chain(0,c,z,e);print('chip',w[:c],'x1 on',z,'last node at depth',e);show([A,B],edges(w[:c],0,None),nm);print('inside out: x1 on',t,'last node at depth',t2);show([A[::-1],B[::-1]],edges(w[:c],0,None),nm);u=a.line(c,t2);print('rest',w[c:],'first node on',t2);show([[p for p in u[0]],[p for p in u[1]]],[(p,q) for p,q in edges(w,0,None) if p>=a.off[c]],nm);raise SystemExit
