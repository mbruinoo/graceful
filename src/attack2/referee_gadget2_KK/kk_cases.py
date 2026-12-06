from kk_gadget import *
def chk(r,p,q):
    try: return jumps(r)==Fms(p,q)
    except Exception as e: return False
res={}
# each case independently over its full stated range
res['mult3 t=2q, q=1..150']=sum(chk(mult3(2*q,1),2*q,q) for q in range(1,151)),150
res['mult3 t=2q-1, q=1..150']=sum(chk(mult3(2*q-1,2),2*q-1,q) for q in range(1,151)),150
res['q1 even k=0..150']=sum(chk(q1_even(k),2*k+2,1) for k in range(0,151)),151
res['q1 odd k=1..150']=sum(chk(q1_odd(k),2*k+1,1) for k in range(1,151)),150
res['holechain q=1..150']=sum(chk(holechain(q),2*q-2,q) for q in range(1,151)),150
res['shuffle q=p p=1..150']=sum(chk(shuffle_P(2*p),p,p) for p in range(1,151)),150
res['shuffle q=p+1 p=0..150']=sum(chk(shuffle_P(2*p+1),p,p+1) for p in range(0,151)),151
res['reversal p=0 q=1..150']=sum(chk(reversal(2*q),0,q) for q in range(1,151)),150
for k,v in res.items(): print(k,v)
# small-parameter exceptions
try: r=q1_odd(0); print("q1_odd k=0 perm:",r, chk(r,1,1))
except Exception as e: print("q1_odd k=0 error",e)
print("q1_odd k=0 as written -> domain collision at 3k+2=2,3k+3=3 vs x in [2,k+2]=[2,2]")
# alternative check for overlap of q1 even k=0 etc printing perms
for k in range(0,3): print("q1_even",k,q1_even(k)); 
for k in range(1,3): print("q1_odd",k,q1_odd(k))
for q in range(1,4): print("hole",q,holechain(q))
# hole chain at q=1 (p=0): point 1, reversal of [2,2]
# check claim 'every p' for q=1 using dispatch
print([ (p,build_F(p,1)[1], chk(build_F(p,1)[0],p,1)) for p in range(0,12)])
