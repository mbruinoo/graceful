# jbig.py SEC K0 K1 < cores (y = [], a = {}) : least k in K0..K1 leaves on a's node with a joint line, exact (jhub)
import sys,subprocess,time; from yex import tp; from concurrent.futures import ThreadPoolExecutor
T0=time.time(); sec=float(sys.argv[1]); k0,k1=map(int,sys.argv[2:4])
def job(s):
    for k in range(k0,k1+1):
        left=sec-(time.time()-T0)
        if left<=0: return s,'?',k
        try: o=subprocess.run(['out/jhub'],input=tp(s.replace('{}','()'*k)),capture_output=True,text=True,timeout=left,env={'CAP':'1'}).stdout.split()[1]
        except subprocess.TimeoutExpired: return s,'?',k
        if o!='0': return s,'joint',k
    return s,'none',k1
with ThreadPoolExecutor(4) as E:
    for r in E.map(job,sys.stdin.read().split()): print(*r,flush=True)
