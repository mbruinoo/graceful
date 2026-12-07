import lemmas
fams=[(2,(2,)*6,range(30,66)),(3,(2,)*8,range(30,44)),(2,(2,2,2,2,3),range(20,60)),(1,(2,2,2,3),range(40,120))]
for m,sh,bs in fams:
    before=dict(lemmas.stats); nb=lemmas.run(m,sh,bs)
    print(m,sh,min(bs),max(bs),'blocks',nb,{k:lemmas.stats[k]-before.get(k,0) for k in lemmas.stats},flush=True)
