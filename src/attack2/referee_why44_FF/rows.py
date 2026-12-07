# Referee FF: build the twelve existence rows from the report text and check each deal from the definition.
import sys
rows = {  # name: (modulus, residue of L, function p-> (m,a,b,c)), p derived from m
 'A mod3=1': (3,1, lambda L: (L+3, L+2, L+3, 2*((L+2)//3))),                       # m=3q+1, q=(m-1)/3
 'B mod3=0': (3,0, lambda L: (L+3, L+3, L+2, 2*((L+3)//3)-1)),                      # m=3q
 'C mod5=1': (5,1, lambda L: (lambda m,p:(m,p+1,m,2*p+2))(L+3,(L+3-4)//5)),
 'D mod5=3': (5,3, lambda L: (lambda m,p:(m,3*p+3,m,4*p+4))(L+3,(L+3-6)//5)),
 'E mod5=2': (5,2, lambda L: (lambda m,p:(m,m,3*p+2,4*p+3))(L+3,(L+3-5)//5)),
 'mod7=1':   (7,1, lambda L: (lambda m,p:(m,m,3*p+2,2*p+1))(L+3,(L+3-4)//7)),
 'mod9=2':   (9,2, lambda L: (lambda m,p:(m,5*p+2,7*p+3,8*p+4))(L+3,(L+3-5)//9)),
 'mod11=3':  (11,3,lambda L: (lambda m,p:(m,9*p+4,7*p+3,10*p+5))(L+3,(L+3-6)//11)),
 'mod11=5':  (11,5,lambda L: (lambda m,p:(m,3*p+2,5*p+5,4*p+4))(L+3,(L+3-8)//11)),
 'mod11=8':  (11,8,lambda L: (lambda m,p:(m,5*p+1,3*p,4*p+1))(L+3,(L+3)//11)),
 'mod13=4':  (13,4,lambda L: (lambda m,p:(m,3*p+2,7*p+4,8*p+5))(L+3,(L+3-7)//13)),
 'mod13=9':  (13,9,lambda L: (lambda m,p:(m,9*p+9,5*p+5,2*p+2))(L+3,(L+3-12)//13)),
}
def check(L,m,a,b,c):
    if m!=L+3: return 'm'
    if not all(1<=x<=m for x in (a,b,c)) or len({a,b,c})<3: return 'holes'
    free=[x for x in range(1,m+1) if x not in (a,b,c)]
    if len(free)!=L: return 'count'
    lo,hi=0,len(free)-1; seq=[0]; top=True
    while lo<=hi:
        if top: seq.append(free[hi]); hi-=1
        else: seq.append(free[lo]); lo+=1
        top=not top
    legs=[seq,[0,a],[0,b,c]]
    lens=[];
    for leg in legs:
        d=[abs(leg[i+1]-leg[i]) for i in range(len(leg)-1)]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return 'notdecr'
        if d[0]!=leg[1]: return 'first'
        lens+=d
    if sorted(lens)!=list(range(1,m+1)): return 'lengths'
    labs=sorted(sum([leg[1:] for leg in legs],[]))
    if labs!=list(range(1,m+1)): return 'labels'
    return None
N=int(sys.argv[1]) if len(sys.argv)>1 else 5000
for name,(mod,res,f) in rows.items():
    fails=[];ok=0
    for L in range(3,N+1):
        if L%mod!=res: continue
        try: r=check(L,*f(L))
        except Exception as e: r='exc'
        if r: fails.append((L,r))
        else: ok+=1
    last=fails[-1][0] if fails else None
    first_ok=None
    for L in range(3,N+1):
        if L%mod==res and L>(last or 0): first_ok=L;break
    print(f'{name:10s} ok={ok:4d} fails={len(fails)} last_fail={last} works_from_L={first_ok} fails_list={[x[0] for x in fails][:12]}')
