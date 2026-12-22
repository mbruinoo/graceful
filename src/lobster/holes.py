import subprocess,sys,re
# exact: for pattern 1,0,0,0,0 ... with leaf numbers K (L=0 means one more leaf), is there ANY line s=0 -> t=0 (arm leaves given) and at which t otherwise?
for w in ["0 1 0 1 0 2 0 2 0 1","0 1 0 2 0 2 0 1","0 1 0 1 0 2 0 2 0 1 0 1","0 1 0 1 0 1 0 1 0 1", "0 1 0 1 0 1 0 1 0 1 0 1","0 1 0 1 0 1 0 3 0 1","0 1 0 1 0 2 0 2 0 2"]:
    a=w.split(); b=[a[0],a[1]]
    for i in range(2,len(a),2): b+= [a[i+1],'-1']
    r=[]
    for t in range(0,7):
        o=subprocess.run(['out/enum','r','1','40000000','0',str(t),*b],capture_output=True,text=True).stdout
        r.append(re.search(r'lines=(\d+)',o)[1]+('*' if 'stopped' in o else ''))
    print('leaves',' '.join(b[::2]),' lines at t=0..6:',*r)
