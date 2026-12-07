import subprocess,re,sys
rows=[]; viol=[]; notsuff=[]
for m,kmax in [(1,10),(2,10),(3,11),(4,11),(5,11)]:
    for k in range(1,kmax+1):
        out=subprocess.run(['/tmp/claude-0/enum',str(m),str(k)],capture_output=True,text=True,timeout=300).stderr
        b=int(re.search(r'blocks=(\d+)',out).group(1)); z=int(re.search(r'zigzagonly=(\d+)',out).group(1))
        div=(k*(2*m+2*k+1))%3==0
        if z>0 and not div: viol.append((m,k))
        if div and z==0 and k>=2*m+1: notsuff.append((m,k,b))
        if k<2*m+1 and b>0: viol.append(('LemmaN',m,k))
print('violations of necessity / Lemma N:',viol)
print('divisible but no zigzag-only block (m,k,#blocks of any type):',notsuff)
