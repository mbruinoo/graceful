import sys
def check(J, M, stems):
    """stems: list of (mid, hub, leaves). centre label 0. Returns None if growth placement else reason."""
    m=J*(M+2)
    if len(stems)!=J: return "stem count"
    labels=[0]; edges=[]  # (parent,child)
    for mid,hub,lv in stems:
        if len(lv)!=M: return "leaf count"
        labels+= [mid,hub]+list(lv)
        edges.append((0,mid,mid,hub)); 
    if sorted(labels)!=list(range(m+1)): return "labels not partition"
    lens=[]
    for mid,hub,lv in stems:
        cm=abs(mid-0); mh=abs(mid-hub); ls=[abs(l-hub) for l in lv]
        lens+=[cm,mh]+ls
        if not (cm>mh): return "centre-mid<=mid-hub"
        if ls and not (mh>max(ls)): return "mid-hub<=leaf"
    if sorted(lens)!=list(range(1,m+1)): return "lengths not 1..m"
    return None

def rng(c,lo,hi,p): return [c+p*t for t in range(lo,hi+1)]
def fam3(M):
    m=3*M+6
    return [(m,2,rng(7,0,M-1,3)),(m-1,4,rng(5,0,M-1,3)),(m-3,3,[1]+rng(6,0,M-2,3))]
def fam6(M):
    return [(6*M+12,5,[1]+rng(9,1,M-1,6)),(6*M+11,7,rng(7,1,M,6)),(6*M+10,8,rng(4,1,M,6)),
            (6*M+9,4,rng(5,1,M,6)),(6*M+8,9,[6]+rng(8,1,M-1,6)),(6*M+6,3,[2]+rng(6,1,M-1,6))]
def fam7(M):
    return [(7*M+14,10,rng(6,1,M,7)),(7*M+13,11,[12]+rng(3,2,M,7)),(7*M+12,7,rng(8,1,M,7)),
            (7*M+11,5,[3]+rng(7,1,M-1,7)),(7*M+10,2,rng(2,1,M,7)),(7*M+9,6,[1]+rng(4,2,M,7)),
            (7*M+7,8,[4]+rng(5,2,M,7))]
def skolem(J,M,seq):
    # seq: list of (i,a,mark)
    stems=[]
    for i,a,mk in seq:
        b=a+i
        if mk==0: hub,first,v=a,b,b
        else: hub,first,v=b,a,b+i
        stems.append((J*M+v,hub,[first]+[v+J*t for t in range(1,M)]))
    return stems
def parse(fn):
    out=[]
    for line in open(fn):
        out.append([tuple(map(int,t.split(':'))) for t in line.split()])
    return out
if __name__=="__main__":
    N=int(sys.argv[1])
    for name,f,J in (("J3",fam3,3),("J6",fam6,6),("J7",fam7,7)):
        bad=[(M,check(J,M,f(M))) for M in range(1,N+1) if check(J,M,f(M))]
        print(name,"M=1..%d"%N,"failures:",bad)
    # J=8, M=1
    s8=[(24,8,[2]),(23,9,[1]),(22,7,[12]),(21,10,[13]),(20,11,[4]),(19,6,[16]),(18,14,[15]),(17,5,[3])]
    print("J8 M=1:",check(8,1,s8))
    for J in (4,5,9,12,13):
        seqs=parse("/tmp/os%d.txt"%J); bad=0
        for sq in seqs:
            for M in list(range(1,13))+[40]:
                r=check(J,M,skolem(J,M,sq))
                if r: bad+=1; print("FAIL",J,M,sq,r)
        print("Skolem J=%d: %d sequences, M in 1..12,40, failures %d"%(J,len(seqs),bad))
    # J=4 as explicit in report
    for M in range(1,30):
        st=[(4*M+8,7,[8]+[8+4*t for t in range(1,M)]),(4*M+7,3,[5+4*t for t in range(M)]),
            (4*M+6,4,[1]+[11+4*t for t in range(0,M-1)]),(4*M+5,2,[6+4*t for t in range(M)])]
        r=check(4,M,st)
        if r: print("J4 explicit fails",M,r); break
    else: print("J4 explicit report stems ok M<30")
    # mutation test: random swaps must break
    import random; random.seed(1); rej=0;tot=0
    for f,J in ((fam6,6),(fam7,7),(fam3,3)):
        for M in range(1,15):
            st=f(M)
            for _ in range(20):
                flat=[(k,j) for k in range(J) for j in range(2+M)]
                (a,b),(c,d)=random.sample(flat,2)
                S=[[s[0],s[1],list(s[2])] for s in st]
                def get(k,j): return S[k][j] if j<2 else S[k][2][j-2]
                def put(k,j,x):
                    if j<2: S[k][j]=x
                    else: S[k][2][j-2]=x
                x,y=get(a,b),get(c,d); put(a,b,y); put(c,d,x)
                if x==y: continue
                tot+=1
                if check(J,M,[(s[0],s[1],s[2]) for s in S]): rej+=1
    print("mutations rejected",rej,"of",tot)
