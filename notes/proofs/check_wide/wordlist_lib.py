"""shared by wordlist.py and lead.py"""
def cls(w):
    if '000' in w: return False
    z=[i for i in range(1,len(w)-1) if w[i]=='0']
    for O in(0,1):
        if all(sum(1 if i%2==O else -1 for i in z[a:b+1])<=1 for a in range(len(z)) for b in range(a,len(z))): return True
    return False
def tree(w):
    L=len(w);side=[i%2 for i in range(L)];step=list(range(L));E=[(i,i+1) for i in range(L-1)];lf={}
    for i in range(L):
        if w[i]=='1': lf[i]=len(side);E.append((i,len(side)));side.append(1-i%2);step.append(i)
    return L,side,step,E,lf
