"""The two labellings of the piece 1010101010101010 (24 nodes) printed in section 6, checked from the definition."""
W='1010101010101010'
for name,p in (("last spine node on 0","1 3 3 7 5 11 7 14 6 9 4 5 2 1 0 0 4 8 12 15 13 10 6 2"),("last spine node on 15","6 12 4 8 2 4 0 1 1 6 3 10 5 14 7 15 11 7 3 0 2 5 9 13")):
    p=list(map(int,p.split()));L=len(W);side=[i%2 for i in range(L)];E=[(i,i+1) for i in range(L-1)]
    for i in range(L):
        if W[i]=='1': E.append((i,len(side)));side.append(1-i%2)
    A,B=side.count(0),side.count(1)
    assert sorted(p[i] for i in range(24) if side[i]==0)==list(range(A)) and sorted(p[i] for i in range(24) if side[i]==1)==list(range(B))
    assert sorted(p[a]+p[b] for a,b in E)==list(range(23))
    print(name,"sides",A,B,"first spine node on",p[0],"last on",p[L-1],"ok")
