# yex.py [SEC] < trees with the leaf y marked []: exact by ../count/hub.cpp (all lines, stops at the first), 4 at a time, SEC seconds in all.  Prints tree, nodes, YES / ZERO / ?
import sys,subprocess,time; from concurrent.futures import ThreadPoolExecutor
T0=time.time(); sec=40
def tp(s):          # take y off, mark its parent instead
    i=s.index('[]'); s=s[:i]+s[i+2:]; d=0
    for j in range(i-1,-1,-1):
        d+= 1 if s[j]=='(' else -1
        if d==1: a=j; break
    d=0
    for j in range(a,len(s)):
        d+=1 if s[j]=='(' else -1
        if d==0: return s[:a]+'['+s[a+1:j]+']'+s[j+1:]
def job(t):
    left=sec-(time.time()-T0)
    if left<=0: return t,'?'
    try: o=subprocess.run(['../count/out/hub'],input=tp(t),capture_output=True,text=True,timeout=left,env={'CAP':'1'}).stdout.split()[1]
    except subprocess.TimeoutExpired: return t,'?'
    return t,'ZERO' if o=='0' else 'YES'
if __name__=="__main__":
    if len(sys.argv)>1: sec=float(sys.argv[1])
    with ThreadPoolExecutor(4) as E:
        for t,a in E.map(job,sys.stdin.read().split()): print(t,len(t)//2,a,flush=True)
