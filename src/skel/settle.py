# settle.py S K JMAX KEEP TOP [ROUNDS] : settle the skeletons with S+1 inner nodes using ONLY births from the stored lines with S (at most K arcs re-placed, 1..JMAX leaves at once), then cones.
# Round 0: births from the stored lines themselves.  Later rounds: for each choice of leaf numbers still missing, take the lines below at exactly the leaf numbers needed (stored lines doubled), and give birth there.
import sys,re,subprocess,time,os,random; sys.path[:0]=['src/ready','src/skel']; from births import *; from skel import tree,canon,skeletons
O='src/skel/out/'
def run(cmd,inp,**env): return subprocess.run(cmd,input=inp,capture_output=True,text=True,env={**os.environ,**env}).stdout.splitlines()
def stored(s):
    L=[' |'.join(l.rstrip('\n').split(' |')[:2]) for l in open(f'src/ready/cert/s{s}.txt') if '|' in l]
    if s==5: L+=[(lambda f:f[0]+' |'+f[1])(l.split(' |')) for g in ('tri','tri_other') for l in open(f'src/ready/cert/{g}.txt') if ' |' in l]
    if s==6 and os.path.exists('src/skel/cert/s6new.txt'): L+=[l.rstrip('\n') for l in open('src/skel/cert/s6new.txt')]
    return L
def births(low,K,J,KEEP,CAP=3000000):
    T=[]
    for l in low:
        for u,b in ups(re.sub(r'\d','',l.split(' |')[0])):
            for j in range(1,J+1):
                t=task(l,u,j)
                if t: T.append(t)
    o=run([O+'near',str(K),str(KEEP),str(CAP)],'\n'.join(T)+'\n',ALLK='1'); return [l[2:] for l in o if l[0]=='=']
def dirs(L): return run([O+'dirs','6'],'\n'.join(L)+'\n') if L else []
def holes(D,S,top,mp=300):
    open(O+f'sk{os.getpid()}.txt','w').write('\n'.join(S)+'\n'); r=run([O+'holes',str(top),str(mp)],'\n'.join(D)+'\n',ALL=O+f'sk{os.getpid()}.txt'); os.remove(O+f'sk{os.getpid()}.txt'); return {l.split()[0]:(int(l.split()[4]),l.split()[8:]) for l in r}
def numbered(c,a):
    i=iter(a); return ''.join(ch+(str(next(i)) if ch in '([' else '') for ch in c)
if __name__=='__main__':
    s,K,J,KEEP,TOP=map(int,sys.argv[1:6]); T0=time.time(); low=stored(s); N=births(low,K,J,KEEP); D=dirs(sorted(set(N))); S=skeletons(s+1); H=holes(D,S,TOP)
    print(f'{s} -> {s+1}: births K={K} J<={J} keep {KEEP}: {len(set(N))} lines; full up to {TOP}: {sum(h[0]==0 for h in H.values())} of {len(S)}; %.0f s'%(time.time()-T0))
    for c,(n,h) in H.items():
        if n: print('  ',c,'holes',n,h[:3])
