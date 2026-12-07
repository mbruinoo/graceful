import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'.'); sys.path.insert(0,'../explore/windowlast')
from mychk import chk
# my own typing of tables. row = (type, outer_lo, outer_hi, dfun(x) , innerfun(x)); type 's' inner=o+d, 'd' inner=o-d
def rows_Q(m):
    return [
     ('s',m+1,2*m,lambda x:x+7*m+3,lambda x:2*x+7*m+3),
     ('s',2*m+1,3*m+1,lambda x:x+5*m+2,lambda x:2*x+5*m+2),
     ('s',3*m+2,4*m,lambda x:x-m,lambda x:2*x-m),
     ('s',4*m+1,5*m,lambda x:x-3*m+1,lambda x:2*x-3*m+1),
     ('s',7*m+3,8*m+1,lambda y:y-3*m-1,lambda y:2*y-3*m-1),
     ('d',8*m+2,8*m+2,lambda y:3*m+1,lambda y:5*m+1),
     ('d',8*m+3,8*m+3,lambda y:m+1,lambda y:7*m+2),
     ('s',8*m+4,9*m+2,lambda y:y-5*m-2,lambda y:2*y-5*m-2),
     ('d',9*m+3,9*m+3,lambda y:4*m+1,lambda y:5*m+2),
    ]
def rows_P(m):
    return [
     ('s',m+1,2*m,lambda x:x+7*m+2,lambda x:2*x+7*m+2),
     ('s',2*m+1,3*m+1,lambda x:x+5*m+1,lambda x:2*x+5*m+1),
     ('s',3*m+2,4*m,lambda x:x-m,lambda x:2*x-m),
     ('s',4*m+1,5*m-2,lambda x:x-3*m+1,lambda x:2*x-3*m+1),
     ('d',7*m+2,7*m+2,lambda y:2*m,lambda y:5*m+2),
     ('s',7*m+3,8*m-1,lambda y:y-3*m-1,lambda y:2*y-3*m-1),
     ('d',8*m,8*m,lambda y:m+1,lambda y:7*m-1),
     ('d',8*m+1,8*m+1,lambda y:3*m+1,lambda y:5*m),
     ('s',8*m+2,9*m-1,lambda y:y-5*m,lambda y:2*y-5*m),
     ('d',9*m,9*m,lambda y:4*m+1,lambda y:5*m-1),
     ('d',9*m+1,9*m+1,lambda y:4*m,lambda y:5*m+1),
     ('d',9*m+2,9*m+2,lambda y:2*m+1,lambda y:7*m+1),
    ]
def build(rows):
    legs=[];typeerr=[]
    for t,lo,hi,df,inf in rows:
        for x in range(lo,hi+1):
            d=df(x);i=inf(x)
            if t=='s' and i!=x+d: typeerr.append((t,x))
            if t=='d' and i!=x-d: typeerr.append((t,x))
            legs.append((i,x))
    return legs,typeerr
if __name__=='__main__':
    import famq,famp
    bq=bp=0;te=0;dq=dp=0
    for m in range(1,1001):
        L,e=build(rows_Q(m)); te+=len(e)
        if not chk(m,6*m+1,L)[0]: bq+=1
        if sorted(L)!=sorted(famq.Q_legs(m)): dq+=1
        if m>=3:
            L,e=build(rows_P(m)); te+=len(e)
            if not chk(m,6*m-1,L)[0]: bp+=1
            if sorted(L)!=sorted(famp.P_legs(m)): dp+=1
    print('Q fails',bq,'P fails',bp,'type errors',te,'diff vs famq',dq,'diff vs famp',dp)
    print('P at m=1,2:',[chk(m,6*m-1,build(rows_P(m))[0]) for m in (1,2)])
