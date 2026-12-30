# Does the spider with legs a,b,c have an alpha-labelling with the centre on 0? (exhaustive; sum form)
import sys
def has(legs,limit=3_000_000):
    par=[0]; col=[0]
    for L in legs:
        prev=0
        for j in range(1,L+1):
            par.append(prev); col.append(j%2); prev=len(par)-1
    n=len(par); C=[col.count(0),col.count(1)]; cnt=[0]
    for pu in (0,C[0]-1):      # centre on an extreme place of its colour
        pl=[None]*n
        def go(i,used,sums):
            if i==n: return True
            cnt[0]+=1
            if cnt[0]>limit: raise TimeoutError
            c=col[i]
            for p in range(C[c]):
                if used[c]>>p&1: continue
                s=p+pl[par[i]]
                if s>n-2 or sums>>s&1: continue
                pl[i]=p; used[c]|=1<<p
                if go(i+1,used,sums|1<<s): return True
                used[c]&=~(1<<p)
            return False
        pl[0]=pu
        if go(1,[1<<pu,0],0): return True
    return False
if __name__=="__main__":
 for t in [(2,2,2),(3,3,3),(3,3,5),(3,4,4),(4,4,4),(4,4,6),(4,4,8),(4,6,6),(5,5,7),(5,6,6),(6,6,6),(6,6,8),(7,7,7),(8,8,8),(4,4,5),(3,3,6),(5,5,5),(10,10,10),(12,12,12)]:
    try: print(t,has(t))
    except TimeoutError: print(t,"?")
