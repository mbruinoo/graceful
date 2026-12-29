# Control: a right labelling with the places of two nodes of one colour exchanged must be refused by the tester.
import random, check as c
for s in range(1,21):
    random.seed(s)
    X=c.arm_with_tail(6,60);Y=c.stretch(26,60)
    b=c.anyend(Y,c.cnt(Y,0)//2) if s%2 else c.anyend(X[6:],3)
    c.test(b)
    nb=lambda v:sorted([y for x,y in b[2] if x==v]+[x for x,y in b[2] if y==v])
    while True:                                  # not two leaves on one node: exchanging those changes nothing
        i,j=random.sample([v for v in range(len(b[0])) if b[0][v]==0],2)
        if nb(i)!=nb(j):break
    b[1][i],b[1][j]=b[1][j],b[1][i]
    try:c.test(b)
    except AssertionError:continue
    raise SystemExit(f'DAMAGE NOT NOTICED, seed {s}')
print('20 damaged labellings, all refused')
