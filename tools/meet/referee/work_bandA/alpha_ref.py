# Referee check of src/dectree/alphabet/WRITEUP.md items: stable rows, first red, partition as state
import sys, itertools
def colours(m, kmax):
    # rows[k] = colour string of row k (k! nodes, lexicographic in (a1..ak), a_j in 0..j-1)
    rows={}; level=[((),'G',tuple(range(m)))]   # (starts, colour, component labels)
    for k in range(1,min(kmax,m-1)+1):
        d=m-k; new=[]
        for st,col,comp in level:
            for a in range(k):  # a in 0..k-1 = 0..j-1 with j=k
                if col!='G': new.append((st+(a,),'K',comp)); continue
                if a+d>m-1: raise Exception
                x,y=comp[a],comp[a+d]
                if x==y: new.append((st+(a,),'R',comp))
                else:
                    c2=tuple(x if z==y else z for z in comp); new.append((st+(a,),'G',c2))
        level=new; rows[k]=(''.join(c for _,c,_ in level), level)
    return rows
KM=int(sys.argv[1]); MM=int(sys.argv[2])
R={m:colours(m,KM) for m in range(3,MM+1)}
# stable rows
for k in range(1,KM+1):
    ms=[m for m in R if m>=2*k-1 and k in R[m]]
    base=R[ms[0]][k][0] if ms else None
    ok=all(R[m][k][0]==base for m in ms)
    below=[m for m in R if m==2*k-2 and k in R[m]]
    diff_below=[ (R[m][k][0]!=base) for m in below]
    print(f"row {k}: same for m in {ms[0] if ms else '-'}..{ms[-1] if ms else '-'}: {ok}; greens {base.count('G') if base else '-'} reds {base.count('R') if base else '-'}; differs at m=2k-2: {diff_below}")
for m in R:
    fr=[k for k in R[m] if 'R' in R[m][k][0]]
    print(f"m={m}: first red row {fr[0] if fr else None}")
