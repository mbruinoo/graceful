"""Explicit rule for the spider (L,2,2,2): three short legs start at the three top labels,
their second labels sit just below 2m/3, the long leg spirals over the rest."""
from spiral import spiral, shadow_map
from check import check_deal
def rule3(L):
    m=L+6
    if m%3==0: c=[(2*m-6)//3, 2*m//3, (2*m-9)//3]
    elif m%3==1: c=[(2*m-8)//3, (2*m-2)//3, (2*m-5)//3]
    else: c=[(2*m-1)//3, (2*m-10)//3, (2*m-4)//3]
    short=[[m-2,c[0]],[m-1,c[1]],[m,c[2]]]
    H={v for l in short for v in l}
    return [spiral(m,H)[1:]]+short
if __name__=="__main__":
    import sys
    bad=[L for L in range(3,int(sys.argv[1])+1) if not check_deal(rule3(L),[L,2,2,2])[0]]
    print("rule fails for L in", bad)
