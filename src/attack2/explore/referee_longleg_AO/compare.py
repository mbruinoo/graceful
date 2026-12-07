import re,glob
def ranges(xs,top):
    out=[];i=0
    while i<len(xs):
        j=i
        while j+1<len(xs) and xs[j+1]==xs[j]+1: j+=1
        if xs[j]==top: out.append(f"every b>={xs[i]}")
        elif i==j: out.append(str(xs[i]))
        else: out.append(f"{xs[i]}-{xs[j]}")
        i=j+1
    return ", ".join(out)
for f in sorted(glob.glob('r_*.out')+glob.glob('s_*.out')):
    t=open(f).read()
    if not t.strip(): print(f,'(running)'); continue
    mm=re.match(r"m=(\d+) \(([\d ]+), b\) b<=(\d+): no block at([\d ]*) ; timeouts:(.*)",t.strip())
    xs=list(map(int,mm.group(4).split())); top=int(mm.group(3))
    print(f"m={mm.group(1)} ({mm.group(2)}) b<={top}: {ranges(xs,top)} | timeouts:{mm.group(5).strip() or 'none'}")
