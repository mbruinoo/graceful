import sys
from collections import Counter,defaultdict
D=int(sys.argv[2]) if len(sys.argv)>2 else 99
c=defaultdict(Counter);ex=defaultdict(list)
def info(m):
    st=[];kids={};par={};i=-1;mk=None
    for ch in m:
        if ch=='(':
            i+=1;par[i]=st[-1] if st else -1;kids[i]=0
            if st: kids[st[-1]]+=1
            st.append(i)
        elif ch=='*': mk=i
        else: st.pop()
    return kids,par,mk
for l in open(sys.argv[1]):
    k,m,f,a,s=l.split();n=m.count('(');f,a,s=int(f),int(a),int(s);kids,par,mk=info(m)
    if k=='B' and kids[mk]+2>D: continue
    kind=k if k=='A' else 'B inner p' if kids[mk] else 'B leaf p'
    if k=='A': assert a&~s==0
    x=c[kind,n];x['all']+=1;x['slots']+=bin(s).count('1');x['got']+=bin(a&s).count('1');x['same']+=a==s;x['none']+=(a==0 and s>0);x['throat needed more']+=(a&~s)!=0
    if s:
        x['has']+=1;x['0 in S']+=s&1;x['0 kept']+=a&1
        d=s&~a
        if d and len(ex[kind,n])<6: ex[kind,n].append((m,format(s,'0%db'%f),format(a,'0%db'%f)))
        x['only ends lost']+=d!=0 and d&~(1|1<<f-1)==0
for q in sorted(c):
    x=c[q];print(*q,'sets %d: slots kept %.1f%%, same set %.1f%%, slot 0 kept %.1f%%, nothing left %.2f%%, only ends lost %.1f%%'%(x['has'],100*x['got']/x['slots'],100*(x['same']-x['all']+x['has'])/x['has'],100*x['0 kept']/max(1,x['0 in S']),100*x['none']/x['has'],100*x['only ends lost']/x['has']))
for q in ex:
    if q[1] in(9,12,14): print(q,ex[q])
