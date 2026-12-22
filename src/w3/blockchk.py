# blockchk.py N : block lemma on random lines: host line H with v on 0 and a throat, node w at depth t; branch line B with first node b having t slots of B behind it
# (behind = away from w) and a leaf y on w's side of b that comes off alone in B.  Put B into the throat, join w-b.  y must come off alone in the whole line.
import random,sys; R=random.Random(5)
def rnd(n):          # random graceful tree line, longest first, by restarts: brackets (i,i+l)
    while 1:
        p=list(range(n)); E=[]
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        for l in range(n-1,0,-1):
            c=[i for i in range(n-l) if f(i)!=f(i+l)]
            if not c: break
            i=R.choice(c); p[f(i)]=f(i+l); E.append((i,i+l))
        else: return E
def off(E,y):        # y a leaf whose removal leaves a graceful line
    if sum(y in e for e in E)!=1: return False
    s=lambda x:x-(x>y); return sorted(s(b)-s(a) for a,b in E if y not in (a,b))==list(range(1,len(E)))
def good(E): return sorted(b-a for a,b in E)==list(range(1,len(E)+1))
done=bad=0
while done<int(sys.argv[1]):
    nh=R.randint(3,12); H=rnd(nh); th=[g for g in range(1,nh) if all(a<g<=b for a,b in H)]
    if not th: continue
    g=th[0]; w=R.randrange(0,nh); left=w<g; t=g-1-w if left else w-g
    m=R.randint(2,14); B=rnd(m)
    if t>=m: continue
    b=m-1-t if left else t          # w left of B: t slots of B to the right of b
    Y=[y for y in range(m) if (y<b if left else y>b) and off(B,y)]
    if not Y: continue
    s=lambda x:x if x<g else x+m
    L=[(s(a),s(c)) for a,c in H]+[(a+g,c+g) for a,c in B]+[tuple(sorted((s(w),b+g)))]
    done+=1; bad+=not(good(L) and all(off(L,y+g) for y in Y))
print('glued lines',done,'wrong',bad)
