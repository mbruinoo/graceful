def bran(s):            # largest degree inside a branch, counting the edge up
    st=[];m=0
    for c in s:
        if c=='(':
            if st:st[-1]+=1
            st.append(1)
        else:m=max(m,st.pop())
    return m
