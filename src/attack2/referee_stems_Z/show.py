from sym import *
def chain(ivs,v0):
    f=lambda p:p[0]*v0+p[1]
    return sorted(ivs,key=lambda t:(f(t[0]),f(t[1])))
for par,T,v0 in (('even',EVEN,5),('odd',ODD,7)):
    print('=====',par)
    for nm,idx in (('leaves',0),('sums(t=(s+1)/2, s=2t-1)',1)):
        iv=[]
        for i,(lo,hi,d) in enumerate(T):
            if nm=='leaves': iv.append((add(lo,d),add(hi,d),i))
            else:
                if d[1]%2==0: continue
                dd=(d[0]//2,(d[1]+1)//2); iv.append((add(lo,dd),add(hi,dd),i))
        print(nm)
        for lo,hi,i in chain(iv,v0): print('  row',i,'[',fmt(lo),',',fmt(hi),']')
    print('hubs rows in order')
    for i,(lo,hi,d) in enumerate(T): print('  row',i,'[',fmt(lo),',',fmt(hi),'] d=',fmt(d), ' sums 2i+d: ',fmt(add(sc(lo,2),d)),'..',fmt(add(sc(hi,2),d)))
