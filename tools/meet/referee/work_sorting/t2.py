S=cater(5,[1,0,0,1,1]);run('cat5 eq w243 s40',S,5,dict(thm=11,s=40,D=440,R=200000,wt=wts(len(S),'eq')))
S=spider([1,0,0,1,1]);run('spider5 1:5 w243 s13',S,5,dict(thm=11,s=13,D=440,R=100000,wt=wts(len(S),'u',1)))
S=cater(7,[0,1,1,0,1]);run('cat7 1:5 w243 s13',S,5,dict(thm=11,s=13,D=440,R=150000,wt=wts(len(S),'u',2)))
S=cater(9,[1,0,0,1,1]);run('cat9 eq w243 s13',S,5,dict(thm=11,s=13,D=440,R=150000,wt=wts(len(S),'eq')))
