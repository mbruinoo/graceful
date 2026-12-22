# twohub.py SHAPE A0 A1 part parts : exact number of (line, leaf kind) pairs for W3 on trees with hubs of a >= b leaves (../count/hub.cpp, all lines).
# SHAPE is a tree code with A and B where a and b leaves go, e.g. '((A)(B))()()' in outer brackets.  Prints a, b, count per place of y (hub A, hub B, other parents)
import sys,subprocess; sys.path.insert(0,'../count'); from mono import parse,enc,nodes
sh,a0,a1,pt,pts=sys.argv[1],*map(int,sys.argv[2:6]); J=[]
for a in range(a0,a1):
    for b in (range(1,a+1) if 'B' in sh else [0]): J.append((a,b))
for a,b in J[pt::pts]:
    x=parse(sh.replace('A','()'*a).replace('B','()'*b)); m={}
    for q,_,d in list(nodes(x)):
        i=[j for j,c in enumerate(q[1]) if not c[1]]
        if d and i: y=q[1].pop(i[0]); q[0]=True; m[enc(x)]=len(i); q[0]=False; q[1].insert(i[0],y)
    o=subprocess.run(['../count/out/hub'],input='\n'.join(m),capture_output=True,text=True).stdout.split('\n')
    c=[l.split()[1] for l in o if l]; print(a,b,sum(map(int,c)),*c,'ZERO' if not any(map(int,c)) else '',flush=True)
