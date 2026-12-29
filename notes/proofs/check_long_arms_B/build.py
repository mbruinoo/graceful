"""Reader B's builder: rules S, G, H, F of long_arms_B_29dec.md, §§3-5, followed as written."""
import random, itertools
from common import *
from pieces import stretch_lab, Stuck
_next=itertools.count()
def fresh(k):
    base=next(_next)
    for _ in range(k-1): next(_next)
    return base
class Member:
    """tree with a root; lab_place(q)/lab_depth(e) return node->place"""
    def finish(self):
        self.col=colouring(self.nodes,self.edges,self.root); self.c=counts(self.nodes,self.col)
    def comp(self,lab): return {v:self.c[self.col[v]]-1-p for v,p in lab.items()}
    def lab_depth(self,e): return self.comp(self.lab_place(e))
    def checked(self,lab,q):
        col=check_alpha(self.nodes,self.edges,lab); assert lab[self.root]==q, ("root",lab[self.root],q); return lab

def stretch_tree(word):
    n=size(word); base=fresh(n); return build_stretch(word,base)

class Stretch(Member):                       # rule S
    def __init__(self,word,end='first'):
        self.word=word; self.end=end
        assert size(word)>=26 and no000(word) and (mixed(word) or mixed(word[::-1]))
        self.nodes,self.edges,self.sp=stretch_tree(word)
        self.root=self.sp[0] if end=='first' else self.sp[-1]; self.finish()
    def offers(self,q): return 0<=q<self.c[0]
    def lab_place(self,q):
        other=5 if q<=4 else 4
        r=stretch_lab(self.word,q,other) if self.end=='first' else stretch_lab(self.word,other,q)
        b=self.nodes[0]; return self.checked({b+i:p for i,p in r.items()},q)

# §4, places in the node order of the stretch "0 s" (u first) and of one letter alone
U1={0:[0,0], 1:[0,0,1], 2:[1,1,0,0], 3:[1,2,0,0,1]}
ONE={0:[0], 1:[0,0], 2:[0,0,1], 3:[0,0,1,2]}
def hand_U(letters):
    """u followed by 1 or 2 letters: (nodes,edges,spine,places)"""
    nodes,edges,sp=stretch_tree([0]+letters)
    col=colouring(nodes,edges,sp[0])
    lab=dict(zip(nodes,U1[letters[0]]))
    if len(letters)==2:
        low=list(lab); off=counts(low,col)
        for v,p in zip(nodes[len(low):],ONE[letters[1]]): lab[v]=p+off[col[v]]
    check_alpha(nodes,edges,lab)
    return nodes,edges,sp,lab

def assemble(blocks,col):
    off=[0,0]; res={}
    for nodes,lab in blocks:
        for v in nodes: res[v]=lab[v]+off[col[v]]
        c=counts(nodes,col); off=[off[0]+c[0],off[1]+c[1]]
    return res

def order_I(u_new,T,d,Ubits,p,Y,A_nodes,A_word,delta,e_far,col):
    nodes,edges,sp,lab=Ubits
    x=sp[-1]; beta=sum(1 for v in Y.nodes if col[v]==col[x])
    An,Ae,Asp=A_nodes
    cA=counts(An,col); a_col=col[Asp[0]]; last=col[Asp[-1]]
    place_a=delta+beta
    assert cA[a_col]-1-place_a>=0
    lA=stretch_lab(A_word,place_a,cA[last]-1-e_far)
    lA={An[0]+i:q for i,q in lA.items()}
    return assemble([(T.nodes,T.lab_depth(d)),(nodes,lab),(Y.nodes,Y.lab_place(p)),(An,lA)],col)

