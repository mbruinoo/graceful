from l11 import *
C=cases()
for name,Fc in C.items():
    try: Fc.check()
    except AssertionError as e:
        fit(Fc); name+=" (+fit)"
    sides=[[v for v in range(Fc.n) if Fc.col[v]==i] for i in (0,1)]
    for Xs in (0,1):
        if not sides[Xs] or sum(Fc.deg(v)-2 for v in sides[Xs])+1<0: continue
        t=time.time()
        try:
            info=run(Fc,1000+Xs,side=Xs)
            print("OK  ",name,"X=",Xs,info,round(time.time()-t,1),flush=True)
        except Exception as e:
            print("FAIL",name,"X=",Xs,type(e).__name__,str(e.args)[:200],flush=True)
