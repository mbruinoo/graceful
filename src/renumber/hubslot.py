# family G_b: v with b leaves and w; w with one leaf l and c; c with b leaves. Which slots does c take in w-ready and in l-ready lines?
# reads the output of SHOW=1 famj
import sys,subprocess,re,os
B=lambda k,*s:"("+"".join(s)+"()"*k+")"
def run(b,extra=0):
    t=B(b+extra,B(1,B(b))); o=subprocess.run(["out/famj",t],capture_output=True,text=True,env={**os.environ,"SHOW":"1"}).stdout.split("\n")
    P={};S={}
    for l in o:
        m=re.match(r"   (p\d+) = (.*)",l)
        if m: 
            q=m[2]; k=q.index("[") ; 
            if "[]" in q:
                # leaf: siblings decide
                i=q.index("[]"); d=0; 
                P[m[1]]={True:"l"}.get(q.endswith("[])"+"()"*(b+extra)+")"),"leaf")
            else: P[m[1]]="w" if "("+"()"*b+")" in q else "c"
        elif " serves" in l and l.startswith("   "):
            br,sv=l.split(" serves"); E=[tuple(map(int,x.split("-"))) for x in br.split()]
            deg={}
            for a,c in E: deg.setdefault(a,[]).append(c);deg.setdefault(c,[]).append(a)
            c=[x for x in deg if x and len(deg[x])==b+1][0]; w=[x for x in deg if x and x!=c and len(deg[x])==3][0]
            leaf=[x for x in deg[w] if x not in(0,c)][0]
            for p in sv.split(): S.setdefault(P[p],set()).add((c,w,leaf))
    return S
for b in range(4,int(sys.argv[1])+1):
    S=run(b);N=2*b+3
    print("b",b,"N",N,"| w-ready c:",sorted({x[0] for x in S["w"]}),"| l-ready c:",sorted({x[0] for x in S["l"]}),"| (c,w,l) w:",sorted(S["w"]),"l:",sorted(S["l"]))
