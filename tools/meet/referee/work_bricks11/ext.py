# referee A: 43.9 deep arms, very unequal lengths, and the edge o(X)=r(Y)+2 / +3
import random,sys,time
import t439
from common import *
orig=random.choice
def run(nx,ny,seeds):
    res={}
    def ch(seq):
        if seq==[36,36,39,45,60,75]: return nx
        if seq==['deep','deep','lob']: return 'deep'
        if seq==[22,25,30,45,70,100]: return ny
        return orig(seq)
    random.choice=ch
    for s in seeds:
        try:
            for c,ok,dg,n in t439.three(s):
                r=res.setdefault((c,dg),[0,0]);r[0 if ok else 1]+=1
        except PieceFail: res['fail']=res.get('fail',0)+1
    random.choice=orig
    print((nx,ny),res,flush=True)
run(36,26,range(40)); run(60,48,range(40)); run(150,22,range(8)); run(36,130,range(8))
