# copies of rows in every digit block (section 6), supply (section 4), constants of sections 3-5, heights, Corollary-free counts.
from math import log,sqrt
from l15 import P
up=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)]   # (here, above)
dn=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]   # (here, below)
w=729
for T in range(w//9):
    T1=P(9*T,w)//9; T2=P(9*T1,w)//9
    for tab,(a,b) in ((up,(T1,T)),(dn,(T1,T2))):
        got=sorted((9*a+x)+(9*b+y) for x,y in tab); usual=sorted(p+P(p,w) for p in range(9*(b if tab is up else a),9*(b if tab is up else a)+9))
        assert got==usual,(T,got,usual)
print("exchange table: right in every block of w=729")
# supply: smallest m, all degree D, all leaves one side
bad=[]
for D in range(3,40):
    for j in range(0,6):
        wu=3**j; m=4*D*D*wu
        for mm in range(m,m+3*D):
            B=-(-(mm-1)//(D-1))          # fewest branch nodes
            L=mm-B+1
            if L<B+2 or B<4*D*wu or -(-L//2)<2*D*wu+1: bad.append((D,wu,mm))
print("supply failures",bad[:3])
# first gift x=0 is up to 2R+22h, not 2R+20h; c_i with R=1000h
h=1;R=1000*h
print("c bound", (80*R-2*(R+11*h))/(R+11*h))
# constants
for k in range(5,60):
    assert 4*(40*k*k+2+3)<=161*k*k
    for D in (3,4,10,100):
        for wm in (80,1000,1e6):
            u=243*D+12*D*D*wm; K=40*k*k+2
            h=230*D*D*k**3+27*k*D*D*wm
            ht=u+k*(2*u+K+3)+(13.1*D*D+2*k*D*D)*(K+3)+(2*k+4)*(K+3)
            assert ht<=h,(k,D,wm,ht,h); assert 161*k*k<=h/60
print("height and V ok; 230*.92^3=",230*.92**3,"27*.92*240=",27*.92*240,"240*1002.24=",240*1002.24,"2*240600*5970=",2*240600*5970)
# special strands early in step 2 of first part: centre of degree D with D-1 own leaves + one growing node
for D in (3,4,10): print("D",D,"specials at g=1:",(2*D-1)+(2*D-2),"text's 3*D*g:",3*D)
