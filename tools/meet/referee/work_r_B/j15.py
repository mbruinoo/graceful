# j15.py DIR n CODES-FILE : joint lines for listed cores at n nodes
import sys,subprocess; from lib import parse,code; D,n=sys.argv[1],int(sys.argv[2]); q={}
for c in open(sys.argv[3]).read().split():
    P,M=parse(c.replace('{}','{}'+'()'*(n-len(c)//2))); q[code(P,{M['[']:'[]',M['{']:'{}'})]=c
o=subprocess.run([D+'/jt',str(n)],input='\n'.join(q),capture_output=True,text=True).stdout.split(); print(n,'asked',len(q),'joint',len(o)); [print('  left',c) for t,c in q.items() if t not in o]
