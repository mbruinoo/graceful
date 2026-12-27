# smallest side carrying a spine end, over words of class D with exactly n nodes, against ceil(n/3) (hand proof in the report)
OWN=(1,1,2,3);OTH=(0,1,1,1)
lv={0:{(0,0,0)}};best={}
for n in range(0,120):
    for (o,s,z) in lv.get(n,()):          # o = nodes on side of the first spine node, s = side of next letter, z = zeros at the end
        for x in range(4):
            if x==0 and z==2: continue
            t=(o+(OWN[x] if s==0 else OTH[x]),1-s,z+1 if x==0 else 0); lv.setdefault(n+x+1,set()).add(t)
    if n: best[n]=min(o for o,_,_ in lv[n])
print("below ceil(n/3):",[n for n in best if best[n]<-(-n//3)],"; at 22,26,41,54:",[best[n] for n in(22,26,41,54)],"; larger than ceil(n/3) at",[n for n in best if best[n]>-(-n//3)][:20])
