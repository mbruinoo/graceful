// Core lines: a path of m nodes on m consecutive slots 0..m-1, all lengths 1..m-1, first node on slot t; it hangs by a bracket of length m on a
// node beyond the high end; every other outside bracket passes over it. A leaf goes in at the tip at a sorted gap g > t.
// Ring: t,M-t+1,t-1,..,0 (2t+1 nodes) or t,M-t,t-1,..,0,M (2t+2 nodes), M=m-1; what is left is again a core line with the same t.
// Looks for a cycle X -> (leaf inserts, J-steps inside the core) -> ring + Y -> .. -> X, with fewest J-steps.  usage: core t c J [W]
#include <bits/stdc++.h>
using namespace std;typedef vector<int> V;int t,J;size_t W;
bool good(const V&w){int m=w.size();unsigned long long u=0;for(int i=1;i<m;i++){int l=abs(w[i]-w[i-1]);if(u>>l&1)return false;u|=1ull<<l;}return true;}
V ring(const V&x,int ty){int m=x.size()+2*t+1+ty,M=m-1;V w;if(ty==0){for(int i=0;i<=t;i++){w.push_back(t-i);if(i<t)w.push_back(M-t+1+i);}for(int z:x)w.push_back(M-t-z);}else{for(int i=0;i<=t;i++)w.push_back(t-i),w.push_back(M-t+i);for(int z:x)w.push_back(t+1+z);}return w;}
template<class F>void ins(const V&w,F f){int m=w.size();for(int g=t+1;g<=m;g++){int k=0,mn=m;for(int i=1;i<m;i++){int a=min(w[i],w[i-1]),b=max(w[i],w[i-1]);if(a<g&&g<=b)k++,mn=min(mn,b-a);}if(k&&mn!=m-k)continue;int d=m-k,p=w[m-1];p+=p>=g;if(abs(p-g)!=d)continue;V y=w;for(int&z:y)z+=z>=g;y.push_back(g);f(y);}}
// re-numbering steps: walk w, node order kept, at most J lengths change place
template<class F>void moves(const V&w,F f){int m=w.size();vector<int>lo(m,0),hi(m,0);for(int i=1;i<m;i++)lo[abs(w[i]-w[i-1])]=min(w[i],w[i-1]);vector<array<int,2>>g(m);V dg(m,0);auto add=[&](int a,int b){g[a][dg[a]++]=b;g[b][dg[b]++]=a;};auto cap=[&](int s){return s==t?1:2;};
  auto test=[&](const V&l2){fill(dg.begin(),dg.end(),0);for(int l=1;l<m;l++){int a=l2[l],b=a+l;if(dg[a]>=cap(a)||dg[b]>=cap(b))return;add(a,b);}V y{t};int pr=-1,u=t;while(1){int nx=-1;for(int k=0;k<dg[u];k++)if(g[u][k]!=pr)nx=g[u][k];if(nx<0||(int)y.size()>m)break;pr=u;u=nx;y.push_back(u);}if((int)y.size()==m)f(y);};
  V c(m);for(int s=0;s<m;s++)c[s]=cap(s);for(int l=1;l<m;l++)c[lo[l]]--,c[lo[l]+l]--;V l2=lo,R(J);
  function<void(int,int)>pl=[&](int i,int j){if(i==j){test(l2);return;}int l=R[i];for(int s=0;s+l<m;s++)if(s!=lo[l]&&c[s]>0&&c[s+l]>0){c[s]--;c[s+l]--;l2[l]=s;pl(i+1,j);c[s]++;c[s+l]++;}l2[l]=lo[l];};
  function<void(int,int,int)>pk=[&](int i,int fr,int j){if(i==j){pl(0,j);return;}for(int l=fr;l<m;l++){R[i]=l;c[lo[l]]++;c[lo[l]+l]++;pk(i+1,l+1,j);c[lo[l]]--;c[lo[l]+l]--;}};
  for(int j=1;j<=J;j++)pk(0,1,j);}
