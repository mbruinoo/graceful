import subprocess,sys,os,collections,time
# grow.py ANCHORS PROM d rows... : one round at depth d.  For every ending missed on arrival (nearest target only) and every missing place ask for a block,
# the shortest one that starts at a site with known places; an ending with no block from any site is promised instead
an,pf,d=sys.argv[1],sys.argv[2],int(sys.argv[3]); F=sys.argv[4:]; add=F[-1]
A=[l.split() for l in open(an) if l.strip()]; t0=time.time(); CAP=os.environ.get("CAP"); W=dict(zip("0123456789abcde",[3,4,5,6,5,6,7,7,8,9,3,4,5,2,1]))
def run():
    e=dict(os.environ,PROM=pf,MISS=str(d)); o=subprocess.run(["./tree",str(d),"tr_g"+pf,an]+F,env=e,capture_output=True,text=True).stdout; return o.split("\n",1)[1]
tf="done_"+pf; V=dict((l[2:].strip(),l[0]) for l in open(tf)) if os.path.exists(tf) else {}
def ask(q,L,T):
    q=sorted(q,key=lambda x:hash(x)%997)
    for i in range(0,len(q),40000): 
        ask1(q[i:i+40000],L,T); open(tf,'w').write(''.join(f'{v} {k}\n' for k,v in V.items() if isinstance(k,str)))
def ask1(q,L,T):
    open("ask_"+pf,"w").write("".join(x+"\n" for x in sorted(q)))
    if os.path.exists("v_"+pf): os.remove("v_"+pf)
    x=subprocess.run(["./blocks","0","0","0",str(L),"-",str(T)],capture_output=True,text=True,env=dict(os.environ,DEMAND="ask_"+pf,VERD="v_"+pf)); open(add,"a").write(x.stdout)
    for k in q: V[k]="Y"
    if os.path.exists("v_"+pf):
        for l in open("v_"+pf): V[l[2:].strip()]=l[0]
    print("   ",x.stderr.strip(),round(time.time()-t0),flush=True)
def read():
    M=collections.defaultdict(lambda:collections.defaultdict(list)); fl=set(); U=[]
    for l in open("tr_g"+pf):
        x=l.split()
        if x[1][0]=="C" and not CAP: continue
        if x[0]=="M" and len(x[2])==d: M[x[1],x[2],x[5]][x[3]].append(x[4])
        if x[0]=="F": fl.add((x[1],x[2]))
        if x[0]=="U": U.append(x[1:])
    return M,fl,U
def best(t):
    m=min(map(len,t.values())); return [v for v in t.values() if len(v)==m][0]
def chain(w,h,f,q,L):          # the asks for the word w+f with exit q, shortest first
    h=h.split("/"); return [f"{w[i:]}{f} {q} {' '.join(str(int(c,16)) for c in h[i])}" for i in range(len(w)-(0 if f else 1),-1,-1) if i<len(h) and h[i] not in("-","CAP")]
o=run(); M,fl,U=read(); print(o.strip().replace("open by depth",""),flush=True); J=[]
BIG=int(os.environ.get("BIG","60")); BACK=int(os.environ.get("BACK","2")); skip=0
def jobs(w,h,b):
    c=[chain(w,h,f,-1,0) for f in b]
    return c if len(b)<=BIG else [[x for x in y if len(x.split()[0])<=len(f)+BACK] for y,f in zip(c,b)]      # many endings missing: only blocks that start near the end
for (a,w,h),t in M.items():
    k=[c for c in jobs(w,h,best(t)) if c]; J+=k; skip+=not k
J+=[chain(w,a.split(":")[1],"",-1,0) for a,w in fl]
arr={(a,w) for a,w,h in M}; nj=len(J)
for a,w,h,k,hh in U:
    if len(w)==d and (a,w) not in arr:
        h=set(h); g=[set(b)-h for c,b in A if c!="CAP" and (c=="G" or c==k)]; m=min(map(len,g))
        for s in g:
            if len(s)==m: J+=[chain(w,"/".join(hh.split("/")[:-1]),"",p,0) for p in s]
print("  jobs",nj,len(J)-nj,"left for later",skip,"distinct",len({c[0] for c in J if c}),flush=True)
for L,T in((500,16),(4000,16)):
    for r in range(d+1):
        q=set()
        for c in J:
            if any(V.get(x)=="Y" for x in c): continue
            for x in c:
                if x not in V or (V[x]=="U" and (x,L) not in V): q.add(x); V[x,L]=1; break
        if not q: break
        ask(q,L,T)
open(tf,"w").write("".join(f"{v} {k}\n" for k,v in V.items() if isinstance(k,str)))
o=run(); M,fl,U=read(); new=set()
dead=lambda c: len(c)>0 and all(V.get(x) in("N","U") for x in c)
for a,w in fl:
    if dead(chain(w,a.split(":")[1],"",-1,0)): new.add((a,w))
left=0
for (a,w,h),t in M.items():
    b=best(t); k=[f for f in b if dead(chain(w,h,f,-1,0))]; new|={(a,w+f) for f in k}; left+=len(b)-len(k)
print("  still to ask",left)
if not os.environ.get("NOPROM"): open(pf,"a").write("".join(f"F {a} {w}\n" for a,w in sorted(new)))
print("  promised",len(new),sorted(collections.Counter(len(w) for a,w in new).items()),"largest",max([sum(W[c] for c in w) for a,w in new]+[0]),round(time.time()-t0),flush=True)
