"""Reader B, INNER, section 7: for t < 900, from how many nodes on is every case covered. Prints L (one side of v is 'long' from L nodes on) and the least n that suffices."""
def mu(m): return 26*m//100-3 if m>=39 else 4
def L(t): m=3*(t-7 if t>=49 else t)+1; return 33+m+3*(mu(m)+25)+1       # c >= 7 is used from t = 49 on, else c >= 0
def need(t):
    a=L(t)-1                                                            # nodes of the short side, at most
    if t>=28: m=3*(t-7)+1; return a+(m+36)+max(2*mu(m)+2+a+36,18)+1     # short side + (v's step up to the later cut) + Y*, plus one
    m=3*t+1; x=(2*a+1)//3; return a+(m+34)+3*(mu(m)+2+23+x)+1+1
if __name__=='__main__':
    for a,b in ((0,27),(28,48),(49,799),(800,899)):
        w=max(range(a,b+1),key=need); print('t = %d to %d: L at most %d, n >= %d suffices (worst t = %d)'%(a,b,max(map(L,range(a,b+1))),need(w),w))
