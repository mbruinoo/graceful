"""long lines from the end of the base tower: long.py b SIZE"""
import sys; from ring import *
b,size=int(sys.argv[1]),int(sys.argv[2]); L=base_line(b); T=read_cert(b//2); leg=[('a',i) for i in range(1,sum(x[0]=='a' for x in L.par)+1)]
for k,(o,w) in enumerate(T[:-1]):
    try:
        if find_core(L,leg,len(w))[:2]==(w,b//2): break
    except AssertionError: pass
st={}; E=play(L,leg,T,b//2,size,k0=k,extra=len(L.par)+2,stats=st); print('legs',size-2-b,b,1,st)
