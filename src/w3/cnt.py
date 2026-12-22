# cnt.py SEC K0 K1 STEP SHAPE... : exact number of ready lines, A = k leaves, B:j written as Bj = j leaves, [] = y.  '.' = out of time
import sys,subprocess,time,re; from yex import tp; from concurrent.futures import ThreadPoolExecutor
T0=time.time(); sec=float(sys.argv[1]); K=range(*map(int,sys.argv[2:5]))
def job(a):
    sh,k=a; t=re.sub(r'B(\d+)',lambda m:'()'*int(m[1]),sh.replace('A','()'*k)); left=sec-(time.time()-T0)
    if left<=0: return '.'
    try: return subprocess.run(['../count/out/hub'],input=tp(t),capture_output=True,text=True,timeout=left).stdout.split()[1]
    except subprocess.TimeoutExpired: return '.'
with ThreadPoolExecutor(3) as E:
    J=[(s,k) for k in K for s in sys.argv[5:]]; R=dict(zip(J,E.map(job,J)))
for s in sys.argv[5:]: print(s,'k from',K[0],'step',K.step,':',*[R[s,k] for k in K],flush=True)
