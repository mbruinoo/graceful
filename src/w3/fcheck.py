# fcheck.py < formulas : keeps one formula for each core and parity, rebuilds the tree from the slots alone, compares it with the core with k leaves on a's node, and takes y off from the definition.
# 'first k' = right from there on (a formula can be right by luck at a smaller k and collide once more).  Every N of the right parity from the start to 160, then 201, 202, 301, 302.  Writes forms/formulas.txt
import sys,re
F={}
for l in sys.stdin:
    t=l.strip()
    if t.startswith('('): c=t
    elif 'none' not in t: F.setdefault((c,t.split()[1][:-1]),t.split(': ',1)[1])
    else: F.setdefault((c,'miss'+t.split()[1]),None)
cores=sorted({c for c,_ in F},key=lambda c:(len(c),c)); miss=[(c,q) for c in cores for q in ('even','odd') if (c,q) not in F]
def ev(e,N):
    if e=='N/2': r=N/2
    elif e.startswith('(N'): r=(N+int(e[2:-3]))/2
    elif e=='N': r=N
    elif e.startswith('N-'): r=N-int(e[2:])
    else: r=int(e)
    return int(r) if r==int(r) else None
def norm(s):
    st=[[]]; i=0
    while i<len(s):
        if s[i:i+2]=='[]': st[-1].append('[]'); i+=2; continue
        if s[i]=='(': st.append([])
        else: x=st.pop(); st[-1].append('('+''.join(sorted(x))+')')
        i+=1
    return st[0][0]
bad=n=0; small=[]
for (c,q),f in F.items():
    if f is None: continue
    m=re.match(r'y (\S+) p (\S+) hub (\S+) \| (.*)',f); base=len(c)//2-1; first=None
    for k in list(range(1,160-base))+[k for N in (201,202,301,302) for k in [N-base+1]]:
        if (k%2==0)!=(q=='even'): continue
        N=base-1+k; y,p,h=(ev(m[i],N) for i in (1,2,3)); E=[tuple(ev(e,N) for e in z.split('~')) for z in m[4].split()]
        ok=all(x is not None for a in E for x in a) and None not in (y,p,h)
        if ok:
            E=[(b,a) for b,a in E]+[(p,y)]; S={a for _,a in E}|{0}; ok=len(S)==len(E)+1 and min(S)==0 and max(S)<=N
        if ok:
            E+=[(h,s) for s in range(N+1) if s not in S]; ok=sorted(abs(a-b) for a,b in E)==list(range(1,N+1))
        if ok:
            z=lambda x:x-(x>y); ok=sorted(abs(z(a)-z(b)) for a,b in E if (a,b)!=(p,y))==list(range(1,N))
        if ok and (N<60 or N>300):
            K={}; 
            for a,b in E: K.setdefault(a,[]).append(b)
            seen=[0]
            def code(u): seen[0]+=1; return '[]' if u==y else '('+''.join(sorted(code(x) for x in K.get(u,[])))+')'
            ok=code(0)==norm(c.replace('{}','()'*k)) and seen[0]==N+1
        if ok and first is None: first=k
        if not ok:
            if k>40: bad+=1; print('FAIL',c,q,k)
            first=None
    if first is None: bad+=1; print('NEVER',c,q)
    n+=1; small.append(first)
with open('forms/formulas.txt','w') as o:
    for c in cores: o.write(c+'\n'+''.join(f'    k {q}: {F[c,q]}\n' for q in ('even','odd') if (c,q) in F))
print('cores',len(cores),'formulas',n,'missing',miss,'wrong',bad,'largest first k',max(small))
