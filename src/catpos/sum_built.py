import sys,random
n0,n1,k=map(int,sys.argv[1:4]);random.seed(5);S=set()
def nodes(w):return len(w)+w.count('1')
units=['1','10','01','100','010','110','1100','1101','11100','10010']
for n in range(n0,n1+1):
    T=set()
    for a in units:
        for b in units:
            for r in range(0,n,3):
                w=''
                while nodes(w)<r:w+=a
                while nodes(w)<n:w+=b
                for e in('','0','1'):
                    x=w[:-1]+e if e else w
                    if nodes(x)==n and '000' not in x:T.add(x)
    import subprocess
    T=set(random.sample(sorted(T),min(len(T),k)))
    T|=set(subprocess.run(['python3','sum_words.py',str(n),str(k),str(n)],capture_output=True,text=True).stdout.split())
    o='1'*(n//2)+('0' if n%2 else '');T|={o,'0'+o[:-1]+('' if n%2 else '0')}
    for _ in range(30): # nearly all leafed
        L=[*'1'*(n//2+3)]
        for i in random.sample(range(len(L)),random.randint(1,4)):L[i]='0'
        w=''.join(L)
        while nodes(w)>n:w=w[:-1]
        if nodes(w)==n and '000' not in w:T.add(w)
    for w in T:
        if nodes(w)==n and '000' not in w:print(w)