class Graft(Member):                         # rule G
    def __init__(self,T,B,Z):
        self.T,self.B,self.Z=T,B,Z
        assert mixed(Z) and no000(Z) and size(Z)>=44 and size(Z)>=len(B.nodes)+18
        self.u=fresh(1)
        self.zn,self.ze,self.zsp=stretch_tree(Z)
        self.nodes=T.nodes+B.nodes+[self.u]+self.zn
        self.edges=T.edges+B.edges+self.ze+[(self.u,T.root),(self.u,B.root),(self.u,self.zsp[0])]
        self.root=self.zsp[-1]; self.finish()
    def offers(self,q): return 0<=q<=4
    def lab_place(self,q): return self.checked(self.comp(self._depth(q)),q)
    def _depth(self,e):
        u=self.u; col=colouring(self.nodes,self.edges,u); Z=self.Z
        b1=sum(1 for v in self.B.nodes if col[v]==1)
        s0=sum(1 for v in self.zn if col[v]==0)
        m=1 if s0>=b1+7 else 2
        self.used_m=m
        nodes,edges,sp,lab=hand_U(Z[:m])
        # A = Z without its first m letters
        skip=size(Z[:m]); An=self.zn[skip:]
        Asp=self.zsp[m:]; Ae=[x for x in self.ze if x[0]>=An[0] and x[1]>=An[0]]
        # U made of the tree's own nodes
        ren=dict(zip(nodes,[u]+self.zn[:skip]))
        Ub=([ren[v] for v in nodes],[(ren[a],ren[b]) for a,b in edges],[ren[v] for v in sp],{ren[v]:p for v,p in lab.items()})
        cU=colouring(Ub[0],Ub[1],u)
        d=Ub[3][u]; x=Ub[2][-1]
        depth=lambda v: counts(Ub[0],cU)[cU[v]]-1-Ub[3][v]
        p=depth(u); delta=depth(x)
        assert d<=1 and p<=(1 if m==1 else 4) and delta<=(0 if m==1 else 2), ("table",d,p,delta)
        assert self.T.offers(d) and self.B.offers(p)
        beta=sum(1 for v in self.B.nodes if col[v]==col[x])
        cA=counts(An,col)
        assert cA[col[Asp[0]]]-1-(delta+beta)>=5, "room"
        assert size(Z[m:])>=26      # A is Z without m letters: never excluded (§2)
        res=order_I(u,self.T,d,Ub,p,self.B,(An,Ae,Asp),Z[m:],delta,e,col)
        col2=colouring(self.nodes,self.edges,self.root); c2=counts(self.nodes,col2)
        assert c2[col2[self.root]]-1-res[self.root]==e
        return res

def long_cuts(word):
    return [k for k in range(12,len(word),2) if size(word[:k])>=25 and mixed([0]+word[:k]) and no000([0]+word[:k])
            and size(word[k:])>=32 and mixed(word[k:])]

class LongArm(Stretch):
    """a long arm rooted at its first spine node (headed, and rule S)"""
    def __init__(self,word,k=None):
        ks=long_cuts(word); assert ks, "not long"
        self.k=k if k is not None else random.choice([ks[0],ks[-1],random.choice(ks)])
        assert self.k in ks
        super().__init__(word,'first')
    def start(self): return self.word[:self.k]
    def rest_member(self):
        sk=size(self.word[:self.k])
        m=Stretch.__new__(Stretch); m.word=self.word[self.k:]; m.end='first'
        assert size(m.word)>=26 and mixed(m.word)
        m.nodes=self.nodes[sk:]; m.sp=self.sp[self.k:]
        m.edges=[x for x in self.edges if x[0]>=m.nodes[0] and x[1]>=m.nodes[0]]
        m.root=m.sp[0]; m.finish()
        return m, self.nodes[:sk]

def rY_oX(X,uside_col,col):
    return sum(1 for v in X.nodes if col[v]==col[X.root]), sum(1 for v in X.nodes if col[v]!=col[X.root])

def order_II(u,G,X,Y,col):
    """blocks G, U, X', Y"""
    Xp,start_nodes=X.rest_member()
    start=X.start()
    Uword=[0]+start
    assert mixed(Uword) and size(Uword)>=26 and no000(Uword)
    un,ue,usp=build_stretch(Uword,0); ucol=colouring(un,ue,0); cu=counts(un,ucol)
    w=sum(1 for v in start_nodes if col[v]==col[u]); assert w==cu[0]-1 and w>=7
    lu=stretch_lab(Uword,4,cu[0]-2)
    Unodes=[u]+start_nodes
    lu={Unodes[i]:p for i,p in lu.items()}
    ry,_=rY_oX(Y,None,col); ox=rY_oX(X,None,col)[1]
    t0=ox-4; assert 0<=t0<=ry-1
    if Y.offers(t0): ly=Y.lab_place(t0)
    else: ly=Y.lab_depth(ry-1-t0)
    assert ly[Y.root]==t0
    assert G.offers(4) and Xp.offers(1)
    return assemble([(G.nodes,G.lab_depth(4)),(Unodes,lu),(Xp.nodes,Xp.lab_place(1)),(Y.nodes,ly)],col)

