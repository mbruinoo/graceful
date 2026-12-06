import collections
from ff2_build import *
def sizes_for(J,O,z):
    k=(J-1)//2
    f=[sum(1 for b in O if b>=i) for i in range(1,k+1)]
    p=[x+2 for x in f]
    return [2+z]+[x for x in p for _ in (0,1)]
cnt=collections.Counter()
for (kind,O),rho in GAD.items():
    for J in (2*max(O)+1 if max(O)>=2 else 5, 33):
        for z in (0,1,2):
            if kind=='T' and z==0 or kind=='W' and z==0 or kind=='L' or True:
                s=sizes_for(J,list(O),z)
                r=run(J,s)
                cnt[(kind,z,r)]+=1
                if r not in('ok','excluded'): print('FAIL',kind,O,J,z,r)
print(sorted(cnt.items()))
