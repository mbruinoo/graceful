"""python3 -I grow.py DIR ALPHABET ROUNDS : rows for one letter set, only those that refused words ask for.  DIR holds walk,
fix, ask, whole (build.sh) and rows.txt (the frozen rows).  New rows go to DIR/g_ALPHABET.rows.  Each round: walk; for every
refused word, ask for a block on EVERY suffix from each place the prefix before it reaches (any place at the far end); for
words still refused, a labelling of the whole tree from either end."""
import subprocess as sp, sys, os, time
here=os.path.dirname(os.path.abspath(__file__)); D,A,R=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.chdir(D)
G=f"g_{A}.rows"; open(G,"a").close()
def sh(cmd, inp=None, out=None, env=None, timeout=900):
    e=dict(os.environ, **(env or {}))
    with open(out or os.devnull,"w") as o:
        try: return sp.run(cmd, stdin=open(inp) if inp else None, stdout=o, stderr=sp.PIPE, env=e, timeout=timeout, text=True).stderr
        except sp.TimeoutExpired: return "TIMEOUT"
def lines(f): return open(f).read().split("\n")[:-1] if os.path.exists(f) else []
rev=lambda w: w[:-1][::-1]+"e"
asked=set()
def add(f):
    with open(G,"a") as o: o.write(open(f).read())
def left(words):
    open("todo.txt","w").write("".join(x+"\n" for x in words)); open("still.txt","w").close()
    sh(["./fix","todo.txt","rows.txt",G]); return lines("still.txt")
for r in range(1,R+1):
    t=time.time()
    sh(["./walk",A,"rows.txt",G],out="walk.txt",env={"REF":"ref.txt","CAP":"9000000","MAXREF":"100000"},timeout=1500)
    w=(lines("walk.txt") or ["(walk stopped on time)"])[-1]; ref=sorted(set(lines("ref.txt")),key=lambda x:(len(x),x))
    print("round",r,w,"| distinct refused",len(ref),flush=True)
    if not ref: break
    todo=ref
    open("todo.txt","w").write("".join(x+"\n" for x in todo))
    M=[]
    for k in range(2,25):
        sh(["./fix","todo.txt","rows.txt",G],out="ask.txt",env={"ASK":str(k)})
        a=[l for l in lines("ask.txt") if not l.endswith(" T") and l not in asked]; asked.update(a); M+=a
    open("a2.txt","w").write("".join(x+"\n" for x in M[:200000]))
    sh(["./ask"],inp="a2.txt",out="ask.rows",env={"TRIES":"20"},timeout=900); add("ask.rows")
    todo=left(todo); print("  blocks: asked",len(M),"found",len(lines("ask.rows")),"| still refused",len(todo),flush=True)
    hard=todo
    for flip,tries in ((False,2000),(True,2000),(False,100000),(True,100000)):
        if not hard: break
        open("h.txt","w").write("".join((rev(x) if flip else x)+"\n" for x in hard))
        err=sh(["./whole"],inp="h.txt",out="w.rows",env={"TRIES":str(tries)},timeout=900)
        for l in err.split("\n"):
            if l.startswith("none"): print("  NO ALPHA-LABELLING:",l,flush=True); open("none.txt","a").write(l+"\n")
        if flip: sh(["python3","-I",here+"/../auto/flip.py"],inp="w.rows",out="wf.rows"); os.replace("wf.rows","w.rows")
        add("w.rows"); hard=left(hard)
    if hard: print("  words with no row found:",len(hard),hard[:5],flush=True)
    print("  rows now",sum(1 for _ in open(G)),"seconds",int(time.time()-t),flush=True)
