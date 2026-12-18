# Rule ZB with explicit block paths: the block path is the zigzag read from its middle end (label h=floor(L/2)
# relative to the block), complemented when L is odd so that this end is on the high side.
import sys,chain
def zz(L,r):
    h=L//2
    if r!=h: return None
    p=[(L-1-i//2) if i%2 else i//2 for i in range(L)]       # 0,L-1,1,L-2,...
    if L%2: p=[L-1-x for x in p]                              # complement for odd L
    p=p[::-1]; assert p[0]==h; return p
chain.alpha_path=zz
for s in sys.argv[1:]:
    legs=[int(x) for x in s.split(',')]; f,msg=chain.build(legs); print(legs,'n=%d'%(sum(legs)+1),msg)
