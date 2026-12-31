from run import *
show("path7",[[1],[1]],M=20,L0=60)
show("star",[[] for i in range(3000)],M=20,L0=60)
show("equal",[[3]*4 for i in range(1000)],M=20,L0=60)
show("one kid with nearly all leaves",[[50000],[1,1]]+[[1]]*3,M=20,L0=60)
show("huge kid among many hubs",[[60000]]+mixed(700,3),M=30,L0=200)
show("hub with nearly all",[[int(x) for x in np.random.default_rng(1).integers(1,12,8000)]]+mixed(700,3),M=30,L0=200)
show("all W varied",[[0,1,1,900,3,3]+[7]*50,[5000],[],[2]*400,[0]*100],M=30,L0=200)
for sz,H,M in (((200,500),700,30),((1,16),2500,30),((1,16),6000,30),((1,16),2500,100),((200,400),2500,30)):
    h=mixed(H,5,sizes=sz)
    show("size%s H%d"%(sz,H),h,M=M,L0=200)
h=mixed(1500,3); show("base",h,M=60,L0=200); show("ctrl halfshare",h,M=60,L0=200,halfshare=True); show("ctrl unordered(sorted by mass)",sorted(h,key=sum),M=60,L0=200,ordered=False)
