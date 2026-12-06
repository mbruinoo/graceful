import itertools
from ff2_build import GAD
def Q(O):
    return [x for b in O for x in range(-b,b+1) if x]
def halve_build(kind,Oh):
    O=tuple(2*x for x in Oh); rho2=GAD[(kind,Oh)]       # jumps of rho2 = 2Q(Oh) = Y2
    # Y1 = concat of reversals R_{2c} on consecutive blocks, size sum(O)=D/2... same size as rho2
    rho1=[];off=0
    for b in O:
        rho1+=[off+b+1-x+0 for x in range(1,b+1)]; off+=b
    # sizes: |Y1| = sum O ; |rho2| = 2*sum(Oh)=sum O
    n=len(rho1); assert n==len(rho2)
    out=[0]*(2*n)
    for i in range(1,n+1):
        out[2*i-2]=2*rho1[i-1]-1; out[2*i-1]=2*rho2[i-1]
    return O,out
ok=0;tot=0
for (kind,Oh),_ in list(GAD.items()):
    if max(Oh)>8 or (kind=='L' and Oh==(1,1,1)): continue
    O,rho=halve_build(kind,Oh); D=len(rho)
    tot+=1
    ok+= sorted(rho)==list(range(1,D+1)) and sorted(rho[i]-i-1 for i in range(D))==sorted(2*x for x in Q(O))
print('halving: built JM for 2Q(2*O) from gadget O',ok,'/',tot)
# L(1,1,1) exhaustive: not a gadget
O=(1,1,1); D=6; target=sorted(2*x for x in Q(O)); found=False
for p in itertools.permutations(range(1,D+1)):
    if sorted(p[i]-i-1 for i in range(D))==target: found=True;break
print('L(1,1,1) gadget?',found)
