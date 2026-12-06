import subprocess
for J in [10,14,18,22,26]:
    k=J//2; F=[x for x in range(-(k+1),k+1) if x not in (-k,-1)]
    vecs=[[3]*N+[2]*(J-N) for N in range(1,J+1)]
    inp="1\n2 %d %s\n"%(J,' '.join(map(str,F)))+"".join(' '.join(map(str,v))+"\n" for v in vecs)
    p=subprocess.run(['./reach'],input=inp,capture_output=True,text=True)
    res={}
    for N,l in zip(range(1,J+1),p.stdout.strip().split('\n')):
        res[N]=int(l.split('reach')[1].split()[0])
    print(J,'sizes N with a distinct-shift subset of F being a jump multiset:',[N for N in res if res[N]],' missing:',[N for N in res if not res[N]],p.stderr.strip())
