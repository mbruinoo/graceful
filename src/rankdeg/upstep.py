"""Downward induction in the majorisation order.  For every nonincreasing graphical b that is not threshold
(not maximal), is there an up-neighbour c = b + e_i - e_j (i<j, c nonincreasing, graphical) and realisations
t of c, t' of b with L1 distance 2 (one rod one shorter, one rod one longer)?   python3 upstep.py M"""
import sys, itertools
from explore import realised, eg
def ups(b):
    M=len(b)
    for i in range(M):
        for j in range(i+1,M):
            c=list(b); c[i]+=1; c[j]-=1; c=tuple(c)
            if c[j]>=0 and all(c[k]>=c[k+1] for k in range(M-1)) and eg(c): yield c
def main():
  for M in range(3,int(sys.argv[1])+1):
      R=realised(M); top=0; ok=0; bad=[]
      for b in R:
          if not all(b[k]>=b[k+1] for k in range(M-1)): continue
          U=list(ups(b))
          if not U: top+=1; continue
          if any(sum(abs(x-y) for x,y in zip(t,tp))==2 for c in U for t in R[c] for tp in R[b]): ok+=1
          else: bad.append(b)
      print(M,'maximal (threshold)',top,'non-maximal with a distance-2 up-step',ok,'without',len(bad),bad[:4])

if __name__=='__main__': main()
