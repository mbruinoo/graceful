# The referee's lead: Theorem 1 with a short start (u on place 1 or 4).  No "long arm": asked only that each arm, after
# its first 6 letters, is still mixed with at least 26 nodes (X), and that Y and G are mixed with at least 26 nodes.
exec(open('build.py').read())
import collections
seed=int(sys.argv[1]);count=int(sys.argv[2]);random.seed(seed);C=collections.Counter();mn=10**9;mx=0;done=0
def arm(x_role):
    while True:
        n=random.choice([26,30,34,40,45,60,90,300,2000] if not x_role else [34,40,45,50,60,90,300,2000])
        sty=random.choice(['any','far','near','any','one','zz'])
        if sty=='one':      # a comb of 1s and 3s with one other letter somewhere: mixed, but not "long"
            w=word(n,'comb');i=random.randrange(len(w));w=w[:i]+random.choice('02')+w[i+1:]
        elif sty=='zz':     # starts with two bare spine nodes
            w='00'+random.choice('123')+word(n,random.choice(['any','far','near']))
        else:w=word(n,sty)
        if '000' in w or not mixed(w) or nn(w)<26:continue
        if x_role and not all(mixed(w[k:]) and nn(w[k:])>=26 for k in range(1,7)):continue
        return w
while done<count:
    X=arm(True);Y=arm(False);G=arm(False)
    col,pl,E,ig,iu,o=meet(stretchG(G),X,Y,'short')
    verify(col,pl,E);assert len(col)==1+nn(G)+nn(X)+nn(Y)
    k=next(m for m in range(1,9) if X[:m] in SMALL)
    C[o,k]+=1;C['00 start']+=X.startswith('00');C['X not long']+=not pagelong(X);done+=1;mn=min(mn,len(col));mx=max(mx,len(col))
print(f'seed {seed}: {done} trees right, {mn}..{mx} nodes',dict(sorted(C.items(),key=str)))