class Hung(Member):                          # rule H; root = far end of R (last letter of R)
    def __init__(self,R,X,Y):
        """R is written from the node next to u to the root"""
        self.R,self.X,self.Y=R,X,Y
        assert size(R)>=32 and no000(R) and (mixed(R) or mixed(R[::-1]))
        self.u=fresh(1)
        self.rn,self.re,self.rsp=stretch_tree(R)
        self.nodes=self.rn+[self.u]+X.nodes+Y.nodes
        self.edges=self.re+X.edges+Y.edges+[(self.u,self.rsp[0]),(self.u,X.root),(self.u,Y.root)]
        self.root=self.rsp[-1]; self.finish()
        col=colouring(self.nodes,self.edges,self.u)
        ry=rY_oX(Y,None,col)[0]; t0=rY_oX(X,None,col)[1]-4
        assert 0<=t0<=ry-1 and (Y.offers(t0) or Y.offers(ry-1-t0)), "condition"
        rc=colouring(self.rn,self.re,self.root)
        self.K=counts(self.rn,rc)[0]-6
    def offers(self,q): return 0<=q<=self.K
    def lab_place(self,q):
        assert self.offers(q)
        col=colouring(self.nodes,self.edges,self.u)
        rcol=colouring(self.rn,self.re,self.rsp[0]); rc=counts(self.rn,rcol)
        lr=stretch_lab(self.R,rc[0]-5,q)
        lr={self.rn[0]+i:p for i,p in lr.items()}
        class G: nodes=self.rn
        G.offers=staticmethod(lambda e: e==4); G.lab_depth=staticmethod(lambda e: lr)
        return self.checked(order_II(self.u,G,self.X,self.Y,col),q)
    # headed: R read from the root is a long arm
    def cuts(self): return long_cuts(self.R[::-1])
    def start(self): return self.R[::-1][:self.k]
    def rest_member(self):
        ks=self.cuts(); assert ks
        self.k=random.choice([ks[0],ks[-1],random.choice(ks)])
        R2=self.R[:len(self.R)-self.k]
        sk=size(self.R[len(self.R)-self.k:])
        m=Hung.__new__(Hung); m.R=R2; m.X=self.X; m.Y=self.Y; m.u=self.u
        m.rn=self.rn[:len(self.rn)-sk]; keep=set(m.rn)
        m.re=[x for x in self.re if x[0] in keep and x[1] in keep]; m.rsp=self.rsp[:len(R2)]
        m.nodes=m.rn+[self.u]+self.X.nodes+self.Y.nodes
        m.edges=m.re+self.X.edges+self.Y.edges+[(self.u,m.rsp[0]),(self.u,self.X.root),(self.u,self.Y.root)]
        m.root=m.rsp[-1]; m.finish()
        rc=colouring(m.rn,m.re,m.root); m.K=counts(m.rn,rc)[0]-6
        assert size(R2)>=32 and mixed(R2[::-1]) and m.K>=1
        # start nodes listed from the root down, in the node order of the stretch "start"
        off=[0]
        for a in self.R: off.append(off[-1]+NODES[a])
        start_nodes=[]
        for i in range(len(self.R)-1,len(self.R)-1-self.k,-1): start_nodes+=self.rn[off[i]:off[i+1]]
        return m,start_nodes

def final(G,X,Y):                            # rule F
    u=fresh(1)
    nodes=G.nodes+[u]+X.nodes+Y.nodes
    edges=G.edges+X.edges+Y.edges+[(u,G.root),(u,X.root),(u,Y.root)]
    col=colouring(nodes,edges,u)
    ry=rY_oX(Y,None,col)[0]; ox=rY_oX(X,None,col)[1]
    if ox<=ry+3:
        res=order_II(u,G,X,Y,col); kind='II' if ox<ry+3 else 'II, o=r+3'
    else:
        Z=X.word; nd,ed,sp,lab=hand_U(Z[:1])
        skip=size(Z[:1]); An=X.nodes[skip:]; Asp=X.sp[1:]
        ren=dict(zip(nd,[u]+X.nodes[:skip]))
        Ub=([ren[v] for v in nd],[(ren[a],ren[b]) for a,b in ed],[ren[v] for v in sp],{ren[v]:p for v,p in lab.items()})
        cU=colouring(Ub[0],Ub[1],u); c1=counts(Ub[0],cU)
        d=Ub[3][u]; p=c1[0]-1-Ub[3][u]
        assert d<=1 and p<=1 and c1[cU[Ub[2][-1]]]-1-Ub[3][Ub[2][-1]]==0
        assert G.offers(d) and Y.offers(p)
        cA=counts(An,col); assert cA[col[Asp[0]]]-1-ry>=2 and size(Z[1:])>=32 and mixed(Z[1:])
        res=order_I(u,G,d,Ub,p,Y,(An,None,Asp),Z[1:],0,1,col)
        kind='I' if ox>ry+4 else 'I, o=r+4'
    check_alpha(nodes,edges,res)
    return nodes,edges,res,kind,(ox,ry)
