// classA all N   : every rooted tree on n<=N nodes (Beyer-Hedetniemi level sequences); membership straight from the wording of section 5;
//                  my own run of the recipe on each member; checks: closed at each step, shape, every stage graceful with hole out (n<=40).
// classA rand C H SEED WIDTH : C random members with deepest leaf H
// classA need N  : every tree the machine can build (all walks), then smallest rooted tree not built when one condition is dropped
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> Kids; typedef unsigned long long u64;
#define CHECK(c) do{ if(!(c)){ printf("FAILED line %d\n",__LINE__); dump(K); exit(1);} }while(0)
void dump(const Kids&K){ for(size_t i=0;i<K.size();i++)for(int c:K[i])printf("%zu-%d ",i,c); puts(""); }
struct Info{ int h; bool c1,c2a,c2b,c3,c4; bool plain; };
Info look(const Kids&K){ int n=K.size(); vector<int> d(n,0); Info I{0,1,1,1,1,1,1}; for(int i=0;i<n;i++){ for(int c:K[i])d[c]=d[i]+1; I.h=max(I.h,d[i]); }
  for(int i=0;i<n;i++) if(K[i].size()){ int nl=0,ev=0; for(int c:K[i]) if(K[c].size()){nl++; ev+=K[c].size()%2==0;} int lf=K[i].size()-nl;
    if(!nl){ if(d[i]!=I.h-1) I.c1=0; } else { if(nl%2==0)I.c2a=0; if(ev==nl)I.c2b=0; if(lf!=ev)I.c3=0; if(lf)I.plain=0; } }
  I.c4=K[0].size()%2==1; return I; }
long long built=0;
void recipe(const Kids&K,bool deep){ // parents before children in numbering not needed
  int n=K.size(),m=n-1; auto k=[&](int w){return K[w].size()%2==0?1:0;};
  vector<int> T{0}; vector<int> parent(n,-1); vector<vector<int>> spare(n);
  for(size_t i=0;i<T.size();i++){ int p=T[i]; vector<int> ev,od; for(int c:K[p]){ parent[c]=p; if(K[c].empty())spare[p].push_back(c); else (K[c].size()%2?od:ev).push_back(c);}
    int M=ev.size()+od.size(); if(!M)continue; int E=ev.size(); CHECK((E+k(p))%2==0); int onEven=(E+k(p))/2; CHECK(onEven<=(M-1)/2&&E-onEven<=(M+1)/2&&E>=onEven);
    for(int z=1;z<=M;z++){ bool e; if(z%2==0) e=z/2<=onEven; else e=(z+1)/2<=E-onEven; auto&S=e?ev:od; CHECK(!S.empty()); T.push_back(S.back()); S.pop_back(); } }
  vector<int> want[2]; auto spareL=spare; for(size_t i=0;i<T.size();i++){ int s=i%2; want[s].push_back(T[i]); if(i&&k(T[i])){ auto&S=spareL[parent[T[i]]]; CHECK(!S.empty()); want[1-s].push_back(S.back()); S.pop_back(); } else if(!i)CHECK(!k(T[i])); }
  // reading order on stack 1-s: skipped leaf of T[i] sits after T[i-1] and before T[i+1]: holds by the push order
  for(size_t i=0;i<T.size();i++){ bool top=false; for(int c:K[T[i]]) top|=!K[c].empty(); if(top) CHECK(spareL[T[i]].empty()); }
  vector<int> st[2]; st[0]={0}; int f[2]={0,-1}; size_t got[2]={1,0}; vector<int> lab(n,-1); lab[0]=0; int p=1,P=m,q=1,Q=m; vector<array<int,2>> E;
  for(size_t i=0;i<T.size();i++){ int w=T[i],s=i%2,c=K[w].size(); CHECK(f[s]>=0&&f[s]<(int)st[s].size()&&st[s][f[s]]==w); int fw=(c+k(w)+1)/2,bk=c-fw; CHECK(bk>=0); set<int> mine(K[w].begin(),K[w].end()); int start=f[1-s];
    vector<int> pool=spareL[w]; for(int j=0;j<c;j++){ int side=j<fw?1-s:s; int u; if(got[side]<want[side].size()){u=want[side][got[side]++];} else {CHECK(!pool.empty());u=pool.back();pool.pop_back();}
      CHECK(mine.erase(u)); st[side].push_back(u); if(j<fw)f[1-s]++; else f[1-s]--; CHECK(f[1-s]>=start);
      int a=lab[w]; CHECK(a>=0&&lab[u]<0); int b=side==0?(int)st[0].size()-1:m-((int)st[1].size()-1); lab[u]=b; int l=abs(a-b);
      CHECK(b==p||b==P); CHECK(l==q||l==Q); if(side==0)p++; else P--; if(j<fw){CHECK(l==Q);Q--;}else{CHECK(l==q);q++;}
      E.push_back({a,b}); if(deep){ unsigned long long seen=0; int r=P-p+1; for(auto&e:E){int x=e[0],y=e[1]; if(x>=p)x-=r; if(y>=p)y-=r; seen|=1ull<<abs(x-y);} CHECK(seen==(1ull<<(E.size()+1))-2); } }
    CHECK(f[1-s]==start+k(w)+1); }
  CHECK((int)E.size()==m); built++; }
