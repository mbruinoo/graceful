from run import *
for M,H in ((30,700),(60,1500)):
    h=mixed(H,3)
    show("mixed%d"%H,h,M=M,L0=200)
    for k in ["shift_on","border_on","filling"]:
        show("ctrl "+k,h,M=M,L0=200,**{k:False})
