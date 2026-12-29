# Section 4 at the boundary: each c, o(X) = r(Y)+c-1 and r(Y)+c, smallest X, G, Y; also equal arms X = Y.
import collections
exec(open('trees.py').read().split('done=bad=gave=0')[0].replace("int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);BREAK=len(sys.argv)>4","4,0,11;BREAK=False"))
def start_of(X):return next(X[:k] for k in range(1,7) if X[:k] in TAB)
def smallX():
    while True:
        X=arm_tail6(0)
        if nn(X[6:])<=28:return X
cells=collections.Counter();bad=0;mn=10**9
for c in (1,4):
    for diff in (-1,0):
        while cells[(c,diff)]<60:
            X=smallX();tc=TAB[start_of(X)][0]
            if tc!=c:continue
            for _ in range(300):
                Y=goodword(26,random.choice([0,0,2,4,6]))
                if shape(X)[0].count(1)-shape(Y)[0].count(0)-c==diff:break
            else:continue
            col,E,pl,_=build(goodword(26,0),X,Y);bad+=not is_alpha(col,E,pl);cells[(c,diff)]+=1;mn=min(mn,len(col))
eq=0
while eq<80:
    X=smallX()
    if not good(X):continue
    col,E,pl,_=build(goodword(26,0),X,X);bad+=not is_alpha(col,E,pl);eq+=1;cells[('equal, c',TAB[start_of(X)][0])]+=1
print('boundary (c, o-r-c):',dict(cells),'wrong',bad,'smallest tree',mn)
# section 7: three arms of 75 nodes exactly (or the first size above that a rich word takes)
def exact():
    while True:
        w=rnd(75,0,random.choice([0,1,2,2]))
        if nn(w)<=76:return w
done=bad=0;cc=collections.Counter()
for it in range(200):
    X=exact();Y=X if it%2 else exact();G=exact();c=TAB[start_of(X)][0]
    col,E,pl,endok=build(G,X,Y,it%5);ok=is_alpha(col,E,pl) and endok;done+=ok;bad+=not ok
    d=shape(X)[0].count(1)-shape(Y)[0].count(0)-c
    cc[('c',c,'order',2 if d<0 else 1,'equal' if it%2 else 'unlike')]+=1
print('section 7, arms 75-76: right',done,'wrong',bad,{' '.join(map(str,k)):v for k,v in cc.items()},dict(st))
