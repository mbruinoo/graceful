"""python3 -I kinds.py DIR: the listed kinds of DEG4.md section 6, and long bare stretches: which pairs (p,q) in 0..5 have a single block?
Runs ./blocks in DEMAND mode (complete search, 8 restarts); found rows go to DIR/kinds.rows."""
import sys, subprocess, os
D=sys.argv[1]
W=[("bare e^k",["e"*k for k in range(4,21,2)]+["e"*k for k in (5,9,15,19)]),
   ("0^k",["0"*k for k in range(1,7)]),("(e4)^k",["e4"*k for k in (1,2,3,4)]),("(d7)^k",["d7"*k for k in (1,2,3)]),
   ("b^k",["b"*k for k in range(1,8)]),("(ea)^k",["ea"*k for k in range(1,7)])]
open(D+"/k.ask","w").write("".join(f"{w} {q} {p}\n" for _,ws in W for w in ws for p in range(6) for q in range(6)))
x=subprocess.run(["./blocks","0","0","0","1000000","-","8"],env=dict(os.environ,DEMAND=D+"/k.ask",VERD=D+"/k.v"),capture_output=True,text=True)
open(D+"/kinds.rows","w").write(x.stdout); print(x.stderr.strip())
got={}
for l in x.stdout.split("\n"):
    t=l.split()
    if t: got.setdefault(t[2],set()).add((int(t[1]),int(t[3])))
und={}
for l in open(D+"/k.v"):
    t=l.split()
    if t[0]=="U": und[t[1]]=und.get(t[1],0)+1
for n,ws in W:
    print(n)
    for w in sorted(ws,key=len):
        g=got.get(w,set())
        print("   %-18s %2d of 36, undecided %d :"%(w,len(g),und.get(w,0)), " ".join("%d:%s"%(p,"".join(str(q) for q in range(6) if (p,q) in g) or "-") for p in range(6)))
