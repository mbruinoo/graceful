# fam1.py : centre with p legs of 2 and one leg of 3 (k = 1): slots of the centre, by full search, and what the wide-node rule says
import subprocess
from wide import forbids
from nogap import adj
for p in range(2,14):
    nm='('+'(())'*p+'((()))'+')';a=adj(nm);n=len(a);par=[];st=[]
    for ch in nm:
        if ch=='(':par.append(st[-1] if st else -1);st.append(len(par)-1)
        else:st.pop()
    f=p+2
    q=''.join('x %d %d %s\n'%(n,t,' '.join(map(str,par[1:]))) for t in range((f+1)//2))
    try:
        o=subprocess.run(['./out/one','40000000','1'],input=q,capture_output=True,text=True,timeout=20).stdout.splitlines();r=[l.split()[1:3] for l in o]
        s='slots '+str([int(t) for t,x in r if x=='1'])+' proved absent '+str(sum(x=='0' for t,x in r))+' open '+str(sum(x=='-1' for t,x in r))
    except subprocess.TimeoutExpired: s='search too long'
    print('legs of 2:',p,'nodes',n,s,'| rule, sharp rule forbid:',forbids(a),flush=True)
