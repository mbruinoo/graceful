"""python3 -I loop.py DIR ROUNDS : add rows until every word over all 15 letters is accepted.  DIR holds the programs walk,
fix, ast, ask, whole (build.sh) and start.rows (files of rows, one per line in DIR/files.txt); new rows go to DIR/rNN.rows,
added to files.txt.  Each round: walk; first stretches ("T" rows) on every short prefix of each refused word and of its
reverse, places 0..6; for what is still refused, a middle block on its shortest suffix that will do (as ../auto/loop.sh), then
the whole tree from either end."""
import subprocess as sp, sys, os, time
here=os.path.dirname(os.path.abspath(__file__)); D=sys.argv[1]; R=int(sys.argv[2]); os.chdir(D)
def files(): return [l for l in open("files.txt").read().split()]
def sh(cmd, inp=None, out=None, env=None, timeout=900):
    e=dict(os.environ, **(env or {}))
    with open(out or os.devnull,"w") as o:
        try: return sp.run(cmd, stdin=open(inp) if inp else None, stdout=o, stderr=sp.PIPE, env=e, timeout=timeout, text=True).stderr
        except sp.TimeoutExpired: return "TIMEOUT"
def lines(f): return open(f).read().split("\n")[:-1] if os.path.exists(f) else []
rev=lambda w: w[:-1][::-1]+"e"
asked=set()
if os.path.exists("asked.txt"): asked=set(lines("asked.txt"))
start=int(os.environ.get("FROM","1"))
found=set()                                   # (word, place) with a first stretch already
for fn in files():
    with open(fn) as f:
        for l in f:
            if l[0]=="T": a=l.split(None,4); found.add((a[2],a[3]))
askedb=set(lines("askedb.txt")); askedm=set(lines("askedm.txt"))
for r in range(start,start+R):
    t=time.time()
    sh(["./walk","0123456789abcde"]+files(), out="walk.txt", env={"REF":"ref.txt","CAP":"30000000","MAXREF":"200000"})
    ref=sorted(set(lines("ref.txt"))); w=open("walk.txt").read().strip()
    print("round",r,w,"| distinct refused",len(ref),flush=True)
    if not ref: break
    both=ref+[rev(x) for x in ref]; L=min(6+r//2,11)
    from collections import Counter
    C=Counter(x[:k] for x in both for k in range(L+1,30) if len(x)>k)          # long first stretches that many words share
    P=sorted({x[:k] for x in both for k in range(2,L+1) if len(x)>k}|{p for p,c in C.items() if c>=int(os.environ.get("SHARE","8"))},key=lambda p:(len(p),p))
    A=[f"{p} {q}" for p in P for q in range(7) if f"{p} {q}" not in asked]
    if len(A)>400000: A=A[:400000]
    asked.update(A); open("asks.txt","w").write("".join(a+"\n" for a in A)); open("asked.txt","a").write("".join(a+"\n" for a in A))
    new=f"r{r:02d}.rows"; e1=sh(["./ast"],inp="asks.txt",out="s.rows",env={"TRIES":"100"},timeout=1800)
    open(new,"w").write(open("s.rows").read())
    print("  starts:",e1.strip(),flush=True)
    # the same, searched from the far end (stronger), for the prefixes most refused words share
    B=[f"{p} {q}" for p in sorted((x for x in P if len(x)>3),key=lambda p:(-C.get(p,0),len(p),p)) for q in range(7) if (p,str(q)) not in found]
    found.update((a.split()[2],a.split()[3]) for a in lines("s.rows"))
    B=[a for a in B if a not in askedb and tuple(a.split()) not in found][:int(os.environ.get("BCAP","8000"))]
    askedb.update(B); open("askedb.txt","a").write("".join(a+"\n" for a in B)); open("basks.txt","w").write("".join(a+"\n" for a in B))
    e2=sh(["./astb"],inp="basks.txt",out="sb.rows",env={"TRIES":"300"},timeout=900); open(new,"a").write(open("sb.rows").read())
    sh(["python3","-I",here+"/toT.py",new],out="t.rows"); found.update((a.split()[2],a.split()[3]) for a in lines("t.rows"))
    print("  starts from the far end:",e2.strip(),flush=True)
    def convert():
        sh(["python3","-I",here+"/toB.py"],inp=new,out="b.rows"); sh(["python3","-I",here+"/toT.py",new],out="t.rows")
        open("conv.rows","w").write(open("b.rows").read()+open("t.rows").read())
    def left(words):
        open("todo.txt","w").write("".join(x+"\n" for x in words)); open("still.txt","w").close()
        sh(["./fix","todo.txt"]+files()+[new,"conv.rows"]); return lines("still.txt")
    # the shared inner parts: every arrival place 0..6, most frequent first
    sh(["./mid",os.environ.get("TOP","400000"),"ref.txt"]+files(),out="mid.txt")
    M=[]
    for l in lines("mid.txt"):
        M+=[f"{l} {q}" for q in range(7) if f"{l} {q}" not in askedm]
        if len(M)>=int(os.environ.get("MCAP","150000")): break
    askedm.update(M); open("askedm.txt","a").write("".join(a+"\n" for a in M)); open("masks.txt","w").write("".join(a+"\n" for a in M))
    e3=sh(["./ask"],inp="masks.txt",out="m.rows",env={"TRIES":"20"},timeout=1200); open(new,"a").write(open("m.rows").read())
    print("  shared inner parts: asked",len(M),"found",len(lines("m.rows")),flush=True)
    convert(); todo=left(ref); print("  still refused after starts:",len(todo),flush=True)
    for k in range(3,25,2):
        if not todo: break
        open("todo.txt","w").write("".join(x+"\n" for x in todo))
        sh(["./fix","todo.txt"]+files()+[new,"conv.rows"],out="ask.txt",env={"ASK":str(k)})
        a=[l for l in lines("ask.txt") if not l.endswith(" T") and l not in asked]
        if not a: continue
        asked.update(a); open("asked.txt","a").write("".join(x+"\n" for x in a)); open("a2.txt","w").write("".join(x+"\n" for x in a[:300000]))
        sh(["./ask"],inp="a2.txt",out="ask.rows",env={"TRIES":"20"},timeout=600)
        open(new,"a").write(open("ask.rows").read()); convert(); todo=left(todo)
    print("  still refused after middle blocks:",len(todo),flush=True)
    if todo:
        hard=todo
        for attempt,(words,flip) in enumerate([(hard,False),(None,True),(None,False)]):
            if words is None: words=[rev(x) for x in hard] if flip else hard
            open("h.txt","w").write("".join(x+"\n" for x in words))
            err=sh(["./whole"],inp="h.txt",out="w.rows",env={"TRIES":"100000" if attempt==2 else "2000"},timeout=900)
            for l in err.split("\n"):
                if l.startswith("none"): print("  NO ALPHA-LABELLING:",l,flush=True); open("none.txt","a").write(l+"\n")
            if flip: sh(["python3","-I",here+"/../auto/flip.py"],inp="w.rows",out="wf.rows"); os.replace("wf.rows","w.rows")
            open(new,"a").write(open("w.rows").read()); convert(); hard=left(hard)
            if not hard: break
        print("  words with no row found:",len(hard),hard[:5],flush=True)
    convert(); open(f"c{r:02d}.rows","w").write(open("conv.rows").read())
    open("files.txt","a").write(f"{new}\nc{r:02d}.rows\n")
    print("  rows added",sum(1 for _ in open(new)),"derived",sum(1 for _ in open(f'c{r:02d}.rows')),"seconds",int(time.time()-t),flush=True)
