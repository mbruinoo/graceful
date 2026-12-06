import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/pk4')
import importlib.util,os
os.chdir('/home/user/graceful/src/attack2/explore/pk4')
spec=importlib.util.spec_from_file_location('pk4','/home/user/graceful/src/attack2/explore/pk4/pk4.py'); pk4=importlib.util.module_from_spec(spec); spec.loader.exec_module(pk4)
sys.path.insert(0,'/home/user/graceful/src/attack2/referee_stems_Z')
from zp import P
n=bad=0
for k in range(6,6000):
    if pk4.classes(k):
        n+=1
        if sorted(P(k))!=sorted(pk4.pairs(k)): bad+=1; print('differ',k)
print(n,bad)
