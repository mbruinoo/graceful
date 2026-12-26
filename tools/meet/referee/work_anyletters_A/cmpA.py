# own tables (tabA) against the writer's (scratch store lob_pairs25.tgz), n nodes: a pair one calls possible and the other not?  usage: cmpA.py OWN DIR nmax
import sys,struct
own=open(sys.argv[1],'rb').read(); N=25; nm=int(sys.argv[3])
ch=[[-1]*3]; par=[-1]; let=[9]; ln=[0]; by=[[] for _ in range(N+1)]; by[0]=[0]
for n in range(nm+1):
    for i in by[n]:
        for l in range(3):
            if n+l+1>N or (l==0 and ln[i]>=2 and let[i]==0 and let[par[i]]==0): continue
            j=len(ch); ch[i][l]=j; ch.append([-1]*3); par.append(i); let.append(l); ln.append(ln[i]+1); by[n+l+1].append(j)
for n in range(2,nm+1):
    d=open(f"{sys.argv[2]}/L{n}",'rb').read(); o=0; w=a=b=both=miss=0
    while o<len(d):
        z,A=struct.unpack_from('<QI',d,o); o+=12; r=struct.unpack_from('<%dI'%A,d,o); o+=4*A
        L=(z.bit_length()-1)//2; i=0
        for k in range(L):
            i=ch[i][z>>(2*(L-1-k))&3]
            if i<0: break
        if i<0: miss+=1; continue
        w+=1; m=struct.unpack_from('<20I',own,80*i)
        for p in range(A): both+=bin(r[p]&m[p]).count('1'); a+=bin(r[p]&~m[p]).count('1'); b+=bin(m[p]&~r[p]).count('1')
    print(n,"words",w,"possible in both",both,"only writer",a,"only own",b,"not in trie",miss)
