# graceful lines of D(a,b) (spine A-w-B) with w at slot 0: exists?
import itertools,sys
def exists(a,b):
    n=a+b+3; m=n-1
    # w=0 label 0. one neighbour of w at label m. Try A=m or B=m (both), B/A at label c.
    for top,ot,ka,kb in (('A','B',a,b),('B','A',b,a)):
        # top has ka leaves, ot has kb leaves; top label m, ot label c, w 0 -> edge lengths m, c
        for c in range(1,m):
            used={0,m,c}; lens={m,c}
            # need to assign leaves: top's leaves labels l: length m-l ; ot's leaves labels l: |c-l|
            # remaining labels R, remaining lengths need be 1..m-1 minus {c}
            R=[l for l in range(n) if l not in used]; need=set(range(1,m))-{c}
            # top leaves give lengths m-l ; ot leaves |c-l| ; choose ka labels from R for top
            for S in itertools.combinations(R,ka):
                L1={m-l for l in S}; rest=[l for l in R if l not in S]; L2={abs(c-l) for l in rest}
                if len(L1)==ka and len(L2)==kb and L1|L2==need: return (top,c,S)
    return None
N=int(sys.argv[1])
for a in range(0,N+1):
    print(a, ' '.join('Y' if exists(a,b) else '.' for b in range(0,N+1)))
