from fluid import solve
for k in 1,2,3:
    for N in 40,80: print("bushy, up to two children anywhere, deg v 3: k",k,"nodes",N+1,"overflow",round(solve(N,k,3,2)[0],4),flush=True)
