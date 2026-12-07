# 2.4 / 2.2(b) on D'(a,b,L): end carries 0 (generic search) iff divisor rule on (a,b).
import subprocess, sys
def rule(a,b):
    mm=a+b+2
    return any(mm%d==0 and any((a==mm//d-2+j or b==mm//d-2+j) for j in range(d) if not(d%2 and j%2)) for d in range(1,mm//2+1))
def Dprime(a,b,L):
    # vertices: 0=w,1=c_a,2=c_b, leaves, path
    E=[(0,1),(0,2)]; n=3
    for _ in range(a): E.append((1,n)); n+=1
    for _ in range(b): E.append((2,n)); n+=1
    prev=0
    for _ in range(L): E.append((prev,n)); prev=n; n+=1
    return n,E,prev   # prev = end v (0 if L=0)
p=subprocess.Popen(['./pin'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
NM=int(sys.argv[1]); bad=0; cnt=0
for n in range(6,NM+1):
  for b in range(1,n):
    for a in range(b,n):
      L=n-(a+b+3)
      if L<0: continue
      nn,E,v=Dprime(a,b,L)
      p.stdin.write(f"{nn} {v} 0 "+" ".join(f"{x} {y}" for x,y in E)+"\n"); p.stdin.flush()
      got=p.stdout.readline().strip()=='1'
      cnt+=1
      if got!=rule(a,b): bad+=1; print("MISMATCH",a,b,L,got)
print("D' cases n<=",NM,":",cnt,"mismatches",bad)
