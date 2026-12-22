# ruleloop.py OUT ROUNDS SEC EXACTN FILES..: for every tree in FILES ("TREE" or "TREE x FOUND slots") collect served targets of rulechk over fresh P lines (../pdfind/beam, new seed each round),
# then go through ALL P lines (out/lines) of what is left if it has at most EXACTN nodes.  Writes OUT: the trees left, "TREE targets unserved EXACT|OPEN"
import sys,subprocess,os,time
out,R,sec,ex=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);files=sys.argv[5:]
need={};first=[];TL=float(os.environ.get('TL','1e9'));t0=time.time()
def feed(lines):
    n=0
    for l in lines:
        w=l.split()
        if len(w)<2 or w[1]=='NOT-P': continue
        if w[0] not in need: continue
        if need[w[0]] is None: need[w[0]]=set(range(int(w[1])))
        need[w[0]]-=set(map(int,w[2:]))
for f in files:
    for l in open(f):
        w=l.split();need.setdefault(w[0],None)
        if 'FOUND' in w: first.append(l)
tot=len(need)
if first: feed(subprocess.run(['out/rulechk'],input=''.join(first),capture_output=True,text=True).stdout.split('\n'))
left=lambda:[t for t,s in need.items() if s is None or s]
print('trees',tot,'left after the stored line',len(left()),flush=True)
for r in range(R):
    L=left()
    if not L or time.time()-t0>TL: break
    b=subprocess.run(['../pdfind/beam',sec,str(100+r)],input='\n'.join(L)+'\n',capture_output=True,text=True).stdout
    feed(subprocess.run(['out/rulechk'],input=b,capture_output=True,text=True).stdout.split('\n'))
    if r%10==9: print('round',r+1,'left',len(left()),int(time.time()-t0),'s',flush=True)
L=left();E=set(t for t in L if t.count('(')<=ex)
if E:
    p=subprocess.Popen('out/lines | out/rulechk',shell=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    import threading
    threading.Thread(target=lambda:(p.stdin.write('\n'.join(E)+'\n'),p.stdin.close())).start();feed(p.stdout)
L=left();print('left at the end',len(L),int(time.time()-t0),'s')
with open(out,'w') as f:
    for t in L: f.write(f"{t} {'EXACT' if t in E else 'OPEN'} unserved {sorted(need[t]) if need[t] is not None else 'no-line'}\n")
