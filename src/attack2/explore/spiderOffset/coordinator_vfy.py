import sys,ast
for line in sys.stdin:
    line=line.strip()
    if line.startswith('[['):
        legs=ast.literal_eval(line); m=sum(map(len,legs)); labs=[x for l in legs for x in l]; ds=[]; ok=True
        for l in legs:
            p=0;pd=10**9
            for x in l:
                d=abs(x-p); ok&=d<pd; ds.append(d); p,pd=x,d
        print('VERIFIED' if sorted(labs)==list(range(1,m+1))==sorted(ds) and ok else 'BAD', [len(l) for l in legs])
    else: print(line[:120])
