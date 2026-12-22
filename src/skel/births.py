# births.py S KMAX [J] [CAP] : skeletons with S+1 inner nodes against the stored lines with S (src/ready/cert).  For every pair (bigger skeleton, end node x taken off) and every stored line below
# in which the parent of x has a leaf to spare: least number of arcs re-placed so that the leaf becomes x with J leaves, line ready at p.
import sys,re,subprocess,time; sys.path[:0]=['src/ready']; from skel import tree,canon,skeletons; from collections import Counter,defaultdict
def code(K,p,a,u=0):   # canonical text with leaf numbers; children sorted by skeleton text first, as in skel.canon, ties by numbers
    k=sorted((canon(K,p,w),code(K,p,a,w)) for w in K[u]); return ('[' if u==p else '(')+str(a[u])+''.join(t for _,t in k)+(']' if u==p else ')')
def below(K,p,x):   # skeleton without end node x : canonical text, and the map to it is found by numbering
    L=[[w for w in c if w!=x] for c in K]; return canon(L,p)
def nums(c): return list(map(int,re.findall(r'\d+',c)))
def ups(low,big=None):
    """all ways to grow an end node on a node u of skeleton low: list of (u, bigger skeleton)"""
    K,p=tree(low); return [(u,(lambda M:canon(M,p))([list(c)+([len(K)] if i==u else []) for i,c in enumerate(K)]+[[]])) for u in range(len(K))]
def task(line,u,J):
    """line of T below -> text for near, or None"""
    c=line.split(' |')[0]; K,p=tree(re.sub(r'\d','',c)); a=nums(c); ky=av=0
    if u==0:
        d=len(K[0])+a[0]; need=max(1,0); av=1 if a[0]==0 else 0; a[0]+=av-1     # one leaf of v becomes x
    elif u==p:
        ky=1   # T itself: p has y as a leaf; that leaf's number goes to x, so p's own number stays
        if a[p]>=1 and len(K[p])==0: a[p]-=1; ky=0
    else:
        if a[u]==0: return None
        a[u]-=1
    M=[list(q)+([len(K)] if i==u else []) for i,q in enumerate(K)]+[[]]; return f'{J} {ky} {av} {code(M,p,a+[J])} ; {line}'
if __name__=='__main__':
    s=int(sys.argv[1]);KM=int(sys.argv[2]);J=int(sys.argv[3]) if len(sys.argv)>3 else 1;CAP=sys.argv[4] if len(sys.argv)>4 else '20000000'; T0=time.time()
    low=[' |'.join(l.rstrip('\n').split(' |')[:2]) for l in open(f'src/ready/cert/s{s}.txt') if '|' in l]
    if s==5: low+=[(lambda f:f[0]+' |'+f[1])(l.split(' |')) for g in ('tri','tri_other') for l in open(f'src/ready/cert/{g}.txt') if ' |' in l]
    T=[];key=[]
    for l in low:
        k=re.sub(r'\d','',l.split(' |')[0])
        for u,b in ups(k):
            t=task(l,u,J)
            if t: T.append(t); key.append((b,k,u))
    o=subprocess.run(['src/skel/out/near',str(KM),'1',CAP],input='\n'.join(T)+'\n',capture_output=True,text=True).stdout.splitlines(); r=[l.split() for l in o if l[0]!='=']; assert len(r)==len(T)
    best=defaultdict(lambda:9); C=Counter()
    for q,w in zip(key,r): assert w[1] in '01234589' and len(w)==3,w; k=int(w[1]); best[q]=min(best[q],k); C[k]+=1
    big={}
    for (b,k,u),m in best.items(): big[b]=min(big.get(b,9),m)
    allb=set(skeletons(s+1)); print(f'below {s} nodes, J={J}: lines x places {len(T)}: least k', dict(sorted(C.items())),'| pairs',len(best),dict(sorted(Counter(best.values()).items())),'| bigger skeletons',len(allb),'best',dict(sorted(Counter(big.values()).items())),'no place',sorted(allb-set(big)),'%.0f s'%(time.time()-T0))
    print('   worst pairs',[q for q,m in best.items() if m==max(best.values())][:6])
