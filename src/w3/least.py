# least.py n : smallest counts I at deg v = 3, T' on n nodes, p not v: rows with I <= 3, by depth of p and by leaves already on p
import sys; from collections import Counter
C=Counter(); 
for l in open('../count/out/r'+sys.argv[1]):
    t=l.split()
    if t[2]=='3' and t[7]!='0' and int(t[13])<=2: C[int(t[13]),'depth',int(t[7]),'leaves on p',int(t[10])]+=1
for k in sorted(C): print(sys.argv[1],*k,':',C[k])
