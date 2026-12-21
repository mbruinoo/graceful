# unb.py: bracket strings on stdin -> edge lists
import sys
for t in sys.stdin:
    st=[];n=0;E=[]
    for c in t.strip():
        if c=='(':
            if st:E.append(f'{st[-1]}-{n}')
            st.append(n);n+=1
        elif c==')':st.pop()
    print(' '.join(E))
