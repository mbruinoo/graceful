import sys; sys.argv=[sys.argv[0],'900']
src=open('famk.py').read().split('FAM=')[0]; exec(src)
for j,K in ((10,3),(8,2)):
    import time; t=time.time(); print('spider %d legs of 2, K=%d:'%(j,K),solve(spider([2]*j),0,K),'%.0fs'%(time.time()-t),flush=True)
