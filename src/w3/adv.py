# adv.py KIND SEED COUNT NMIN NMAX : families built against W3 and R, deg v = 3 and no leaf on v unless said.  One code a line.
import sys,random
kind,seed,cnt,a,b=sys.argv[1],*map(int,sys.argv[2:6]); R=random.Random(f'{kind}{seed}')
def leg(k,end=''): return '('*k+end+')'*k
def hub(k): return '()'*k
def split(n,m):
    c=sorted(R.sample(range(1,n),m-1)); return [y-x for x,y in zip([0]+c,c+[n])]
def rtree(n):           # random recursive tree on n nodes as code
    ch=[[] for _ in range(n)]
    for i in range(1,n): ch[R.randrange(i)].append(i)
    def g(u): return '('+''.join(map(g,ch[u]))+')'
    return g(0)
def comb(k,l,e): # path of k nodes, l leaves on each, e on the last
    s='('+hub(e)+')'
    for _ in range(k-1): s='('+hub(l)+s+')'
    return s
def make():
    n=R.randint(a,b)-1
    if kind=='armhub':       # three arms: bare path of 1 to 5 nodes ending in a hub
        s=split(n,3); return ''.join((lambda q:leg(q,hub(m-q)))(R.randint(1,min(5,m))) for m in s)
    if kind=='equal':        # three equal or nearly equal arms: symmetric cases
        m=n//3; q=R.randint(1,4); return ''.join(leg(q,hub(m-q+e)) for e in R.choice([(0,0,0),(0,0,1),(0,1,1),(0,2,0),(0,0,-1)]))
    if kind=='deep':         # v on a long path, one more arm far smaller, side branch far away
        m=R.randint(3,n//2); q=R.randint(1,n-m-3); r=n-m-q; k=R.randint(1,max(1,r-2)); return leg(q)+leg(m)+leg(r-k-1,'('+hub(k)+')') if r-k-1>0 else leg(q)+leg(m)+'('+hub(r-1)+')'
    if kind=='hub3':         # small random core, three hubs with most nodes
        c=R.randint(7,11); return None
    if kind=='combs':
        s=split(n,3) if n>12 else [4,4,4]; return ''.join(comb(max(1,m//(l+1)),l,m-max(1,m//(l+1))*(l+1)+l) for m in s for l in [R.randint(0,3)])
    if kind=='two':          # two leaves on v, everything in one arm with two hubs
        q=R.randint(1,4); x=R.randint(2,n-q-6); w=n-2-q-x; i=R.randint(1,2); return '()()'+leg(q,leg(i,hub(max(1,x-i)))+leg(1,hub(max(1,w-1))))
    if kind=='arms':
        return ''.join(rtree(m) for m in split(n,3))
    if kind=='bigone':       # one hub with .7 to .9 of the nodes, two random small arms
        k=int(n*R.uniform(.7,.9)); r=n-k; q=R.randint(1,max(1,r-3)); t=split(max(2,r-q),2); return leg(q,hub(k))+rtree(t[0])+rtree(t[1])
def hub3():
    n=R.randint(a,b); c=R.randint(7,11); ch=[[] for _ in range(n)]
    for i in range(1,c): ch[0 if i<4 else R.randrange(1,i)].append(i)
    H=R.sample(range(1,c),3); w=[R.random()+.2 for _ in H]
    for i in range(c,n): ch[R.choices(H,w)[0]].append(i)
    def g(u): return '('+''.join(map(g,ch[u]))+')'
    return g(0)
for _ in range(cnt): print(hub3() if kind=='hub3' else '('+make()+')')
