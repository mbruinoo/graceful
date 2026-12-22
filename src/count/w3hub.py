# W3 on hub families, exact counter: T with deg v = d; leaf y tried at every kind of node carrying a leaf.  python3 w3hub.py d k0 k1 part parts
import sys,subprocess,itertools; from mono import parse,enc,nodes
d,k0,k1,pt,pts=map(int,sys.argv[1:6]); big=['(%s)','((%s))','(()(%s))','((%s)(%s))','(((%s)))','(%s(()))','((())(%s))','(%s(%s))','(((%s)(%s)))','((()())(%s))']; small=['()','(())','(()())','((()))','(%s)','((%s))']
J=[]
for k in range(k0,k1):
    for b in big:
        for r in itertools.combinations_with_replacement(small,d-1):
            f=(b+''.join(r)); h=f.count('%s'); 
            if h>3: continue
            J.append(enc(parse('('+f.replace('%s','%s')%tuple('()'*max(1,k-i*2+(i==2)*3) for i in range(h))+')')))
import os
if os.getenv('LIST'): J=sorted((l.split()[2] for l in open(os.getenv('LIST')) if l[0]=='u'),key=len)
J=J[pt::pts]; E={'LIM':os.getenv('LIM','400000'),'CAP':'1'}; todo={}
for t in J:
    x=parse(t); m=[]
    for q,_,dd in list(nodes(x)):
        i=[j for j,c in enumerate(q[1]) if not c[1]]
        if dd and i: y=q[1].pop(i[0]); q[0]=True; m.append((-len(q[1]),enc(x))); q[0]=False; q[1].insert(i[0],y)
    todo[t]=[c for _,c in sorted(set(m))]
rnd=0; und=set()
while todo:
    T=list(todo); o=subprocess.run(['./out/hub'],input='\n'.join(todo[t][rnd] for t in T),capture_output=True,text=True,env=E).stdout.split('\n')
    for t,l in zip(T,o):
        if not l: continue
        c=l.split()[1]
        if c=='1+': del todo[t]; und.discard(t)
        else:
            if '?' in c: und.add(t)
            if rnd+1>=len(todo[t]): print('undecided' if t in und else 'ZERO',len(t)//2,t); del todo[t]
    rnd+=1
print('done',len(J),'trees, k',k0,k1)
