"""Section 4: T' = v with a leaf s, h with A leaves, p with one leaf. Every graceful line of T' with v on 0; steps judged by the definition of section 3, any gap."""
from base import *
from equiv import gaps
import sys
from multiprocessing import Pool
def alllines(A):
    n=5+A; N=n-1                     # nodes v,h,p, s, leaf of p, A leaves of h
    for h in range(1,n):
        for p in range(1,n):
            if h==p: continue
            used={0,h,p}; L={h,p}
            hd=abs(h-p)
            def rec(d,used,own,ch,cp,cs):
                while d in (h,p): d-=1
                if d==0: yield dict(own); return
                for u,X,c in (('v',0,cs),('h',h,ch),('p',p,cp)):
                    if not c: continue
                    for q in ((X+d,) if X==0 else (X-d,X+d)):
                        if 0<=q<n and q not in used:
                            own[q]=u; yield from rec(d-1,used|{q},own,ch-(u=='h'),cp-(u=='p'),cs-(u=='v')); del own[q]
            for own in rec(N,used,{},A,1,1):
                pos={'v':0,'h':h,'p':p}; E=[('v','h'),('v','p')]
                for q,u in own.items(): pos['L',q]=q; E.append((u,('L',q)))
                yield pos,E,own
def job(A):
    lines=ready=one=pair=common=0
    for pos,E,own in alllines(A):
        lines+=1; assert is_line(pos,E); G=[g for g in gaps(pos,E,"p") if g[0]>0]          # y never left of slot 0: v stays on 0
        if not G: continue
        ready+=1; H=[('L',q) for q,u in own.items() if u=='h']
        for z in H:
            q,F=remove(pos,E,{z})
            if is_line(q,F) and any(g[0]>0 for g in gaps(q,F,"p")): one+=1
        for g,a,b in G: common+=sum(clean(a,b,{z}) for z in H)
        for D in itertools.combinations(H,2):
            q,F=remove(pos,E,set(D))
            if is_line(q,F) and any(g[0]>0 for g in gaps(q,F,"p")): pair+=1; break
    return A,lines,ready,one,common,pair
if __name__=='__main__':
    with Pool(4) as po:
        for A,l,r,o,c,pr in po.imap(job,range(1,int(sys.argv[1])+1)): print(f'A={A}: lines {l}, ready at p {r}, (line, leaf of h) steps to a ready line {o}, with y too {c}, lines with a pair step {pr}')
    # the two lines by hand, doubled
    for A,pos,H,D in ((2,{'v':0,'s':2,'h':6,'p':7,'l':3,'y':4},(1,5),None),(3,{'v':0,'s':7,'h':8,'p':1,'l':4,'y':5},(2,3,6),None)):
        pos=dict(pos); E=[('v','s'),('v','h'),('v','p'),('p','l'),('p','y')]
        for q in H: pos['z',q]=q; E.append(('h',('z',q)))
        assert is_line(pos,E) and clean(pos,E,{'y'}); S=[D for D in itertools.combinations([('z',q) for q in H],2) if clean(pos,E,set(D))]
        print('A =',A,'clean pairs of h:',[tuple(x[1] for x in D) for D in S]); D=S[0]
        for t in range(60):
            pos,E=double(pos,E,set(D),t); assert is_line(pos,E) and pos['v']==0 and clean(pos,E,{'y'}) and clean(pos,E,set(D))
        print('   60 doublings right, nodes',len(pos))
