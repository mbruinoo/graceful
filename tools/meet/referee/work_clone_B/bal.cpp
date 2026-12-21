// Referee clone_B, section 4. All solutions, for every N at once, of the balance equation of the core C_i(1,b): c on 0, v on N.
// Unknowns N A x s1..si; B = N-be or be, 1 <= be <= i+3 (end bound, a = 1). Breadth first over partial matchings, state = (used mask, reduced row space).
// Output per case: side be sign | who sits on the be-1 slots between B and its end (B = a leaf of B) | integer rows (coefficients of N A x s.. 1) = 0
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<ll> F; typedef vector<F> M; int I,V; // V unknowns, F has V+1 entries
void prim(F&r){ll g=0;for(ll z:r)g=__gcd(g,llabs(z));if(!g)return;int p=V-1;while(p>=0&&!r[p])p--;if(p>=0&&r[p]<0)g=-g;for(ll&z:r)z/=g;}
int piv(const F&r){for(int p=V-1;p>=0;p--)if(r[p])return p;return -1;}
bool add(M&m,F r){for(auto&q:m){int p=piv(q);if(r[p]){ll a=q[p],b=r[p];for(int i=0;i<=V;i++)r[i]=r[i]*a-q[i]*b;prim(r);}}int p=piv(r);if(p<0)return r[V]==0;prim(r);for(auto&q:m)if(q[p]){ll a=r[p],b=q[p];for(int i=0;i<=V;i++)q[i]=q[i]*a-r[i]*b;prim(q);}m.push_back(r);sort(m.begin(),m.end());return true;}
F op(const F&a,const F&b,int s){F r=a;for(int i=0;i<=V;i++)r[i]+=s*b[i];return r;}
int main(int c,char**v){I=atoi(v[1]);V=3+I;auto un=[&](int k){F f(V+1,0);f[k]=1;return f;};auto cst=[&](ll z){F f(V+1,0);f[V]=z;return f;};F N=un(0),A=un(1),X=un(2);
 for(int side=0;side<2;side++)for(int be=1;be<=I+3;be++){F B=side?cst(be):op(N,cst(be),-1);vector<int>as(be-1,0); // 0 = leaf of B, 1 = A, 2 = x, 3.. = spare
  function<void(int)>go=[&](int k){if(k<be-1){for(int w=0;w<V;w++){if(w&&find(as.begin(),as.begin()+k,w)!=as.begin()+k)continue;as[k]=w;go(k+1);}as[k]=0;return;}
   vector<F>slot;for(int q=1;q<be;q++)slot.push_back(side?cst(q):op(B,cst(q),1));vector<bool>nr(V,false);M m0;for(int q=0;q<be-1;q++)if(as[q]){nr[as[q]]=true;add(m0,op(un(as[q]),slot[q],-1));}
   for(int sg=1;sg>=-1;sg-=2){vector<F>O,W; // O: lengths of the brackets that are not ordinary, W: lengths no ordinary leaf makes
    F d=op(X,A,-1);if(sg<0)for(ll&z:d)z=-z;O.push_back(d);O.push_back(A);O.push_back(B);O.push_back(N);for(int s=3;s<V;s++)O.push_back(op(N,un(s),-1));
    for(int q=0;q<be-1;q++)if(!as[q])O.push_back(side?op(B,slot[q],-1):op(slot[q],B,-1));
    // ordinary: B's leaves on the long side, all slots there but the far odd ones and the end dot
    for(int w=1;w<V;w++)if(!nr[w])W.push_back(side?op(un(w),B,-1):op(B,un(w),-1));
    for(int q=0;q<=be;q++)W.push_back(op(N,cst(q),-1)); // long side makes 1..max(B,N-B)-1 = N-be-1 at most
    if(O.size()!=W.size()){puts("SIZE");exit(1);}int n=O.size();set<pair<unsigned,M>>cur;cur.insert({0,m0});
    // constants-first order of W helps
    for(int k=0;k<n;k++){set<pair<unsigned,M>>nx;for(auto&st:cur)for(int j=0;j<n;j++)if(!(st.first>>j&1)){M m=st.second;if(add(m,op(W[n-1-k],O[j],-1)))nx.insert({st.first|1u<<j,m});}cur.swap(nx);}
    for(auto&st:cur){printf("%d %d %d |",side,be,sg);for(int w:as)printf(" %d",w);printf(" |");for(auto&r:st.second){for(ll z:r)printf(" %lld",z);printf(" ;");}puts("");}
   }};go(0);}
}
