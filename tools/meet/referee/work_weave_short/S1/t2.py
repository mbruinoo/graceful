from l11 import *
C=cases(); ok=bad=0
for name,Fc in C.items():
    try: Fc.check()
    except AssertionError: fit(Fc)
    for Xs in (0,1):
        sides=[v for v in range(Fc.n) if Fc.col[v]==Xs]
        if not sides or sum(Fc.deg(v)-2 for v in sides)+1<0: continue
        for seed in range(4):
            try: run(Fc,seed,side=Xs); ok+=1
            except Exception as e: bad+=1; print(name,Xs,seed,type(e).__name__,str(e.args)[:100])
print("small cases, more seeds: ok",ok,"failed",bad,"Lemma10 calls",LEM10['calls'],"retries",LEM10['retry'])
