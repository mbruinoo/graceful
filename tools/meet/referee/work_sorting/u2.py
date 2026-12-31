for r in (2.52,2.56,2.62):
    run('3 leaves, seam p=0/1, r=%s'%r,spider([1,0,1]),2,5,dict(s=13,D=440,R=200000,ratio={0:(r,0),1:(r,0)}))
run('3 leaves at the text width w=729',spider([1,0,1]),2,6,dict(s=13,D=540,R=80000,ratio={0:(1.5,0),1:(3.25,0)}))
