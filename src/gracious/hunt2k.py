# hunt for a rooted tree with 2k edges that cannot be hung at one node
import sys, random, itertools, time, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
argv=sys.argv
def L(a): return '('+'()'*a+')'
def rnd(n,style,rng):
    par=[]
    for v in range(1,n+1):
        if style==0: par.append(rng.randrange(v))
        elif style==1: par.append(rng.randrange(max(0,v-3),v))
        else: par.append(rng.choice(range(min(v,rng.choice([2,3,5])))))
    ch=[[] for _ in range(n+1)]
    for v,p in enumerate(par,1): ch[p].append(v)
    enc=lambda u:''.join('('+enc(w)+')' for w in ch[u])
    return enc(0)
t0=time.time(); rng=random.Random(int(argv[1])); tried=0; bad=[]
for k in range(8,41):
    fam=[]
    for a in range(0,2*k-1): fam.append(L(a)+L(2*k-2-a))                       # two stars at the root
    for _ in range(60):                                                          # three or four stars
        r=rng.choice([3,4,5]); rest=2*k-r; c=sorted(rng.randrange(rest+1) for _ in range(r-1))
        fam.append(''.join(L(b-a) for a,b in zip([0]+c,c+[rest])))
    for j in range(2,8):                                                         # spiders with equal legs
        if (2*k)%j==0: fam.append(('('*j+')'*j)*(2*k//j))
    for st in (0,1,2):
        for _ in range(60): fam.append(rnd(2*k,st,rng))
    p=subprocess.run(['./hunt2k'],input=''.join(f'{k} {f}\n' for f in fam),capture_output=True,text=True,timeout=900).stdout
    tried+=len(fam); new=[l for l in p.split('\n') if l.startswith('NOTFOUND')]; bad+=new
    for l in new: print(l,flush=True)
    print(f"k={k} done, {tried} trees, {len(bad)} not found, {time.time()-t0:.0f}s",flush=True)
    if time.time()-t0>900: break
