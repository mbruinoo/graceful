S=cater(6,[1,0,0,1,1]);run('cat6 eq w243',S,5,dict(thm=11,s=13,D=440,R=100000,wt=wts(len(S),'eq')))
S=cater(8,[0,1,0,1,1]);run('cat8 1:5 w243',S,5,dict(thm=11,s=13,D=440,R=150000,wt=wts(len(S),'u',3)))
S=cater(9,[1,0,0,1,1]);run('cat9 1:5 w243',S,5,dict(thm=11,s=13,D=440,R=150000,wt=wts(len(S),'u',4)))
S=cater(9,[1,0,0,1,1]);run('cat9 eq, Lemma 13 rows, s=w-1',S,5,dict(thm=11,s=242,mode='keep',D=440,R=200000,wt=wts(len(S),'eq')))
