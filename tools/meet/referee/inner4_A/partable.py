"""Referee A on inner_25dec.md, section 4: the printed table of pieces that are not free, against the parity rule from its definition (parity.py). Every word without 000 of 18 to 21 steps with at most 5 bare steps, ends not both extreme; plus the L6 case (both extreme)."""
import itertools,sys
sys.argv=['x']; src=open('parity.py').read(); ns={}; exec(src[:src.index("def shapes")],ns); sizes,D0=ns['sizes'],ns['D0']
n=0; bad=0
def values(w,p,qs): return [D0(w,p,q) for q in qs]
for L in range(18,22):
    for k in range(6):
        for z in itertools.combinations(range(L),k):
            w=['1']*L
            for i in z: w[i]='0'
            w=''.join(w)
            if '000' in w: continue
            S=sizes(w); F=S[0]; G=S[(L-1)&1]; inner=w[1:-1].count('0')
            for p in (0,1,F-2,F-1,5,6):
                for q in (0,1,G-2,G-1,5,6):
                    ep=p in(0,F-1); eq=q in(0,G-1)
                    if ep and eq: continue
                    got=D0(w,p,q); n+=1; core=w.strip('0'); a=len(w)-len(w.lstrip('0')); b=len(w)-len(w.rstrip('0')); full='0' not in core
                    if not full: want=True
                    elif (a,b)==(0,0): want=(p+q+(S[0]-1)*(S[1]-1))%2==0
                    elif (a,b)==(0,1): want=p%2==0
                    elif (a,b)==(1,0): want=q%2==0
                    elif (a,b)==(1,1): want=True
                    elif (a,b)==(2,0): want=True if not ep else None
                    elif (a,b)==(0,2): want=True if not eq else None
                    else: want=True                                   # 0 0 1^k 0 and its mirror image: free or nothing bound; 0 0 1^k 0 0: free
                    if want is None:                                  # one parity of the other end exactly
                        want=got if (D0(w,p,5)!=D0(w,p,6) if a==2 else D0(w,5,q)!=D0(w,6,q)) else not got
                    if got!=want: bad+=1; bad<6 and print('WRONG',w,p,q,got)
print(n,'demands, table wrong in',bad)
