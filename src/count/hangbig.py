# pairs T', T'+path r at q for hub trees; counts by ./out/hub.  python3 hangbig.py r k0 k1 step part parts
import sys,subprocess; from mono import parse,enc,nodes
r,k0,k1,st,pt,pts=map(int,sys.argv[1:7]); path=[False,[]]
for _ in range(r-1): path=[False,[path]]
fam=['([]%s)','([()]%s)','([(())]%s)','((%s)()()[])','(((%s))()()[])','(()()()[(%s)])','(()()()[((%s)())])','((%s[])()()())','(((%s[]))()()())','((%s)(())()[])','(((%s)[])()()())']
Q=[];T=set()
for k in range(k0,k1,st):
    for f in fam:
        s=enc(parse(f.replace('%s','()'*k))); x=parse(s); T.add(s)
        for q,par,d in list(nodes(x)):
            q[1].append(path); t=enc(x); q[1].pop(); Q.append((s,t)); T.add(t)
T=sorted(T,key=len)[pt::pts]
o=subprocess.run(['./out/hub'],input='\n'.join(T),capture_output=True,text=True,env={'LIM':'40000000'}).stdout.split('\n')
for l in o:
    a=l.split()
    if a: print(a[2],a[1])
