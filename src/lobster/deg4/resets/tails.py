"""python3 -I tails.py DIR: a start word followed by k bare letters, one block from place 0 to q = 0..7 (complete search)."""
import sys, subprocess, os, collections
D=sys.argv[1]; S=["6","8b","a7","29a","be90ed"]
open(D+"/t.ask","w").write("".join(f"{w+'e'*k} {q} 0\n" for w in S for k in range(1,11) for q in range(8)))
x=subprocess.run(["./blocks","0","0","0","1000000","-","4"],env=dict(os.environ,DEMAND=D+"/t.ask",VERD=D+"/t.v"),capture_output=True,text=True)
print(x.stderr.strip()); open(D+"/tails.rows","w").write(x.stdout); G=collections.defaultdict(set)
for l in x.stdout.split("\n"):
    t=l.split()
    if t: G[t[2]].add(int(t[3]))
for w in S:
    print(w,"+ k bare:"," ".join("%d:%s"%(k,"".join(map(str,sorted(G[w+'e'*k]))) or "-") for k in range(1,11)))
