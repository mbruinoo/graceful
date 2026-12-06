import sys, itertools, subprocess, time
def rng(a,b): return list(range(a,b+1))
def bases(J):
    if J%2==1:
        k=(J-1)//2
        if J%4==1 or J==3: return [(1,rng(-k,k))]
        L=[(2,rng(-k,k))]
        if J>=7: L.append((1,[x for x in rng(-(k+1),k) if x!=-(k-1)]))
        return L
    k=J//2
    if J%4==0 or J==6: return [(1,[x for x in rng(-k,k) if x!=0])]
    return [(2,[x for x in rng(-(k+1),k) if x not in (-k,-1)])]
claim={3:(64,64),4:(75,75),5:(204,204),6:(175,176),7:(325,325),8:(150,151),9:(218,218),10:(996,997),11:(364,364),12:(83,84),13:(104,104),14:(118,119),15:(136,136)}
rows={3:8,4:7,5:6,6:5,7:5,8:4,9:4,10:6,11:4,12:3,13:3,14:4,15:3}
Js=[int(x) for x in sys.argv[1:]] or [3,4,5,6,7,8,9]
for J in Js:
    hi=rows[J]; B=bases(J)
    inp=str(len(B))+"\n"+"".join("%d %d %s\n"%(b0,len(s),' '.join(map(str,s))) for b0,s in B)
    vecs=list(itertools.combinations_with_replacement(range(1,hi+1),J))
    inp+="".join(' '.join(map(str,v))+"\n" for v in vecs)
    t=time.time()
    p=subprocess.run(['./reach'],input=inp,capture_output=True,text=True)
    out=p.stdout.strip().split('\n')
    R=S=0; diff=[]
    for l in out:
        a,b=l.split('|'); r=int(b.split()[1]); s=int(b.split()[3])
        R+=r; S+=s
        if r!=s: diff.append(a.strip())
    print('J=%d sizes 1..%d vectors=%d  my reach=%d my sumcond=%d  claimed=%s  %s  unreached-but-sum=%s  [%s] %.1fs'%(J,hi,len(vecs),R,S,claim[J],'MATCH' if (R,S)==claim[J] else 'DIFF',diff[:4],p.stderr.strip(),time.time()-t)); sys.stdout.flush()
