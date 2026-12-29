# check.py: the table of starts, from the definition, without any program of find.cpp.
# (1) every row of starts.txt: an alpha-labelling of u+start with u on place 4 and the last spine node at depth <= 3;
# (2) every word of 8 letters without 000 begins with a start of the table;
# (3) the referee's smaller table (u on place 1 or 4) is right too.
import itertools
def tree(word):
    col=[0]; E=[]; prev=0; s=1
    for c in word:
        v=len(col); col.append(s); E.append((prev,v)); prev=v
        if c!='0':
            m=len(col); col.append(1-s); E.append((v,m))
            for _ in range(int(c)-1): E.append((m,len(col))); col.append(s)
        s^=1
    return col,E,prev
def check(row):
    w,c,xd,pl=row[0],int(row[1]),int(row[2]),list(map(int,row[3:]))
    col,E,x=tree(w); n=len(col); assert len(pl)==n and '000' not in w
    for k in (0,1): assert sorted(pl[v] for v in range(n) if col[v]==k)==list(range(col.count(k))),w
    assert sorted(pl[a]+pl[b] for a,b in E)==list(range(n-1)),w
    assert all(col[a]!=col[b] for a,b in E)
    assert pl[0]==c and col.count(col[x])-1-pl[x]==xd,w
    return w,c,xd
def rows(f): return [check(l.split()) for l in open(f) if not l.startswith('#')]
T=rows('starts.txt')
assert all(c==4 and xd<=3 for w,c,xd in T)
starts={w for w,c,xd in T}
def covered(table,L):
    n=0
    for t in itertools.product('0123',repeat=L):
        w=''.join(t)
        if '000' in w: continue
        n+=1; assert any(w[:m] in table for m in range(1,L+1)),w
    return n
print(len(T),'rows right; every one of',covered(starts,8),'words of 8 letters begins with a start')
S=rows('../../../tools/meet/referee/work_long_arms_2_A/smallU_table.txt')
assert all(c in(1,4) and c>=(w[0]!='0')+1 for w,c,xd in S)
print(len(S),'rows of the smaller table right; covers',covered({w for w,c,xd in S},8),'words')
