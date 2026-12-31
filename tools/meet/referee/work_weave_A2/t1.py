from build8 import *
import time,sys
def go(*a,**k):
    t=time.time()
    try: r=build(*a,**k)
    except (AssertionError,SystemExit) as e: r=0;print('STOP',[l for *_,l in a[0]],a[1:],repr(e),flush=True)
    return r
if __name__=='__main__':
    HS=lambda b,*l:[(0,1,b),(0,2,l[0]),(0,3,l[1]),(1,4,l[2]),(1,5,l[3])]
    go(SP(90000,90000,90000),3,1,300)
    go(SP(30001,30000,400001),3,2,300)
    go(SP(12001,12000,600001),3,2,250)
    go(HS(300000,20001,20000,20001,20001),3,3,250)
    go(HS(300001,20000,20001,20000,20001),3,4,250)
    go(HS(20001,20000,300001,20000,20001),3,5,250)
