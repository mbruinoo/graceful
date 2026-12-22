import sys,subprocess; import numpy as np; from mono import parse,enc,nodes
n,F=int(sys.argv[1]),sys.argv[2]
L={}
for l in open('out/r%d'%(n+1)):
    t=l.split(); L[t[6]]=int(t[4])*int(t[11])
rows=[];y=[];st={}
for l in subprocess.run(['./out/feat',str(n),F],capture_output=True,text=True).stdout.splitlines():
    t=l.split(); x=parse(t[0])
    for q,_,_ in list(nodes(x)):
        if q[0]: q[0]=False; q[1].append([True,[]]); break
    y.append(L.get(enc(x),0)); rows.append({st.setdefault(a.split(':')[0],len(st)):int(a.split(':')[1]) for a in t[1:]})
A=np.zeros((len(rows),len(st)))
for i,r in enumerate(rows):
    for k,v in r.items(): A[i,k]=v
y=np.array(y,float); w,_,rk,_=np.linalg.lstsq(A,y,rcond=None); e=y-A@w
W=1/np.maximum(y,1)**.5; 
print(n,'F',F,'classes',len(y),'states',len(st),'rank',rk,'unexplained share of variance %.4f'%(e.var()/y.var()),'exact rows %d'%(abs(e)<1e-6).sum(),'largest rel. miss at y>100: %.2f'%max(abs(e[y>100])/y[y>100]))
