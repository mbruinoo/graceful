# fam.py NAME ARGS: families of rooted trees (T, v), v on the outside bracket
import sys,itertools
def leg(k):return '('*k+')'*k
def star(k):return '('+'()'*k+')'
def tree(*b):return '('+''.join(b)+')'
def stem(k,x):return '('*k+x+')'*k
if __name__=='__main__':
    f,*a=sys.argv[1:];a=list(map(int,a))
    if f=='paths':
        for i in range(1,(a[0]-1)//2+1):print(tree(leg(i),leg(a[0]-1-i)))
    L=lambda *x:tree(*map(leg,x))
    # u[1,b]: a dot whose two branches cannot give it label 0 for some b (section 4: degree one less than the largest)
    u=lambda *b:tree(*[star(x) for x in b])
    if f=='minus':     # v of degree D with D-1 or fewer spares and one or more bad branches
        for D in range(3,6):
            pool=[u(1,2),u(1,1),u(1,3) if D>=4 else star(2),star(D-1),star(1),leg(1),stem(1,u(1,2)),u(2,2)]
            for c in itertools.combinations_with_replacement(range(len(pool)),D):
                t=tree(*[pool[i] for i in c])
                if t.count('(')<=a[0]:print(t)
    if f=='hubs':      # v with hubs, all of degree up to D
        for D in range(2,7):
            for c in itertools.combinations_with_replacement(range(D),D):
                t=tree(*[star(x) for x in c])
                if a[0]<=t.count('(')<=a[1]:print(t)
    if f=='legs':
        for D in range(3,8):
            for x in range(1,9):
                for y in range(1,9):
                    for j in range(0,D+1):
                        t=tree(*[leg(x)]*j+[leg(y)]*(D-j))
                        if a[0]<=t.count('(')<=a[1]:print(t)
    if f=='combs':     # v is a dot of a comb (one tooth of t dots on every spine dot); v at place i of k
        for k in range(3,12):
            for t in range(1,4):
                def c(m):return '' if m==0 else '('+leg(t)+c(m-1)+')'
                for i in range((k+1)//2):
                    s='('+leg(t)+c(i)+c(k-1-i)+')'
                    if a[0]<=s.count('(')<=a[1]:print(s)
    if f=='far':       # unique dot of largest degree D (D-1 spares, or D-2 and a leg), at the end of a stem to a tree of degree D-1 dots
        for D in range(3,7):
            H=[star(D-2),u(*[1]*(D-2)),u(*[2]*(D-2)),u(*([1]*(D-3)+[2])),tree(star(D-2),*[leg(1)]*(D-3)),tree(*[star(D-2)]*(D-2)),leg(4),tree(leg(3),*[leg(2)]*(D-3))]
            for h in H:
                for k in range(0,8):
                    for q in ([leg(1)]*(D-1),[leg(1)]*(D-2)+[leg(3)],[leg(2)]*(D-1),[star(D-2)]*(D-1),[leg(3)]*(D-1)):
                        t=tree(*q,stem(k,h))
                        if a[0]<=t.count('(')<=a[1]:print(t)
