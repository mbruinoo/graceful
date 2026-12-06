import sys
def maj(x):
    n=len(x); a=sorted(x,reverse=True); b=sorted(x)
    s=t=0
    for k in range(1,n+1):
        s+=a[k-1]; t+=b[k-1]
        if s>k*(n-k) or t< -k*(n-k): return False
    return True
if __name__=="__main__":
    for l in sys.stdin:
        f=l.split('\t'); 
        x=list(map(int,f[-1].split()))[1:]
        print(f[0].split()[0], 'MAJ' if maj(x) else 'nomaj', f[-1].strip())
