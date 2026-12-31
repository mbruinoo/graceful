from run import *
h=lay(400,1,0)
show("uneven400",h,M=20,L0=60)
for k in ["shift_on","border_on","ordered","filling"]:
    show("ctrl "+k,h,M=20,L0=60,**{k:False})
show("ctrl halfshare",h,M=20,L0=60,halfshare=True)
