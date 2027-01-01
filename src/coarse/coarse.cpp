// coarse N : all trees with n<=N nodes. A cut: a root piece R (any size, holds v) and the rest in pieces of s>=2 nodes, all with side sizes (x,y).
// Exact test of Lemma K (notes/coarse_tree.md): alpha-labellings of all pieces with equal (side, depth) at every joint; coarse tree graceful with r on 0.
// "pure": R is itself such a piece (then the coarse tree need only be graceful).   LIST=1 prints trees without alpha-labelling and their fate.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G;
string enc(const G&a,int v,int p){vector<string>c;for(int w:a[v])if(w!=p)c.push_back(enc(a,w,v));sort(c.rbegin(),c.rend());string s="(";for(auto&x:c)s+=x;return s+")";}
string canon(const G&a){string r;int n=a.size();for(int i=0;i<n;i++)r=max(r,enc(a,i,-1));return r;}
G dec(const string&s){G a;vector<int>st;for(char ch:s){if(ch=='('){int v=a.size();a.push_back({});if(st.size()){a[v].push_back(st.back());a[st.back()].push_back(v);}st.push_back(v);}else st.pop_back();}return a;}
int n;G A;int par[20],sz[20],col[20],S,X;unsigned inR;map<array<int,3>,bool> memo;
bool feas(int u,int side,int d);
bool isroot(int c){return !(inR>>c&1)&&((inR>>par[c]&1)||sz[c]%S==0);}
void collect(int u,vector<int>&o){o.push_back(u);for(int w:A[u])if(w!=par[u]&&!isroot(w)&&((inR>>w&1)==(inR>>u&1)))collect(w,o);}
// label nodes o (preorder) with 0..k-1, class cA on 0..xa-1, alpha; joints must be feasible; if fix>=0 first node gets label fix
bool place(const vector<int>&o,int cA,int xa,int fix){int k=o.size();map<int,int>L;
 function<bool(int,unsigned,unsigned)>go=[&](int i,unsigned us,unsigned ln)->bool{if(i==k)return true;int w=o[i];bool a=col[w]==cA;int lo=a?0:xa,hi=a?xa:k;
  for(int x=lo;x<hi;x++){if(us>>x&1)continue;if(i==0&&fix>=0&&x!=fix)continue;int l=0;if(i){l=abs(x-L[par[w]]);if(ln>>l&1)continue;}
   int d=a?xa-1-x:x-xa;bool ok=true;for(int c:A[w])if(c!=par[w]&&isroot(c)&&!feas(c,a?0:1,d)){ok=false;break;}if(!ok)continue;
   L[w]=x;if(go(i+1,us|1u<<x,ln|1u<<l))return true;}return false;};return go(0,0,0);}
bool feas(int u,int side,int d){int sidesz=side?S-X:X;if(d>=sidesz)return false;array<int,3>key{u,side,d};auto it=memo.find(key);if(it!=memo.end())return it->second;
 vector<int>o;collect(u,o);bool r=false;if((int)o.size()==S){int cu=0;for(int w:o)cu+=col[w]==col[u];if(cu==sidesz){int cA=side?1-col[u]:col[u];r=place(o,cA,X,side?X+d:X-1-d);}}return memo[key]=r;}
map<string,bool> cg; bool gr(const G&a,int root,bool zero){string k=enc(a,root,-1)+(zero?"z":"g");auto it=cg.find(k);if(it!=cg.end())return it->second;int m=a.size();vector<int>o={root},p(m,-1);for(size_t i=0;i<o.size();i++)for(int w:a[o[i]])if(w!=p[o[i]]){p[w]=o[i];o.push_back(w);}vector<int>L(m);
 function<bool(int,unsigned,unsigned)>go=[&](int i,unsigned us,unsigned ln)->bool{if(i==m)return true;for(int x=0;x<m;x++){if(us>>x&1)continue;if(i==0&&zero&&x)continue;int l=0;if(i){l=abs(x-L[p[o[i]]]);if(ln>>l&1)continue;}L[o[i]]=x;if(go(i+1,us|1u<<x,ln|1u<<l))return true;}return false;};return cg[k]=go(0,0,0);}
