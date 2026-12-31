def cat5(par): return cater(5,par)
S=cater(5,[1,0,0,1,1]);H=2
run('5 leaves, three branch nodes (m=7)',S,H,5,dict(s=13,D=440,R=100000,ratio={i:(r,0) for i,r in zip([i for i in range(7) if i!=H],[1.5,2.56,1.49,6.5,1.51,3.0])}))
