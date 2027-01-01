for s,q in (("5 6 2 8 4 7 0 3 1",4),("14 12 15 16 11 17 10 24 25 23 26 7 8 13 21 19 5 22 20 18 3 9 2 6 4 0 1",13)):
    t=list(map(int,s.split())); n=len(t)
    print(n, sorted(t)==list(range(n)), t[q]==q, sorted(i+t[i] for i in range(n))==list(range(q,3*q+1)))
