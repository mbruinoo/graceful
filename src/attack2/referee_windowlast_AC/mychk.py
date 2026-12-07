import sys; sys.dont_write_bytecode=True
def chk(m,k,legs):
    """legs: (inner,outer). returns (ok,why)"""
    if len(legs)!=k: return False,'count'
    R=set(range(m+1,m+2*k+1))
    labs=[z for i,o in legs for z in (i,o)]
    if len(labs)!=2*k or set(labs)!=R: return False,'labels'
    nums=[z for i,o in legs for z in (i,abs(i-o))]
    if len(set(nums))!=2*k or set(nums)!=R: return False,'numbers'
    for i,o in legs:
        if not abs(i-o)<i: return False,'d<inner'
    return True,'ok'
