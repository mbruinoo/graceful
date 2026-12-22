# trees with several equal hubs: v with D stars of the given leaf counts, one of them short by one; v on stems
B=lambda k,*s:"("+"".join(s)+"()"*k+")"
import itertools
for k in range(1,5):
    print(B(0,B(2),B(2),B(k)) if k<3 else B(1,B(k),B(k),B(k-1)))
    print(B(k,B(0,B(k)),B(0,B(k)))); print(B(k,B(1,B(k)),B(k))); print(B(k,B(1,B(k)),B(1)))
    print(B(k,B(1,B(1,B(k))))); print(B(k,B(0,B(1,B(k))))); print(B(k,B(k,B(1,B(k)))))
