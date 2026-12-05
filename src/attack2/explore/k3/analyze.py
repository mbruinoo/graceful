import collections,sys
from classify import parse
def edges(c,st):
    E=[]
    for mid,hub,lv in st:
        E.append(('c',c,'mid',mid)); E.append(('mid',mid,'hub',hub))
        for x in lv: E.append(('hub',hub,'leaf',x))
    return E
def maxruns(c,st,m):
    E=sorted(edges(c,st),key=lambda e:-abs(e[1]-e[3]))
    used=set(); mr=0
    for e in E:
        used|={e[1],e[3]}
        free=[x for x in range(m+1) if x not in used]
        r=sum(1 for i,x in enumerate(free) if i==0 or free[i-1]!=x-1)
        mr=max(mr,r)
    return mr
def natural(c,st,m,M):
    # hub at 0, its leaves at m..m-M+1, its mid at m-M, centre at 1
    for mid,hub,lv in st:
        if hub==0 and sorted(lv)==list(range(m-M+1,m+1)) and mid==m-M and c==1: return True
    return False
def who(c,st,x):
    if c==x: return 'centre'
    for mid,hub,lv in st:
        if mid==x: return 'mid'
        if hub==x: return 'hub'
        if x in lv: return 'leaf'
def main():
  for M in range(1,11):
      m=3*M+6; tab=collections.Counter(); runs=collections.Counter(); nat=0; cpos=collections.Counter()
      sols=[parse(l) for l in open(f'sol{M}.txt')]
      for c,st in sols:
          tab[(who(c,st,0),who(c,st,m))]+=1
          nat+=natural(c,st,m,M)
          if M<=8: runs[maxruns(c,st,m)]+=1
      print(f'M={M} total={len(sols)} natural={nat} maxruns={dict(sorted(runs.items()))}')
      print('   ',dict(tab))

if __name__=="__main__": main()
