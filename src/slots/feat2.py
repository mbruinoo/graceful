def par(m):
    p=[];st=[-1]
    for ch in m:
        if ch=='(': p.append(st[-1]);st.append(len(p)-1)
        else: st.pop()
    return p
