for r in (1.49,1.5,1.51,2.49,2.51,2.55):
    run('3 leaves r=%s'%r,spider([1,0,1]),2,5,dict(s=13,D=440,R=60000,ratio={0:(r,0),1:(r,2000 if r==2.51 else 0)}))
run('4 leaves spider (deg 4) p=0/1/2',spider([0,1,1,0]),3,5,dict(s=13,D=440,R=80000,ratio={0:(1.5,0),1:(2.5,0),2:(4.5,0)}))
run('4 leaves two deg3, H middle (two parts)',two3([1,0,1,1,0]),0,5,dict(s=13,D=440,R=80000,ratio={1:(2.55,0),2:(1.5,0),3:(6.25,0),4:(1.49,0)}))
run('5 leaves spider (deg 5)',spider([1,1,0,0,1]),4,5,dict(s=13,D=440,R=100000,ratio={0:(1.5,0),1:(2.5,0),2:(2.55,0),3:(6.5,0)}))
