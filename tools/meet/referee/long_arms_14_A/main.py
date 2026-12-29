from ref14 import *
run(extreme(),label='extreme w\'=w')
run(extreme(),wp=Q(1,1),n=0,label='extreme again n=0')
run(extreme(),wp=Q(1,4),label="extreme N parent w/4")
run(rnd(300,5),n=60,label='random')
# full grid at the smallest sizes
for X,Y,S in [(Q(164+56),Q(164),Q(16)),(Q(164+164-56),Q(164),Q(16))]:
    st={}; miss=[]; k=0
    total=X+Y+4+S+1; z=Q(12)
    while z<=total-2:
        if not any(a<z<b for a,b in windows(X,Y,S)):
            k+=1
            if not covered(X,Y,S,z,w,st): miss.append(z)
        z+=Q(1,20)
    print('grid',int(X),int(Y),int(S),'asked',k,'missed',len(miss),[float(a) for a in miss[:5]])
print('--- controls')
ex=extreme()
run(ex,drop='in-',n=50,label='no inside row')
run(ex,drop='R3',n=50,label='no R3')
run([(Q(164+8),Q(164),Q(16)),(Q(500+50),Q(500),Q(40))],n=300,label='D<S')
run([(Q(164+150),Q(164),Q(16))],n=300,label='D>Y-S')
run([(Q(80+56),Q(80),Q(16))],n=300,label='Y too small')
