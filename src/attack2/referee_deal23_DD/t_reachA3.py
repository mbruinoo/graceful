import sys, itertools, subprocess
SH={4:[-2,-1,1,2],5:[-2,-1,0,1,2],6:[-3,-2,-1,1,2,3],7:[-4,-3,-2,0,2,3,4]}
for J,hi in [(4,7),(5,6),(6,6),(7,5)]:
    inp="1\n2 %d %s\n"%(J,' '.join(map(str,SH[J])))
    vecs=list(itertools.combinations_with_replacement(range(2,hi+1),J))
    inp+="".join(' '.join(map(str,v))+"\n" for v in vecs)
    p=subprocess.run(['./reach'],input=inp,capture_output=True,text=True)
    R=S=0; diff=[]
    for l in p.stdout.strip().split('\n'):
        a,b=l.split('|'); r=int(b.split()[1]); s=int(b.split()[3]); R+=r; S+=s
        if r!=s: diff.append(a.strip())
    print('A=3 q=2 only, J=%d sizes 2..%d: vectors %d reach %d sumcond %d  diff=%s %s'%(J,hi,len(vecs),R,S,diff,p.stderr.strip()))
