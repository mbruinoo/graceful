import sys; from mono import parse,enc,nodes
C={}
for i in range(4):
    for l in open('out/hb%d'%i): a,b=l.split(); C[a]=b
r=int(sys.argv[1]); path=[False,[]]
for _ in range(r-1): path=[False,[path]]
bad=[];un=0;ok=0;seen=set()
for s in list(C):
    x=parse(s)
    for q,_,_ in list(nodes(x)):
        q[1].append(path); t=enc(x); q[1].pop()
        if t in C and (s,t) not in seen:
            seen.add((s,t)); a,b=C[s],C[t]
            if '?' in a or ('?' in b and int(b[:-1])<int(a)): un+=1; continue
            ok+=1; bad.append((int(b.strip('?+'))/max(1,int(a)),a,b,t))
bad.sort(); print('pairs',ok,'undecided',un,'drops',sum(b[0]<1 for b in bad))
def sh(t):
    import re; return re.sub(r'(\(\)){4,}',lambda m:'{%d}'%(len(m[0])//2),t)
for b in bad[:14]: print('%.2f'%b[0],b[1],'>',b[2],sh(b[3]))
