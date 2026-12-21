# stars.py NMAX J: v with J spares, a stem of s >= 0 bare dots, then u with i <= 2 leaves and stars of a <= b (<= c) leaves, up to NMAX dots, bracket strings
import sys
N,J=int(sys.argv[1]),int(sys.argv[2]);st=lambda a:'('+'()'*a+')'
for s in range(0,5):
    for i in range(0,3):
        for a in range(1,N):
            for b in range(a,N):
                for c in [0]+list(range(b,min(N,b+6))):
                    n=1+J+s+1+i+1+a+1+b+(c+1 if c else 0)
                    if n>N: break
                    if n<N-3: continue
                    print('('+'()'*J+'('*s+'('+st(b)+st(a)+(st(c) if c else '')+'()'*i+')'+')'*s+')')
