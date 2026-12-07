import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'.')
from partA import rows_Q,rows_P
def I(a,b): return set(range(a,b+1))
def grp(rows,idx,m):
    t,lo,hi,df,inf=rows[idx]
    xs=range(lo,hi+1)
    return set(xs),{df(x) for x in xs},[inf(x) for x in xs]
bad=[]
def eq(name,a,b,m):
    if a!=b: bad.append((name,m))
for m in range(1,401):
    R=rows_Q(m); G=[grp(R,i,m) for i in range(9)]
    O=lambda i:G[i][0]; D=lambda i:G[i][1]; N=lambda i:G[i][2]
    X=I(m+1,5*m); Y=I(7*m+3,9*m+3)
    eq('Q outX',O(0)|O(1)|O(2)|O(3),X,m); eq('Q outY',set().union(*[O(i) for i in range(4,9)]),Y,m)
    # outer groups disjoint
    assert sum(len(O(i)) for i in range(9))==6*m+1==len(X|Y)
    eq('Q d L1',D(0),I(8*m+4,9*m+3),m); eq('Q d L2',D(1),I(7*m+3,8*m+3),m)
    eq('Q d L7',D(6),{m+1},m); eq('Q dL4',D(3),I(m+2,2*m+1),m); eq('Q dL3',D(2),I(2*m+2,3*m),m)
    eq('Q dL6',D(5),{3*m+1},m); eq('Q dL8',D(7),I(3*m+2,4*m),m); eq('Q dL9',D(8),{4*m+1},m); eq('Q dL5',D(4),I(4*m+2,5*m),m)
    allD=[z for i in range(9) for z in D(i)]
    assert len(allD)==len(set(allD)); eq('Q dtotal',set(allD),X|Y,m)
    # inners
    eq('Q in L2uL1',set(N(1))|set(N(0)),I(9*m+4,11*m+4),m)
    assert len(set(N(1))|set(N(0)))==len(N(1))+len(N(0))
    eq('Q in L2',set(N(1)),set(range(9*m+4,11*m+5,2)),m); eq('Q in L1',set(N(0)),set(range(9*m+5,11*m+4,2)),m)
    eq('Q in L5',set(N(4)),set(range(11*m+5,13*m+2,2)),m); eq('Q in L8',set(N(7)),set(range(11*m+6,13*m+3,2)),m)
    eq('Q in L5u8',set(N(4))|set(N(7)),I(11*m+5,13*m+2),m)
    eq('Q in L4',set(N(3)),set(range(5*m+3,7*m+2,2)),m); eq('Q in L3',set(N(2)),set(range(5*m+4,7*m+1,2)),m)
    eq('Q in L3u4',set(N(2))|set(N(3)),I(5*m+3,7*m+1),m)
    eq('Q in singles',{N(5)[0],N(8)[0],N(6)[0]},{5*m+1,5*m+2,7*m+2},m)
    Z1=I(5*m+1,7*m+2);Z2=I(9*m+4,13*m+2)
    allN=[z for i in range(9) for z in N(i)]
    assert len(allN)==len(set(allN)); eq('Q Z',set(allN),Z1|Z2,m)
    eq('Q whole',X|Z1|Y|Z2,I(m+1,13*m+2),m)
    assert len(X|Z1|Y|Z2)==len(X)+len(Z1)+len(Y)+len(Z2)==12*m+2
    # difference inequalities
    assert 3*m+1<5*m+1 and m+1<7*m+2 and 4*m+1<5*m+2
    if m>=3:
        R=rows_P(m); G=[grp(R,i,m) for i in range(12)]
        X=I(m+1,5*m-2); Y=I(7*m+2,9*m+2)
        eq('P outX',set().union(*[O(i) for i in range(4)]) if False else G[0][0]|G[1][0]|G[2][0]|G[3][0],X,m)
        eq('P outY',set().union(*[G[i][0] for i in range(4,12)]),Y,m)
        eq('P dL1',G[0][1],I(8*m+3,9*m+2),m); eq('P dL2',G[1][1],I(7*m+2,8*m+2),m)
        eq('P d7',G[6][1],{m+1},m); eq('P d4',G[3][1],I(m+2,2*m-1),m); eq('P d5',G[4][1],{2*m},m)
        eq('P d12',G[11][1],{2*m+1},m); eq('P d3',G[2][1],I(2*m+2,3*m),m); eq('P d8',G[7][1],{3*m+1},m)
        eq('P d9',G[8][1],I(3*m+2,4*m-1),m); eq('P d11',G[10][1],{4*m},m); eq('P d10',G[9][1],{4*m+1},m); eq('P d6',G[5][1],I(4*m+2,5*m-2),m)
        allD=[z for g in G for z in g[1]]; assert len(allD)==len(set(allD)); eq('P dtot',set(allD),X|Y,m)
        eq('P in L2',set(G[1][2]),set(range(9*m+3,11*m+4,2)),m); eq('P in L1',set(G[0][2]),set(range(9*m+4,11*m+3,2)),m)
        eq('P in L1u2',set(G[0][2])|set(G[1][2]),I(9*m+3,11*m+3),m)
        eq('P in L9',set(G[8][2]),set(range(11*m+4,13*m-1,2)),m); eq('P in L6',set(G[5][2]),set(range(11*m+5,13*m-2,2)),m)
        eq('P in L6u9',set(G[8][2])|set(G[5][2]),I(11*m+4,13*m-2),m)
        eq('P in L4',set(G[3][2]),set(range(5*m+3,7*m-2,2)),m); eq('P in L3',set(G[2][2]),set(range(5*m+4,7*m+1,2)),m)
        eq('P in L3u4',set(G[2][2])|set(G[3][2]),I(5*m+3,7*m-2)|{7*m},m)
        eq('P singles',{G[9][2][0],G[7][2][0],G[10][2][0],G[4][2][0],G[6][2][0],G[11][2][0]},{5*m-1,5*m,5*m+1,5*m+2,7*m-1,7*m+1},m)
        Z1=I(5*m-1,7*m+1);Z2=I(9*m+3,13*m-2)
        allN=[z for g in G for z in g[2]]; assert len(allN)==len(set(allN)); eq('P Z',set(allN),Z1|Z2,m)
        eq('P whole',X|Z1|Y|Z2,I(m+1,13*m-2),m)
        assert len(X|Z1|Y|Z2)==len(X)+len(Z1)+len(Y)+len(Z2)
        assert 2*m<5*m+2 and m+1<7*m-1 and 3*m+1<5*m and 4*m<5*m+1 and 2*m+1<7*m+1
        assert (4*m+1<5*m-1)==(m>2)
        # sizes
        assert len(X)==4*m-2 and len(Y)==2*m+1
print('mismatches:',bad[:20],len(bad))
