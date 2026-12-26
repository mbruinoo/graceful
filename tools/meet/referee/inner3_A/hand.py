"""Real words for the contexts lemma H (edges.cpp) leaves open: long left part, 6 leafed steps, v, all leafed on the right; t within 14 of |X| (nodes left of v's step).  hand.py SCALE -> "word v lf t" """
import random,sys
S=int(sys.argv[1]); g=random.Random(S)
ctx=["0100101100111111","1100101100111111","0010101100111111","1010101100111111","0110110100111111","0011001011111110"]
for c in ctx:
  for left in ("01","10","1","011","001"):
    for ln in (S,S+1):
      p=(left*S)[:ln]
      if "000" in p+c: continue
      a=p+c; X=sum(1+(q=='1') for q in a)
      for v0 in "01":
        w=a+v0+"1"*(int(1.6*X)+g.randint(0,3))
        for w in ({w,w+"0"}):
          v=len(a)
          for lf in ((0,1) if v0=="1" else (0,)):
            R=sum(((i-v-lf)%2==0)+(q=='1' and (i+1-v-lf)%2==0) for i,q in enumerate(w))
            for d in range(-14,15,2 if S>200 else 1):
              t=X+d
              if 0<=t<=(R-1)//2: print(w,v,lf,t)