u64 enc(const Kids&K,int v,int&len){ vector<pair<int,u64>> a; for(int c:K[v]){int l;u64 e=enc(K,c,l);a.push_back({l,e});} sort(a.rbegin(),a.rend()); u64 r=1;len=1; for(auto&x:a){r=r<<x.first|x.second;len+=x.first;} len++; return r<<1; }
u64 code(const Kids&K){int l;return enc(K,0,l);}
Kids reroot(const Kids&K,int v){ int n=K.size(); vector<vector<int>> A(n); for(int i=0;i<n;i++)for(int c:K[i])A[i].push_back(c),A[c].push_back(i); Kids R(n); vector<int> id(n,-1),st{v}; id[v]=0; int t=1; for(size_t i=0;i<st.size();i++)for(int c:A[st[i]])if(id[c]<0){id[c]=t++;R[id[st[i]]].push_back(id[c]);st.push_back(c);} return R; }
u64 freecode(const Kids&K){ u64 b=0; for(size_t v=0;v<K.size();v++) b=max(b,code(reroot(K,v))); return b; }
int diam(const Kids&K){ int b=0; for(size_t v=0;v<K.size();v++){ Kids R=reroot(K,v); b=max(b,look(R).h);} return b; }
template<class F> void rooted(int n,F f){ vector<int> L(n+1); for(int i=1;i<=n;i++)L[i]=i; vector<int> last(n+2);
  while(1){ Kids K(n); for(int i=1;i<=n;i++){ if(i>1)K[last[L[i]-1]].push_back(i-1); last[L[i]]=i-1; } f(K);
    int p=n; while(p>1&&L[p]==2)p--; if(p<=1)break; int q=p-1; while(L[q]!=L[p]-1)q--; for(int i=p;i<=n;i++)L[i]=L[i-(p-q)]; } }
bool in(const Info&I){return I.h>=2&&I.c1&&I.c2a&&I.c2b&&I.c3&&I.c4;}
// all machine walks
set<u64> reach; int NN; int passEx=0;
void walk(vector<int>&A,vector<int>&B,int a,int b,Kids&K,int t,unsigned passed){ // passed: nodes the finger went above while they had no child
  if(t==NN){ u64 c=code(K); reach.insert(c); if(passEx<1) for(int w=1;w<NN;w++) if((passed>>w&1)&&K[w].size()%2==1){ passEx++; printf("odd node %d walked over with no child yet, served later, n=%d: ",w,NN); dump(K); break; } return; }
  for(int s=0;s<2;s++){ int g=s?b:a; auto&S=s?B:A; auto&O=s?A:B; if(g<0)continue; int w=S[g];
    for(int d=0;d<2;d++){ auto&Z=d?S:O; Z.push_back(t); K[w].push_back(t); int na=a,nb=b; (s?na:nb)+=d?-1:1; unsigned np=passed; int o=s?na:nb; if(o>0) for(int i=0;i<o&&i<(int)O.size();i++) if(K[O[i]].empty()) np|=1u<<O[i];
      walk(A,B,na,nb,K,t+1,np); K[w].pop_back(); Z.pop_back(); } } }
