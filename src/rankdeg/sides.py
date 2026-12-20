"""Side conditions.  Profiles delta_0..delta_m (delta_i >= 0, sum 2m) -> b_j = sum_{i>j}(delta_i - 1).
(1) b nonincreasing with 0 <= b <= m-1  <=>  delta positive.   (2) Profiles with some zero slot that pass
Erdos-Gallai but have no bracket vector: count and smallest.  (3) The Toeplitz-hard example 4,3,3,2,2,1,1.
python3 sides.py m_max"""
import sys, itertools
from explore import realised, eg
def comps(total,parts):
    if parts==1: yield (total,); return
    for x in range(total+1):
        for r in comps(total-x,parts-1): yield (x,)+r
for m in range(2,int(sys.argv[1])+1):
    R=realised(m); pos_ok=pos_tot=z_pass=z_bad=0; first=None
    for delta in comps(2*m,m+1):
        b=tuple(sum(delta[i]-1 for i in range(j+1,m+1)) for j in range(m))
        graphical = min(b)>=0 and max(b)<=m-1 and eg(b)
        sorted_ok = all(b[k]>=b[k+1] for k in range(m-1)) and min(b)>=0 and max(b)<=m-1
        if min(delta)>=1:
            assert sorted_ok
            pos_tot+=1; pos_ok+= graphical and (b in R)
            assert graphical == (b in R)
        else:
            assert not (sorted_ok and delta[0]>=1 and delta[-1]>=1 and min(delta[1:-1])>=1)
            if graphical:
                z_pass+=1
                if b not in R:
                    z_bad+=1; first=first or (delta,b)
    print('m=%d (K=%d dots): positive profiles %d, realised %d | profiles with a zero passing EG %d, of which no bracket vector %d; first %s'%(m,m+1,pos_tot,pos_ok,z_pass,z_bad,first))
b=(4,3,3,2,2,1,1); R=realised(7)
print('4,3,3,2,2,1,1 shift-closed realisations (t_1..t_6):',R[b])
print('perfect matching 1^6:',realised(6)[(1,)*6],' 1^8 unique?',len(realised(8)[(1,)*8]))
