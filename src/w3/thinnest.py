# thinnest.py SEC CAP < marked trees : exact count of ready lines, stopped at CAP; prints those below CAP, fewest first
import sys,subprocess,time; from yex import tp; from concurrent.futures import ThreadPoolExecutor
T0=time.time(); sec=float(sys.argv[1]); cap=sys.argv[2]
def job(t):
    left=sec-(time.time()-T0)
    if left<=0: return t,'?'
    try: return t,subprocess.run(['../count/out/hub'],input=tp(t),capture_output=True,text=True,timeout=min(left,6),env={'CAP':cap}).stdout.split()[1]
    except subprocess.TimeoutExpired: return t,'?'
with ThreadPoolExecutor(4) as E: r=list(E.map(job,sys.stdin.read().split()))
print('cases',len(r),'timed out',sum(c=='?' for _,c in r))
for t,c in sorted((x for x in r if x[1].isdigit()),key=lambda x:int(x[1])): print(c,len(t)//2,t)
