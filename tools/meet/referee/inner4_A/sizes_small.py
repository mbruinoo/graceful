"""Referee A on INNER4, section 6: t < 900, re-derived. The text adds the failing condition for l = R and l = O although the cut M|Y (and B, X) differs with l.
Here: for the two sides l the pieces X, B, M, Y are X_l, ... ; first the text's count, then an honest one.
Honest: a = nodes before v's step (<= L-1). q_l = end of M. n = (nodes up to q_l) + |Y_l|. Failing l: y_l[1-l] <= mu_l + 1 + (X_l and B_l on side l)."""
def thr(m): return max(4,26*m//100-3)
def text(t):
    M=3*t+1; mu=thr(M); L=max(33+M+3*(mu+25)+1,33+3*24+1); X=L-1
    Y=3*(max(mu+25,23)+(2*X+1)//3)+1 if t<=27 else X+34+2*(mu+2)-1
    return L,X+34+M+Y
def honest(t,tight):
    # M has t-c nodes on R, c >= 7 when t >= 28 (tight); c may be 0 for t <= 27
    r=t-7 if tight and t>=28 else t; M=3*r+1; mu=thr(M); L=max(33+M+3*(mu+25)+1,33+3*24+1); a=L-1
    if t<=27: return L,text(t)[1]
    # B from v's step on: at most 36 nodes (15 on R, 21 on O). Let q be the LATER of the two cuts M|Y and Y* the word after it: Y* lies in both Y_l.
    # both l fail: y_R[O] <= mu+1+p_R[R], y_O[R] <= mu+1+p_O[O], p_l[s] = nodes of side s in X_l and B_l <= (a on side s) + (15 or 21)
    # so |Y*| <= 2 mu + 2 + a + 36, and n = a + (v's step to q) + |Y*| <= a + 36 + M + 2 mu + 2 + a + 36
    return L,(a+36+M)+(2*mu+2+a+36)+1
for name,f in (('text',text),('honest, |M| <= 3t+1',lambda t:honest(t,0)),('honest, |M| <= 3(t-7)+1',lambda t:honest(t,1))):
    r=[f(t) for t in range(900)]; print(name,': L <=',max(x[0] for x in r),' n >=',max(x[1] for x in r))
    r=[f(t) for t in range(880)]; print('    for t < 880: n >=',max(x[1] for x in r))
