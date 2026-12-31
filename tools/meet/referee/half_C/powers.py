"""Every comparison of powers on the page, in units of a (exponent = c + k*a, a = 1/320)."""
from fractions import Fraction as F
a=F(1,320); R,w,om=5*a,-8*a,-75*a; th=om+5*R-2*w; rb=om+4*R-w; H=F(1,2); t=H-a
Q=[("rich pieces 1/omega < n^1/4",-om,F(1,4)),("rich steps X/omega < omega S",-om+H+a,om+1-R),("U < omega S",t,om+1-R),
("R w <= 1/8",R+w,0),("intervals omega < w",om,w),("rho-bar -> 0",rb,0),("theta -> 0",th,0),
("(4) omega/w < theta R",om-w,th+R),("(4) rho-bar < theta R",rb,th+R),("(6) zeta R: omega R^2/w",om+2*R-w,0),("(6) zeta R: theta R^2",th+2*R,0),
("(6) omega R^9 < w^3",om+9*R,3*w),("p,q>=0: omega R^3/w < 1/R",om+3*R-w,-R),("(9) second term of d: omega R^4/w < 1",om+4*R-w,0),
("(10) sqrt(delta R) < n^-3a",(th+2*R)/2,-3*a),("(10) wR = n^-3a",w+R,-3*a),("(10) row pieces N n^-3a",H+2*a-3*a,t),
("given: theta X R",th+H+a+R,t),("local contacts eta X",-2*a+H+a,t),("X/h",3*a,t),("U-row: N G/n",H+2*a+om+4*R-w,t),("U-row: N|U|/n",H+2*a+t-1,t),("rounding h log^2",H-2*a,t)]
for s,l,r in Q: print('%-42s slack %6s a  %s'%(s,(r-l)/a,'ok' if l<=r else 'FAILS'))
