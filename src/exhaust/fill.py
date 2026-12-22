# fill.py : writeup.tmpl + results of table.py + out/log -> WRITEUP.md
import subprocess,json,re
from stars import sizes
X=[json.loads(l) for l in subprocess.run(["python3","table.py","json"],capture_output=True,text=True).stdout.splitlines()]
D={(x["data"]["what"],x["n"]):x["data"] for x in X}
c=lambda v:format(v,",")
def runs(w):
    n=sorted(k[1] for k in D if k[0]==w); return [m for m in n]
wall={}
for l in open("out/log"):
    q=l.split();k=None
    if q[0]=="n": k=("zero"+q[3][0],int(q[1]))
    elif q[0] in "RW": k=("R" if q[0]=="R" else "W3",int(q[2]))
    if k: wall[k]=float(q[-1])
import os
st=lambda f:os.stat(f)
if ('zero3',26) in wall: wall['zero3',26]=st('out/z26_3_99.ck').st_mtime-st('out/z25_2_2.ck').st_mtime   # run in two parts: from the end of the step before to its own end
def t(s): return "%.0f s"%s if s<100 else "%.0f min"%(s/60)
def code(t): return "`"+re.sub(r'(?:\(\)){3,}',lambda m:"B%d"%(len(m.group(0))//2),t.split()[0])+"`"
tm=open("writeup.tmpl").read()
Z=runs("zero3");z=max(Z);assert all(D["zero3",n]["no_line"]==0 for n in Z) and Z==list(range(4,z+1))
d2=runs("zero2");d=max(d2);assert d2==list(range(4,d+1)) and all(D["zero2",n]["as_stars"] for n in d2)
R=runs("R");r=max(R);W=runs("W3");w=max(W);assert R==list(range(6,r+1)) and W==list(range(6,w+1)) and all(D["W3",n]["no_line"]==0 for n in W)
assert all(q.endswith("X NONE") for n in R for q in D["R",n]["left"])
rep={"Z":str(z),"ZC":c(D["zero3",z]["trees"]),"D":str(d),"R":str(r-1),"RC":c(D["R",r]["A"]+D["R",r]["B"]),"W":str(w),"Z0":"17"}
rep["ZT"]="\n".join("| %d | %s | 0 | %s |"%(n,c(D["zero3",n]["trees"]),t(wall["zero3",n])) for n in Z if n>17)
tot=0;rows=[]
for n in d2:
    p=D["zero2",n]["pairs"];tot+=len(p);rows.append("| %d | %d | %s | %s | %d |"%(n,n-1,c(D["zero2",n]["trees"]),"none" if not p else "**all %d**"%len(p) if len(p)==(n-3)//2 else " ".join("(%d, %d)"%tuple(q) for q in p),tot)) if n>5 else None
rep["DT"]="\n".join(rows)
rep["RT"]="\n".join("| %d | %s | %s | 0 | %s | %d |"%(n-1,c(D["R",n]["A"]),c(D["R",n]["B"]),c(D["R",n]["X"]),D["R",n]["no_line"]) for n in R if n>13)
rep["RZ"]="| nodes of T′ | T, y marked |\n|---|---|\n"+"\n".join("| %d | %s |"%(n-1," ".join(code(q) for q in D["R",n]["left"])) for n in R if D["R",n]["left"])
rep["WT"]="\n".join("| %d | %s | 0 |"%(n,c(D["W3",n]["trees"])) for n in W if n>14)
rep["US"]="%.0f"%(4e6*wall["zero3",z]/D["zero3",z]["trees"])
rep["TM"]="root on 0 as in §1; degree 2: %s; R with T′ on %s; W3: %s."%tuple(", ".join("%d nodes %s"%(n-o,t(wall[k,n])) for n in L[-3:]) for k,L,o in (("zero2",d2,0),("R",R,1),("W3",W,0)))
rep["STOP"]=open("stop.txt").read().strip()
for k,v in rep.items(): tm=tm.replace("@%s@"%k,v)
assert not re.search(r"@\w+@",tm); open("WRITEUP.md","w").write(tm); print(z,d,r-1,w)
