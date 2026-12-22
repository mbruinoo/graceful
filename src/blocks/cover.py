"""Coverage: (T,v), branch B at w: is there a line with v on 0 and B as a block?  Yes iff some t is a depth of the parent in a throat line of T-B (out/h*)
and a slot of w in a line of B (out/s*).  usage: cover.py A Z"""
import sys
from collections import Counter
def parse(s):
    st=[];par=[]
    for c in s:
        if c=='(':par.append(st[-1] if st else -1);st.append(len(par)-1)
        else: st.pop()
    return par
def names(par):
    n=len(par);ch=[[] for _ in par]
    for i in range(1,n):ch[par[i]].append(i)
    return ch
def nm(ch,u,cut=-1,mark=-1): return ('[%s]' if u==mark else '(%s)')%''.join(sorted(nm(ch,w,cut,mark) for w in ch[u] if w!=cut))
if __name__=='__main__':
    A,Z=int(sys.argv[1]),int(sys.argv[2]);spec={'()':1};host={}
    for m in range(2,Z+1):
        for l in open(f'out/s{m}'):a=l.split();spec[a[0]]=int(a[2])
    for m in range(1,Z):
        for l in open(f'out/h{m}'):a=l.split();host[a[0]]=int(a[1])
    for n in range(A,Z+1):
        C=Counter();ts=Counter();ex=[];no=[]
        for l in open(f'out/s{n}'):
            s,d,k=l.split();par=parse(s);ch=names(par);dg=[len(ch[u])+(u>0) for u in range(n)];big=dg[0]==max(dg);g=int(k)&1
            br=0;ok=0;hostless=0;clash=0;good=[]
            for w in range(1,n):
                if not ch[w]:continue
                br+=1;h=host.get(nm(ch,0,w,par[w]),0);b=spec[nm(ch,w)]
                if h&b:ok+=1;good.append(w);ts[min(t for t in range(16) if (h&b)>>t&1)]+=1
                elif not h:hostless+=1
                else:clash+=1
            for tag in ['all','big'] if big else ['all']:
                C[tag,'trees']+=1;C[tag,'has line']+=g;C[tag,'some block']+=ok>0;C[tag,'every branch']+=ok==br and br>0;C[tag,'branches']+=br;C[tag,'branches ok']+=ok;C[tag,'host has no throat line']+=hostless;C[tag,'slot clash']+=clash
            if big and not ok and br:no.append(s)
            if clash and len(ex)<3:ex.append(s)
        for tag in('big','all'):print(n,tag,{k[1]:v for k,v in C.items() if k[0]==tag})
        print('   least depth used',dict(sorted(ts.items())),'| not covered (v largest):',no[:3],'| clash:',ex)
