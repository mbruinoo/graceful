# ten.py : the ten trees T = T' + y whose y (on a tip p) never comes off alone: which other leaf does, in how many lines?
import subprocess,sys; sys.argv=['x','1','1']; sys.path.insert(0,'src/ready'); from grow import parse,code
h=lambda k:'()'*k
T=['(((()()))(())([]))','(((()()))((()()))([]))']+[f'(({h(k)})(())([]))' for k in (4,6,8,10)]+[f'(({h(4)})({h(3)})(([])))']+[f'(({h(k)})(())(([])))' for k in (6,8)]+[f'(({h(8)})({h(3)})([]))']
for t in T:
    k,_=parse(t.replace('[]','()')); y0=[i for i,c in enumerate(c for c in t if c in '([') if c=='['][0]
    cs={}
    pr={c:u for u in range(len(k)) for c in k[u]}
    for z in range(1,len(k)):
        if not k[z]: cs[code(k,0,-1,z)]=(z,pr[z])
    r=[]
    for c,(z,q) in cs.items():
        o=subprocess.run(['src/ready/out/find','count','30'],input=c+'\n',capture_output=True,text=True,env={'OMP_NUM_THREADS':'2'}).stdout.split()
        r.append((('y ' if c==code(k,0,-1,y0) else '')+c,o[1]))
    print(len(k)-1,t,r,flush=True)