int main(int ac,char**av){ string md=av[1];
 if(md=="all"){ int N=atoi(av[2]),F=min(N,17); int firstNew[40],firstC[40]; fill(firstC,firstC+40,0); fill(firstNew,firstNew+40,0); printf("n rooted members (all leaves at depth h) free_trees_with_a_root_in_class\n");
  for(int n=3;n<=N;n++){ long long c=0,mem=0,pl=0; set<u64> fr; rooted(n,[&](const Kids&K){ c++; Info I=look(K); if(!in(I))return; mem++; pl+=I.plain; recipe(K,true); if(n<=F)fr.insert(freecode(K));
      int D=diam(K); int c0=K[0].size(); if(c0>=3) CHECK(D==2*I.h); if(!I.plain&&c0>=3&&!firstC[D]){ firstC[D]=n; printf("  the same with v the centre, diameter %d, n=%d: ",D,n); dump(K);} if(!I.plain&&!firstNew[D]){ firstNew[D]=n; printf("  first member with a leaf above depth h, diameter %d, n=%d: ",D,n); dump(K);} });
   printf("%d %lld %lld (%lld) %zu\n",n,c,mem,pl,fr.size()); fflush(stdout);} printf("built %lld\n",built); }
 else if(md=="rand"){ int C=atoi(av[2]),H=atoi(av[3]); mt19937 g(atoi(av[4])); int W=atoi(av[5]); size_t mn=1e9,mx=0; long long tot=0;
  for(int it=0;it<C;it++){ Kids K(1); vector<array<int,3>> st{{0,H,1}}; // node, height, parity of child count
   while(st.size()){ auto [v,h,par]=st.back(); st.pop_back(); auto add=[&](int w){K.push_back({});K[w].push_back(K.size()-1);return (int)K.size()-1;};
    if(h==1){ int c=1+g()%(2*W); if(c%2!=par)c++; for(int i=0;i<c;i++)add(v); continue; }
    int M,E; do{ M=1+2*(g()%(W+1)); E=g()%M; }while((M+E)%2!=par|| (M>1&&K.size()>60000)&&par); for(int i=0;i<M;i++){int w=add(v);st.push_back({w,h-1,i<E?0:1});} for(int i=0;i<E;i++)add(v); }
   Info I=look(K); CHECK(in(I)&&I.h==H); recipe(K,K.size()<=60); mn=min(mn,K.size()); mx=max(mx,K.size()); tot+=K.size(); }
  printf("h=%d width %d: %d random members built and checked, %zu to %zu nodes\n",H,W,C,mn,mx); }
 else { int N=atoi(av[2]); const char*nm[]={"1 (leaf-only nodes at depth h-1)","2a (odd number of non-leaf children)","2b (one odd child)","3 (leaves = even children)","4 (odd at v)"}; bool seen[5]={0}; long long ok[5]={0},bad[5]={0};
  for(NN=2;NN<=N;NN++){ reach.clear(); Kids K(NN); vector<int>A{0},B; walk(A,B,0,-1,K,1,0); long long c=0,un=0; set<u64> all,can;
   rooted(NN,[&](const Kids&T){ c++; bool r=reach.count(code(T)); un+=!r; u64 fc=NN<=13?freecode(T):0; all.insert(fc); if(r)can.insert(fc); Info I=look(T); if(I.h<2)return; if(in(I)){ if(!r){puts("MEMBER NOT REACHED");dump(T);exit(1);} return;} bool v[5]={I.c1,I.c2a,I.c2b,I.c3,I.c4}; int miss=0,w=0; for(int j=0;j<5;j++)if(!v[j])miss++,w=j; if(miss!=1)return; (r?ok:bad)[w]++; if(!r&&!seen[w]){seen[w]=1;printf("without condition %s: smallest rooted tree the machine cannot build has n=%d: ",nm[w],NN);dump(T);} });
   printf("n=%d rooted %lld, not built from the root %lld; free trees %zu, not built from any node %zu\n",NN,c,un,all.size(),all.size()-can.size()); fflush(stdout);} 
  for(int j=0;j<5;j++)printf("only condition %s missing: machine builds %lld, does not build %lld\n",nm[j],ok[j],bad[j]); }
}