void all(int m,vector<V>&o){V w{t};vector<char>us(m,0),ul(m,0);us[t]=1;function<void()>r=[&]{if((int)w.size()==m){o.push_back(w);return;}int q=w.back();for(int y=0;y<m;y++)if(!us[y]&&!ul[abs(y-q)]){int l=abs(y-q);us[y]=ul[l]=1;w.push_back(y);r();w.pop_back();us[y]=ul[l]=0;}};r();}
int main(int c,char**v){t=atoi(v[1]);int c0=atoi(v[2]);J=atoi(v[3]);W=c>4?atol(v[4]):100000;vector<V>X;all(c0,X);int n=X.size();printf("t=%d core %d: %d lines\n",t,c0,n);if(!n)return 0;
 struct P{V w;int cost,par;char op;};vector<array<int,4>>ed;vector<vector<vector<P>>>keep(n);
 vector<vector<array<int,4>>>eds(n);
 #pragma omp parallel for schedule(dynamic,1)
 for(int s=0;s<n;s++){vector<P>A;map<V,int>id;V cur;A.push_back({X[s],0,-1,'s'});id[X[s]]=0;cur={0};
  for(int m=c0;m<=c0+2*t+2;m++){ // spread by cost
    map<int,V>q;for(int a:cur)q[A[a].cost].push_back(a);V lv;set<int>dn;
    while(q.size()&&lv.size()<W){int cs=q.begin()->first;V z=q.begin()->second;q.erase(q.begin());for(int a:z){if(A[a].cost!=cs||dn.count(a))continue;dn.insert(a);lv.push_back(a);if(lv.size()>=W)break;V w=A[a].w;moves(w,[&](const V&y){auto it=id.find(y);if(it==id.end()){id[y]=A.size();q[cs+1].push_back(A.size());A.push_back({y,cs+1,a,'3'});}else if(A[it->second].cost>cs+1){A[it->second].cost=cs+1;A[it->second].par=a;A[it->second].op='3';q[cs+1].push_back(it->second);}});}}
    for(int ty=0;ty<2;ty++)if(m==c0+2*t+1+ty)for(int y=0;y<n;y++){auto it=id.find(ring(X[y],ty));if(it!=id.end()&&dn.count(it->second))eds[s].push_back({y,ty,A[it->second].cost,it->second});}
    V nx;for(int a:lv){int cs=A[a].cost;V w=A[a].w;ins(w,[&](const V&y){auto it=id.find(y);if(it==id.end()){id[y]=A.size();nx.push_back(A.size());A.push_back({y,cs,a,'i'});}else if(A[it->second].cost>cs){A[it->second].cost=cs;A[it->second].par=a;}});}cur=nx;}
  keep[s].push_back(A);}
 // cheapest simple cycle by 3-steps per leaf
 double best=1e9;V bc;vector<int>be;int cnt=0;for(int s=0;s<n;s++)cnt+=eds[s].size();printf("arrows X -> ring+Y: %d\n",cnt);
 for(int s=0;s<n;s++){V st,se;vector<char>on(n,0);function<void(int,int,int)>d=[&](int u,int cs,int lf){for(size_t k=0;k<eds[u].size();k++){auto&e=eds[u][k];if(e[0]==s){double r=double(cs+e[2])/(lf+2*t+1+e[1]);if(r<best){best=r;bc=st;be=se;be.push_back(k);}}else if(e[0]>s&&!on[e[0]]&&st.size()<4){on[e[0]]=1;st.push_back(e[0]);se.push_back(k);d(e[0],cs+e[2],lf+2*t+1+e[1]);st.pop_back();se.pop_back();on[e[0]]=0;}}};st={s};on[s]=1;d(s,0,0);}
 if(best>1e8){puts("no cycle");return 0;}printf("CYCLE of %zu turns, %d-steps per leaf %.3f\n",bc.size(),J,best);
 for(size_t i=0;i<bc.size();i++){auto&e=eds[bc[i]][be[i]];auto&A=keep[bc[i]][0];V ch;for(int a=e[3];a>=0;a=A[a].par)ch.push_back(a);reverse(ch.begin(),ch.end());for(int a:ch){printf("  %c %zu :",A[a].op,A[a].w.size());for(int z:A[a].w)printf(" %d",z);puts("");}printf("  = ring of %d + core of %d\n",2*t+1+e[1],c0);}}
