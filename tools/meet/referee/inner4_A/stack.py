"""Referee A on INNER4, section 2: the joints of all eleven layouts, as re-derived by hand, against the definition of an alpha-labelling. Random small pieces, all their labellings."""
import random,sys,functools
def sizes(w):
    s=[0,0]
    for i,c in enumerate(w): s[i&1]+=1; s[1-(i&1)]+=c=='1'
    return s
@functools.lru_cache(None)
def labs(w):
    S=sizes(w); out=[]
    def go(i,st,le,us,su):
        if i==len(w): out.append((st,le)); return
        k=i&1
        for x in range(S[k]):
            if (k,x) in us or (i and x+st[-1] in su): continue
            s2=su|({x+st[-1]} if i else set())
            if w[i]=='1':
                for y in range(S[1-k]):
                    if (1-k,y) not in us and x+y not in s2: go(i+1,st+(x,),le+(y,),us|{(k,x),(1-k,y)},s2|{x+y})
            else: go(i+1,st+(x,),le+(None,),us|{(k,x)},s2)
    go(0,(),(),frozenset(),frozenset()); return out
ORD={'U':('XB Y','BXY'),'I':('XMBY','MBXY'),'S':('XBMY','XMBY'),'L0':('XBMY','MBXY'),'L1':('XBMY','MXBY'),'L2':('XBMNY','NXBMY'),'L4':('XBMNY','NMXBY'),'L6':('XBMNY','NMBXY'),'L7':('XBMNY','NXMBY'),'W':('XMBNY','NXBMY'),'R2':('XMBNY','XNBMY')}
# joint -> pieces whose nodes (on the side of the cut node) are added: (left piece, right piece, lower one, added to the depth of the lower cut node, added to the place of the upper cut node)
J={'U':[('X','B','B','',''),('B','Y','B','X','')],
 'I':[('M','B','M','',''),('X','M','M','B',''),('B','Y','B','X','')],
 'S':[('B','M','M','',''),('X','B','X','','M'),('M','Y','M','B','')],
 'L0':[('X','B','B','',''),('B','M','M','',''),('M','Y','M','BX','')],
 'L1':[('X','B','X','',''),('B','M','M','','X'),('M','Y','M','XB','')],
 'L2':[('X','B','X','',''),('B','M','B','',''),('M','N','N','','XB'),('N','Y','N','XBM','')],
 'L4':[('X','B','X','',''),('B','M','M','','X'),('M','N','N','',''),('N','Y','N','XBM','')],
 'L6':[('X','B','B','',''),('B','M','M','',''),('M','N','N','',''),('N','Y','N','XBM','')],
 'L7':[('B','M','M','',''),('X','B','X','','M'),('M','N','N','','X'),('N','Y','N','XBM','')],
 'W':[('M','B','B','',''),('X','M','X','','B'),('B','N','N','','X'),('N','Y','N','XBM','')],
 'R2':[('M','B','B','',''),('B','N','N','',''),('X','M','X','','BN'),('N','Y','N','BM','')]}
SM=[w for L in range(1,3) for w in (format(i,'0%db'%L) for i in range(2**L)) if sum(sizes(w))<=3]      # inner pieces of the five-piece stacks
g=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); N=int(sys.argv[2]) if len(sys.argv)>2 else 25000; tot=good=bad=0
MAXP=int(sys.argv[3]) if len(sys.argv)>3 else 6      # small pieces give more real labellings
W=[w for L in range(1,5) for w in (format(i,'0%db'%L) for i in range(2**L)) if '000' not in w and sum(sizes(w))<=MAXP]
for name,(order,stack) in ORD.items():
    if len(stack)<5: continue
    order=order.replace(' ',''); ng=0
    for _ in range(N):
        P={q:g.choice(W if len(stack)<5 or q in stack[0]+'Y' or (q=='X' and name in('W','R2')) else SM) for q in order}; S={}; off=0; first={}
        for q in order: first[q]=off; z=sizes(P[q]); S[q]=z if off%2==0 else z[::-1]; off+=len(P[q])      # S by side of the whole word
        lab={q:g.choice(labs(P[q])) for q in order}
        ok=True
        for l,r,low,ad,ap in J[name]:
            sl=(first[l]+len(P[l])-1)&1; sr=first[r]&1; pl=lab[l][0][-1]; pr=lab[r][0][0]
            if low==l: dep=S[l][sl]-1-pl+sum(S[k][sl] for k in ad); pla=pr+sum(S[k][sr] for k in ap)
            else: dep=S[r][sr]-1-pr+sum(S[k][sr] for k in ad); pla=pl+sum(S[k][sl] for k in ap)
            ok&=dep==pla
        base=[0,0]; pos={}
        for q in stack:
            for i,c in enumerate(P[q]):
                s=(first[q]+i)&1; pos[first[q]+i]=lab[q][0][i]+base[s]
                if c=='1': pos[first[q]+i,'l']=lab[q][1][i]+base[1-s]
            base=[base[0]+S[q][0],base[1]+S[q][1]]
        sums=[pos[i]+pos[i+1] for i in range(off-1)]+[pos[k]+pos[k[0]] for k in pos if isinstance(k,tuple)]
        real=sorted(sums)==list(range(sum(base)-1)); tot+=1; good+=real; ng+=real; bad+=real!=ok
    print(name,ng,end='; ')
print('\nstacks',tot,'alpha-labellings',good,'disagreements',bad)
