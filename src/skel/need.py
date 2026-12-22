# need.py BOX : how many lines are needed to fill the box of leaf numbers up to BOX, by greedy choice, for skeletons with 3 to 8 inner nodes (7 and 8: samples); all lines seen so far, clean sets of up to 6 leaves
import sys,subprocess,os,re; from collections import defaultdict
O='src/skel/out/'; B=sys.argv[1]; src={3:['src/ready/cert/s3.txt',O+'pool3.txt'],4:['src/ready/cert/s4.txt',O+'pool4d.txt'],5:['src/ready/cert/s5.txt','src/ready/cert/tri.txt','src/ready/cert/tri_other.txt',O+'up5all.txt'],6:['src/ready/cert/s6.txt',O+'g6.txt',O+'six_all.txt'],7:[O+'w7.txt'],8:[O+'w8.txt']}
os.system(f'cat {O}up5/*.txt > {O}up5all.txt; cat {O}six/*.txt > {O}six_all.txt')
for s,F in src.items():
    L=sorted({' |'.join(l.rstrip('\n').split(' |')[:2]) for f in F if os.path.exists(f) for l in open(f) if ' |' in l}); L=[l for l in L if re.sub(r'\d','',l.split(' |')[0]).count(')')+l.split(' |')[0].count(']')==s]
    d=subprocess.run([O+'dirs','6'],input='\n'.join(L)+'\n',capture_output=True,text=True).stdout; r=subprocess.run([O+'holes',B,'0'],input=d,capture_output=True,text=True,env={**os.environ,'GREEDY':'1'}).stdout; C={};k=None
    for l in r.splitlines():
        if l.startswith('use'): C[k][1]+=1
        else: k=l.split()[0]; C[k]=[int(l.split()[4]),0]
    v=sorted(n for h,n in C.values() if h==0); print(f'box {B}: {s} inner nodes, full skeletons {len(v)} of {len(C)}; lines needed: least {v[0]}, middle {v[len(v)//2]}, most {v[-1]}, mean {sum(v)/len(v):.1f}' if v else f'{s} none full')
