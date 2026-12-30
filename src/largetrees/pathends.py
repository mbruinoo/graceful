# Brute force: alpha-labellings of the path on n nodes in "sum form":
# colour 0 (even nodes) gets places 0..c0-1, colour 1 places 0..c1-1, edge sums 0..n-2 once each.
# Checks: p(end)+p(other end) = floor((n-1)/2), and which places the end node 0 can take.
import sys
def run(n):
    c=[(n+1)//2,n//2]; got={}
    def go(i,last,used,sums,first):
        if i==n:
            got.setdefault(first,set()).add(last); return
        for p in range(c[i%2]):
            if used[i%2]>>p&1 or sums>>(p+last)&1 or p+last>n-2: continue
            used[i%2]|=1<<p; go(i+1,p,used,sums|1<<(p+last),first); used[i%2]&=~(1<<p)
    for f in range(c[0]):
        go(1,f,[1<<f,0],0,f)
    bad=[(a,b) for a in got for b in got[a] if a+b!=(n-1)//2]
    missing=[a for a in range((n-1)//2+1) if a not in got]
    extra=[a for a in got if a>(n-1)//2]
    print(n,"relation broken" if bad else "relation ok","end places missing:",missing,"beyond:",extra)
for n in range(2,int(sys.argv[1])+1): run(n)
