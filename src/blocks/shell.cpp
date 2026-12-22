// Builds a graceful line, v on slot 0, longest bracket first, so that after every at most R brackets the laid ones form a shell (see rho.cpp).
// stdin: trees (v outermost), optional name.  usage: shell RMAX SECONDS  : least R <= RMAX found in time for each tree (each R gets SECONDS); line re-checked
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;struct Sh{int n,dg[80],nb[80][80],sz[80],par[80];int lab[80],at[80];bool ul[80];int ps[80];mt19937_64 g;int R;double end;long nod,lim;bool found,cut;long tot=0;
 void parse(const string&s){int st[80],k=0;n=0;for(char c:s)if(c=='('){dg[n]=0;par[n]=k?st[k-1]:-1;if(k){int q=st[k-1];nb[q][dg[q]++]=n;nb[n][dg[n]++]=q;}st[k++]=n++;}else if(c==')')k--;for(int i=n;i--;){sz[i]=1;for(int q=0;q<dg[i];q++)if(nb[i][q]!=par[i])sz[i]+=sz[nb[i][q]];}}
 // l: next length; lo,hi: innermost ends of the brackets since the start; since: brackets since the last shell; pl: nodes laid
 void rec(int l,int lo,int hi,int since,int pl){if(l>0&&ul[l]){if(since>=R)return;int i=ps[l],j=i+l,L=max(lo,i),H=min(hi,j);bool sh=L<H&&L+1+n-H==pl&&pl==n-l+1;rec(l-1,L,H,sh?0:since+1,pl);return;}if(++nod>lim){cut=true;return;}if(l==0){found=pl==n;return;}if(since>=R)return;
  struct Mv{int a,x,b,y;double w;};vector<Mv>mv;
  for(int i=0;i+l<n;i++){int j=i+l,a=at[i],b=at[j];if((a>=0)==(b>=0)){if(a>=0)continue;if(R>1)for(int u=1;u<n;u++)if(lab[u]<0&&par[u]>0&&lab[par[u]]<0){mv.push_back({u,i,par[u],j,2+(g()%1000)/1000.});mv.push_back({u,j,par[u],i,2+(g()%1000)/1000.});}continue;}
   int k=a>=0?a:b,e=a>=0?j:i;bool lf=false;for(int q=0;q<dg[k];q++){int u=nb[k][q];if(lab[u]>=0)continue;if(dg[u]==1){if(lf)continue;lf=true;}mv.push_back({u,e,-1,0,(g()%1000)/1000.});}}
  sort(mv.begin(),mv.end(),[](const Mv&a,const Mv&b){return a.w<b.w;});if(n>16&&mv.size()>12)mv.resize(12);
  for(auto&m:mv){int us[80],k=0;bool ok=true;auto put=[&](int u,int x){lab[u]=x;at[x]=u;for(int q=0;q<dg[u]&&ok;q++){int w=nb[u][q];if(lab[w]>=0){int d=abs(lab[w]-x);if(d>l||ul[d])ok=false;else ul[d]=true,ps[d]=min(x,lab[w]),us[k++]=d;}}};put(m.a,m.x);if(ok&&m.b>=0)put(m.b,m.y);
   if(ok&&ul[l]){int i=ps[l],j=i+l,L=max(lo,i),H=min(hi,j),P=pl+1+(m.b>=0);bool shell=L<H&&L+1+n-H==P&&P==n-l+1;rec(l-1,L,H,shell?0:since+1,P);}
   if(found)return;while(k)ul[us[--k]]=false;lab[m.a]=-1;at[m.x]=-1;if(m.b>=0)lab[m.b]=-1,at[m.y]=-1;if(cut)return;}}
 bool run(int r,double sec){R=r;double e=omp_get_wtime()+sec;for(lim=2000;omp_get_wtime()<e;lim=min(lim*11/10,200000L)){fill(lab,lab+80,-1);fill(at,at+80,-1);fill(ul,ul+80,false);lab[0]=0;at[0]=0;nod=0;found=cut=false;rec(n-1,0,n,0,1);tot+=nod;if(found){set<int>D;for(int i=1;i<n;i++)D.insert(abs(lab[i]-lab[par[i]]));set<int>S(lab,lab+n);assert((int)D.size()==n-1&&(int)S.size()==n&&lab[0]==0);return true;}if(!cut)return false;}return false;}};
int main(int c,char**v){int RM=atoi(v[1]);double sec=atof(v[2]);vector<pair<string,string>>T;string l;while(getline(cin,l)){stringstream q(l);string a,b;q>>a>>b;if(!a.empty())T.push_back({a,b});}map<string,map<int,int>>H;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<T.size();i++){Sh s;s.g.seed(i+1);s.parse(T[i].first);int r=1;while(r<=RM&&!s.run(r,sec))r++;
  #pragma omp critical
  {H[T[i].second+" "+to_string(s.n)][r<=RM?r:0]++;if(r>RM&&getenv("V"))printf("open %s\n",T[i].first.c_str());}}
 for(auto&h:H){printf("%s:",h.first.c_str());for(auto&e:h.second)if(e.first)printf(" R%d:%d",e.first,e.second);if(h.second.count(0))printf(" open:%d",h.second[0]);puts("");}}
