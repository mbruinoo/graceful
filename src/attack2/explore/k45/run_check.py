import sys
from check import labelling,is_growth
import formulas
name=sys.argv[1]; K=int(sys.argv[2]); Ms=eval(sys.argv[3])
F=getattr(formulas,name); bad=[]
for M in Ms:
    c,st=F(M); ok,msg=is_growth(K,M,labelling(K,M,st,c))
    if not ok: bad.append((M,msg))
print(name,'checked M in',Ms[0],'..',Ms[-1],'count',len(Ms),'failures',bad[:5])
