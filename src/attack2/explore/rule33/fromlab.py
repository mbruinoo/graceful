# fromlab.py -- turn a label vector (f33sat 'stems K 2 M' vertex order, labels 0..m) into (centre,[(mid,hub,leaves)])
def pl_from_labels(K,M,lab):
    st=[]; v=1
    for _ in range(K):
        st.append((lab[v],lab[v+1],lab[v+2:v+2+M])); v+=2+M
    return (lab[0],st)
def read_found(path):
    l=open(path).read().split(); i=l.index('labels'); return list(map(int,l[i+1:]))
