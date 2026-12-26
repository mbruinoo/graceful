# all endings in which the LAST of the seven letters that is good or heavy is heavy: i heavy, i+1..i* light and bad, b(w_i*)>=q+1, b(w_{i*+1})<=q
import itertools,sys
def nd(l,sp,sd): return (1+(l==2)) if sp==sd else int(l>0)
def legal(w): return not any(r in w for r in("000","111111","202020","020202"))
def cnt(w,s):
    z=[0,0]
    for ch in w:
        for t in(0,1): z[t]+=nd(int(ch),s,t)
        s^=1
    return z
def words(s0,bmax):   # words starting on side s0, ending on side 1, b<=bmax (or empty when s0==0)
    out=[]
    def rec(w,s,a,b):
        if s==0: out.append(w)        # next letter would be on side 0, so the last is on side 1
        for l in range(3):
            x=w+str(l); nb=b+nd(l,s,1)
            if nb<=bmax and legal(x): rec(x,s^1,a+nd(l,s,0),nb)
    rec("",s0,0,0); return out
res=[]
WR={0:words(0,8),1:words(1,8)}
for sI in(0,1):
  for l0 in range(3):
    for k in range(0,7):
      # letters i+1..i*-1 forced, i* free
      base=str(l0); s=sI^1
      for j in range(1,k): base+= '2' if s==0 else '0'; s^=1
      for last in ([''] if k==0 else ['0','1','2']):
        L=base+last
        if not legal(L): continue
        for db in(1,2):
          if nd(l0,sI,1)<db: continue
          for sJ in(0,1):
            for e in itertools.product('012',repeat=2):
              E=''.join(e)
              if E=='00' and 0: continue
              for da in(1,2):
                if nd(int(E[1]),sJ,0)<da: continue
                bL=cnt(L,sI)[1]; bLm=cnt(L[:-1],sI)[1]
                for R in WR[1-sJ]:
                  if not legal(E+R): continue
                  aR,bR=cnt(R,1-sJ)
                  if not(db-bLm+bR>=1 and db-bL+bR<=0): continue
                  ok=True; ra=rb=0; T=E+R
                  for j in range(1,k+1):
                    c=int(L[j-1]); sd=(sI+j-1)&1; ra+=nd(c,sd,0); rb+=nd(c,sd,1)
                    a=da-ra; b=db-rb; t=0; sd=1-sJ
                    while a<1 and t<len(R): a+=nd(int(R[t]),sd,0); b+=nd(int(R[t]),sd,1); sd^=1; t+=1
                    if a<1 or b>0: ok=False;break
                    en=T[t+1]; pr=T[t]; es=1-sd
                    if not(es==0 and a==1 and (en=='2' or (en=='0' and b==0 and pr!='0'))): ok=False;break
                  if ok: res.append((sI,sJ,da,db,L,E,R))
import collections
#c=collections.Counter(sum(cnt(r[6],1-r[1])) for r in res); print(len(res),sorted(c.items())); print(collections.Counter(len(r[4]) for r in res)); print(len({(r[0],r[1],r[2],r[3],r[4],r[6]) for r in res}), max(cnt(r[6],1-r[1])[1] for r in res))
print('\n'.join(' '.join([str(x) for x in r[:6]]+[r[6] or '-']) for r in res))
