"""How large is 'sufficiently large' in case 1 (at most M skeleton edges) of walidelkersh/large-trees-graceful?
Formulas re-typed from the definitions pOf ... nOf of BoundedSkeleton/Class1.lean (read 30 Dec 2026, nothing run).
Prints log10 of the first scales; from the second on only the log of the log is a printable number."""
from math import log10
def scales(M):
    M1=M+1; F=4*M1+4; a=5*(480*M1*F+24*M1)+2; D=5*(2*(480*M1*F+24*M1)+1)
    lK=log10(7500)+2*log10(D)+(a+1)*log10(401)+a*log10(600*D+1)          # log10 K at scale 0
    l1=lK+log10(2*512*M1)+M1*log10(2048)                                   # log10 F_1
    # F_{s+1} is about (600*4800*M1*F_s*401)^(2400*M1*F_s): log10 log10 F_2 = log10 F_1 + log10(2400*M1*(log10 F_1 + log10(...)))
    ll2=l1+log10(2400*M1*(l1+log10(600*4800*M1*401)))
    return F,l1,ll2,M1+1
for M,what in [(1,"paths"),(3,"spiders with 3 legs"),(4,"spiders with 4 legs"),(5,"trees with 4 leaves, two branch nodes"),(9,"trees with 6 leaves, 3 edges at most")]:
    F,l1,ll2,h=scales(M); print(f"M={M:2d} ({what}): F0={F}, F1 = 10^{l1:,.0f}, F2 = 10^(10^{ll2:,.0f}), number of scales {h}")
