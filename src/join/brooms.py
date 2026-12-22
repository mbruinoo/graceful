# brooms.py : trees grown from v by hanging branches in the throat, v on slot 0 all the time.  Exact bookkeeping; every line is checked from the definition.
#   python3 brooms.py rand SEED COUNT NMAX      random growth by brooms (hub two steps from q, at least depth(q) leaves on it), q any node on either side, and leaves on v
#   python3 brooms.py hub l1,l2,...  [L]        v with L leaves and one broom with l_i leaves for each i, in this order;  prints the line
import sys,random
class Line:
    def __init__(s,leaves=0): s.L=[0]; s.R=list(range(leaves,0,-1))[::-1]; s.par=[-1]+[0]*leaves     # L, R: nodes left and right of the throat, in slot order
    def depth(s,q): return len(s.L)-1-s.L.index(q) if q in s.L else s.R.index(q)
    def leaf_on_v(s): s.par.append(0); s.R.append(len(s.par)-1)
    def broom(s,q,l):                   # q - x - y, y with l leaves
        t=s.depth(q)
        if l<t: return False
        n=len(s.par); x,y,lv=n,n+1,list(range(n+2,n+2+l)); s.par+=[q,x]+[y]*l
        if q in s.L: s.L.append(y); s.R=lv[:l-t]+[x]+lv[l-t:]+s.R      # x has t slots of the piece behind it
        else: s.R.insert(0,y); s.L=s.L+lv[:t]+[x]+lv[t:]
        return x,y
    def slots(s): return {u:i for i,u in enumerate(s.L+s.R)}
def ok(s):
    p=s.slots(); n=len(s.par); th=len(s.L)-.5; E=[(p[i],p[s.par[i]]) for i in range(1,n)]
    return p[0]==0 and sorted(abs(a-b) for a,b in E)==list(range(1,n)) and all(min(e)<th<max(e) for e in E)
if __name__=='__main__':
    if sys.argv[1]=='hub':
        l=list(map(int,sys.argv[2].split(','))); T=Line(int(sys.argv[3]) if len(sys.argv)>3 else 0)
        for i,k in enumerate(l): r=T.broom(0,k); print('broom',i+1,'with',k,'leaves: v at depth',T.depth(0) if r else 'STOP','x,y =',r)
        p=T.slots(); print('checked' if ok(T) else 'WRONG'); print('slots',[p[i] for i in range(len(p))]); print(*sorted(((abs(p[i]-p[T.par[i]]),*sorted((p[i],p[T.par[i]]))) for i in range(1,len(p))),reverse=True))
    else:
        R=random.Random(sys.argv[2]); bad=0; big=0; hs=0
        for _ in range(int(sys.argv[3])):
            T=Line(R.randint(0,5)); N=R.randint(10,int(sys.argv[4]))
            while len(T.par)<N:
                if R.random()<.2: T.leaf_on_v(); continue
                q=R.randrange(len(T.par)); t=T.depth(q)
                if t>12 and R.random()<.8: continue
                T.broom(q,t+R.choice([0,0,1,2,5])); hs+=1
            bad+=not ok(T); big=max(big,len(T.par))
        print('trees',sys.argv[3],'brooms hung',hs,'largest',big,'nodes, wrong',bad)
