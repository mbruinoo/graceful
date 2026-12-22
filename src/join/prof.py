# prof.py NMAX : what gluing a branch into a throat covers, with v kept on slot 0.  Reads out/aN (alpha.cpp).
# T = H + branch B hung on q.  Covered when some depth of q in a throat line of H with v on 0 equals the number of slots behind b in a throat line of B; T then has a throat line too.
import sys; from collections import defaultdict
sys.path.insert(0,'../w3'); from plant import trees,parse
NM=int(sys.argv[1]) if __name__=="__main__" else 0; H={};B={}
for n in range(2,NM+1):
    for l in open('out/a%d'%n):
        k,c,m=l.split(); (H if k=='H' else B)[c]=int(m)
B['()']=1; H['[]']=1; B1=B
def code(ch,u,q,cut=None): return ('[' if u==q else '(')+''.join(sorted(code(ch,w,q,cut) for w in ch[u] if w!=cut))+(']' if u==q else ')')
def run(n,sel):
    c=[0]*4; miss=None
    for t in trees(n):
        ch=parse(t); m=n; par=[-1]*m
        for u in range(m):
            for w in ch[u]: par[w]=u
        if len(ch[0])<3 or t=='('+'()'*(n-1)+')': continue
        lo=all(len(ch[par[y]])==1 for y in range(1,m) if not ch[y] and par[y])
        if sel=='legs' and not lo: continue
        c[0]+=1; root=code(ch,0,0)
        thr=root in H
        c[1]+=thr
        g=gl=False
        for b in range(1,m):
            h=H.get(code(ch,0,par[b],b),0)
            if not h: continue
            bm=B.get(code(ch,b,-1),0)
            if h&bm:
                g=True; x=b
                while len(ch[x])==1: x=ch[x][0]
                if not ch[x]: gl=True
        c[2]+=g; c[3]+=gl
        if not thr and miss is None: miss=t
    return c,miss
if __name__=="__main__":
  for sel in ('all','legs'):
      for n in range(6,NM+1):
        c,miss=run(n,sel); print(sel,n,'trees %d  throat line with v on 0: %d (%.0f%%)  glued from two pieces: %d (%.0f%%)  the piece a leg: %d (%.0f%%)'%(c[0],c[1],100*c[1]/c[0],c[2],100*c[2]/c[0],c[3],100*c[3]/c[0]),'first without',miss)
