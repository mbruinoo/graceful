"""runthr.py N COUNT: random words with N nodes, bare runs of at most r (one run of exactly r put in): from which share q/n on does joining alone give every place of the far end (near end on 0 or 1)?"""
import sys,random,subprocess,os,re
N,C=int(sys.argv[1]),int(sys.argv[2]); rnd=random.Random(1)
def nodes(w): return len(w)+w.count('1')
def word(r):
    while True:
        w=''; put=rnd.randint(0,N-3*r//2) if N>2*r else 0; done=False
        while nodes(w)<N:
            if not done and nodes(w)>=put: w=w.rstrip('0') or w[:0]; w+='0'*r; done=True
            else: w+='0'*rnd.randint(1,min(r,3) if rnd.random()<.7 else r)
            w+='1'*rnd.randint(1,4)
        while nodes(w)>N: w=w[:-1]
        if nodes(w)==N and max(map(len,re.findall('0+',w)))==r: return w
for r in map(int,sys.argv[3].split(',')):
    W=[word(r) for _ in range(C)]; o=subprocess.run(['../out/long2','3','14','100000'],input='\n'.join(W),capture_output=True,text=True,env=dict(os.environ,ENDS='1',FULLQ='1')).stdout
    top=[]
    for l in o.split('\n'):
        if ' p ' not in l: continue
        side=int(l.split(' side ')[1].split()[0]); q=list(map(int,l.split('missing q:')[1].split())); q=[x for x in q if x<side-3]
        top.append((max(q)+1)/N if q else 0)
    top+= [0]*(2*C-len(top)); top.sort(); print('n %d, longest bare run %d: every q from q/n = %.2f (median word), %.2f (worst of %d)'%(N,r,top[C],top[-1],2*C),flush=True)
