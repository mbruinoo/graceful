import sys;sys.path.insert(0,sys.path[0] or '.')
from common import *
bad=0;n=0
for kind,a,w,q,nums in read(sys.argv[1]):
    col,num,E,first,last,cap=tree(kind,w,nums)
    ok=is_sum(col,num,E) and num[last]==col.count(col[last])-1-q
    if kind=='B': ok=ok and num[first]==int(a)
    else: ok=ok and a=='S'
    # and the alpha-labelling itself
    ok=ok and alpha_ok(len(col),E,to_alpha(col,num))
    n+=1;bad+=not ok
print(n,'rows,',bad,'wrong')