bool tryR(int v,unsigned R,bool pure){ // tree rooted at v already
 inR=R;int out=n-__builtin_popcount(R);for(S=2;S<=out;S++){if(out%S)continue;if(pure&&__builtin_popcount(R)!=S)continue;bool ok=true;
  vector<int>heads;for(int u=0;u<n&&ok;u++)if(!(R>>u&1)){if((R>>par[u]&1)&&sz[u]%S)ok=false;if(isroot(u)){vector<int>o;collect(u,o);if((int)o.size()!=S)ok=false;heads.push_back(u);}}
  if(!ok)continue; // coarse tree
  map<int,int>id;id[v]=0;for(int h:heads){int q=id.size();id[h]=q;}G C(id.size());for(int h:heads){int q=par[h];while(!id.count(q)||( (R>>q&1)&&q!=v))q=(q==v)?v:par[q];C[id[h]].push_back(id[q]);C[id[q]].push_back(id[h]);}
  if(!gr(C,0,!pure))continue;
  vector<int>o;function<void(int)>f=[&](int x){o.push_back(x);for(int w:A[x])if(w!=par[x]&&(R>>w&1))f(w);};f(v);int c0=0;for(int w:o)c0+=col[w]==0;
  for(X=0;X<=S;X++){memo.clear();for(int cA=0;cA<2;cA++){int xa=cA?(int)o.size()-c0:c0;if(pure&&xa!=X)continue;if(place(o,cA,xa,-1))return true;}}}
 return false;}
int main(int ac,char**av){int N=atoi(av[1]);bool list=getenv("LIST");set<string>cur={canon(G(1))};for(n=2;n<=N;n++){set<string>nx;for(auto&s:cur){G a=dec(s);for(int u=0;u<n-1;u++){G b=a;b.push_back({u});b[u].push_back(n-1);nx.insert(canon(b));}}cur=nx;if(n<4)continue;
  int tot=0,pu=0,rt=0,na=0,nap=0,nar=0;for(auto&s:cur){A=dec(s);tot++;bool P=false,Q=false,al=false;
   for(int v=0;v<n;v++){vector<int>o={v};par[v]=-1;col[v]=0;for(size_t i=0;i<o.size();i++)for(int w:A[o[i]])if(w!=par[o[i]]){par[w]=o[i];col[w]=1-col[o[i]];o.push_back(w);}for(int i=0;i<n;i++)sz[i]=1;for(int i=n-1;i>0;i--)sz[par[o[i]]]+=sz[o[i]];
    if(v==0){inR=(1u<<n)-1;S=n+1;int c0=0;for(int i=0;i<n;i++)c0+=col[i]==0;vector<int>oo;collect(0,oo);al=place(oo,0,c0,-1);}
    if(P&&Q)break;
    // connected R containing v, v its smallest node (each R once)
    function<void(int,unsigned)>rec=[&](int i,unsigned R){if(Q&&P)return;if(i==n){int k=__builtin_popcount(R);if(k>n-2)return;if(!Q&&tryR(v,R,false))Q=true;if(!P&&n%k==0&&k>1&&tryR(v,R,true))P=true;return;}int u=o[i];if(u>v&&(R>>par[u]&1))rec(i+1,R|1u<<u);rec(i+1,R);};rec(1,1u<<v);}
   if(P)pu++;if(Q)rt++;if(!al){na++;nap+=P;nar+=Q;if(list)printf("  n=%d no alpha: %s pure %d with root piece %d\n",n,s.c_str(),P,Q);}}
  printf("n=%d trees %d | equal pieces only %.1f%% | with a root piece %.1f%% | no alpha-labelling: %d, of these equal pieces %d, root piece %d\n",n,tot,100.*pu/tot,100.*rt/tot,na,nap,nar);fflush(stdout);}}
