# tosave.py pieces|lines|kills: JSON rows for tools/scratch from out/r13.txt, out/cov_*.txt, out/mixed14.txt and kills.txt
import json, sys, collections
P=lambda **k: print(json.dumps(k,separators=(',',':')))
B=['none','graceful','buildable','universal']; K=dict(e='one leaf',a='all leaves of one dot',b='branch',c='one leaf of every leaf-bearing dot',d='all leaves',z='all but the spares')
D={'(()()((())(()()()()()())))':2,'(()()((((((())(()())))))))':4}   # e1 15: every other tree with two spares to 15 dots has d = 1
def plain(t):
    st=[[]]
    for ch in t:
        if ch in '([': st.append([])
        else: k=sorted(st.pop(),reverse=True); st[-1].append('('+''.join(k)+')')
    return st[0][0]
if sys.argv[1]=='pieces':
    for l in open('out/r13.txt'):
        h,L,z=[x.strip() for x in l.split('|')]; n,t,c,k,b,u,o=h.split()
        if c=='z': continue
        T=plain(t); P(kind='piece',tree=T,n=int(n),data=dict(d=D.get(T,1),marked=t,piece=K[c],size=int(k),best=B[int(b)],universal_lines=int(u),of_them_good=int(o),larger=L,smaller=z,**{'class':'A'}))
if sys.argv[1]=='lines':
    for m,w in (('d','all leaves'),('c','one leaf of every leaf-bearing dot')):
        for l in open('out/cov_%s.txt'%m):
            n,t,c,o,L=l.rstrip().split(' ',4); P(kind='line',tree=t,n=int(n),data=dict(line=L,why='universal line of S; covers = number of trees T over S (to 13 dots, S = T without '+w+') with a universal line restricting to it',covers=int(c),of=int(o),**{'class':'A'}))
if sys.argv[1]=='kills':
    for l in open('kills.txt'):
        if l.strip() and l[0]!='#': r,c,n,k=[x.strip() for x in l.split('|')]; P(kind='kill',tree=c,n=int(n),data=dict(rule=r,counterexample=c,checked_to=int(k),**{'class':'A'}))
