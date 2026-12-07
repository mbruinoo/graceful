from hole_cpsat import solve
for m in range(1,9):
    r=[(k,solve(m,k)[0]) for k in range(max(1,2*m-1),2*m+1)]
    print('m',m,'k<2m+1 :',r,flush=True)
print('tightness of D: first hole k per m (k=4m+3..):')
for m in range(1,4):
    for k in range(4*m+3,4*m+9):
        top=m+2*k; hit=None
        for h in range(m+1,top):
            for j in range(2*h+1,k+1):
                if h+2*j>top: break
                if solve(m,k,h,j)[0]=='SAT': hit=(h,j); break
            if hit: break
        print(' m',m,'k',k,'hole',hit,flush=True)
        if hit: break
