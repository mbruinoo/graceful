# skel.py N : for all T on N nodes, deg v >= 3: the legs-only skeleton S(T) (take off leaves not on v that sit on a node with another branch, until none is left).
# How often has S a throat line with v on 0 (then S is graceful by itself), and how large is S
import sys; sys.path.insert(0,'../w3'); from plant import trees,parse
n=int(sys.argv[1]); H={}
for k in range(2,n+1):
    for l in open('out/a%d'%k):
        a,t,m=l.split()
        if a=='H' and t[0]=='[': H['('+t[1:-1]+')']=1
def skel(ch,u,top):
    c=[skel(ch,w,False) for w in ch[u]]
    if not top and len(c)>1:
        b=[x for x in c if x!='()']; c=b or ['()']
    return '('+''.join(sorted(c))+')'
def sk(t):
    return skel(parse(t),0,True)
c=0;g=0;sz={};miss={}
for t in trees(n):
    if len(parse(t)[0])<3: continue
    s=sk(t); c+=1; ok=s in H or s=='('+'()'*(len(s)//2-1)+')'; g+=ok; sz[len(s)//2]=sz.get(len(s)//2,0)+1
    if not ok: miss[s]=miss.get(s,0)+1
print(n,'trees',c,'skeleton has a throat line with v on 0:',g,'%.0f%%'%(100*g/c),'| sizes of S',dict(sorted(sz.items())),'| skeletons without:',len(miss),sorted(miss,key=lambda s:(len(s),s))[:4])
