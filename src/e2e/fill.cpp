// fill.cpp : the only place where anything is searched, at most 12 new nodes at a time.
// A filling: q on slot 0, slots 1..t taken, M new nodes on slots t+1..t+M, new arcs of lengths 1..M once each.  par[i] = parent of new node i (0 = q, else 1..M).
// alpha=1: every new arc passes over one gap (the new throat).  Returns the best line met: least sum w[i]*depth[i] + penalty for leaf groups that cannot be doubled.
#include <cstring>
#include <algorithm>
#include <vector>
using namespace std;
namespace{ struct S{int M,t,al,k; const int*par,*w,*grp,*need; vector<int>ad[16]; int col[16],pos[16],at[40]; bool us[40]; long nodes,lim; int best,bp[16]; long sols; int pen;
 int cost(){int c=0; if(al)for(int i=1;i<=M;i++)if(w[i]){int d=col[i]?pos[i]-(t+k+1):t+k-pos[i]; c+=w[i]*d;}
  int g=0; for(int i=1;i<=M;i++)g=max(g,grp[i]);
  for(int G=1;G<=g;G++)if(need[G]){ // group G: leaves of one node, need[G] more wanted. a clean single serves all, a clean pair serves even numbers
   vector<int>l;for(int i=1;i<=M;i++)if(grp[i]==G)l.push_back(i); bool ok=false;
   auto clean=[&](int a,int b){int A=pos[a],B=b?pos[b]:-1,la=abs(A-pos[par[a]]),lb=b?abs(B-pos[par[b]]):99;
     for(int i=1;i<=M;i++){int x=pos[i],y=pos[par[i]];if(x>y)swap(x,y);int L=y-x,c=(x<A&&A<y)+(B>=0&&x<B&&B<y),r=(la<L)+(b&&lb<L);if(c!=r)return false;}return true;};
   for(int a:l)if(clean(a,0)){ok=true;break;}
   if(!ok&&need[G]%2==0)for(size_t i=0;i<l.size()&&!ok;i++)for(size_t j=0;j<i;j++)if(clean(l[i],l[j])){ok=true;break;}
   if(!ok)c+=pen;}
  return c;}
 bool side(int n,int s){return !al||(col[n]?s>t+k:s<=t+k);}
 bool place(int n,int s,int*un,int&u){ // all arcs to placed neighbours must be new lengths
  pos[n]=s;at[s]=n;u=0;for(int m:ad[n])if(pos[m]>=0){int d=abs(s-pos[m]);if(d>M||us[d]){for(int i=0;i<u;i++)us[un[i]]=false;pos[n]=-1;at[s]=-1;return false;}us[d]=true;un[u++]=d;}return true;}
 void un_(int n,int*un,int u){for(int i=0;i<u;i++)us[un[i]]=false;at[pos[n]]=-1;pos[n]=-1;}
 bool stop(){return nodes>lim||best==0||sols>3000;}
 void rec(int L){if(++nodes>lim||best==0||sols>3000)return; while(L>0&&us[L])L--;
  if(L==0){sols++;int c=cost();if(c<best){best=c;memcpy(bp,pos,sizeof bp);}return;}
  int un[16],u,u2[16],v2;
  for(int a=0;a+L<=t+M;a++){if(a>0&&a<=t)continue;int b=a+L;if(b<=t)continue;int x=at[a],y=at[b]; if(x>=0&&y>=0)continue;
   if(x>=0||y>=0){int p=x>=0?x:y,s=x>=0?b:a;int last=-1;for(int m:ad[p])if(pos[m]<0&&side(m,s)){ if(ad[m].size()==1&&w[m]==0){if(last==1)continue;last=1;} if(place(m,s,un,u)){rec(L-1);un_(m,un,u);if(stop())return;}}}
   else for(int m=1;m<=M;m++)if(pos[m]<0&&par[m]>0&&pos[par[m]]<0){int p=par[m];for(int o=0;o<2;o++){int i=o?p:m,j=o?m:p;if(!side(i,a)||!side(j,b))continue;
      if(place(i,a,un,u)){if(place(j,b,u2,v2)){rec(L-1);un_(j,u2,v2);}un_(i,un,u);} if(stop())return;}}}}
};}
extern "C" int fill(int M,int t,const int*par,int al,const int*w,const int*grp,const int*need,int pen,long lim,int seed,int*out){ if(M>12)return -2;
 S s;s.M=M;s.t=t;s.al=al;s.par=par;s.w=w;s.grp=grp;s.need=need;s.pen=pen;s.lim=lim;s.nodes=0;s.best=1<<29;s.sols=0;
 s.col[0]=0;int k=0;for(int i=1;i<=M;i++){s.col[i]=1-s.col[par[i]];k+=!s.col[i];s.ad[i].push_back(par[i]);s.ad[par[i]].push_back(i);}s.k=k;
 if(seed)for(int i=0;i<=M;i++)for(size_t j=s.ad[i].size();j>1;j--){seed=(seed*1103515245u+12345u)&0x7fffffff;swap(s.ad[i][j-1],s.ad[i][(seed>>8)%j]);}
 memset(s.pos,-1,sizeof s.pos);memset(s.at,-1,sizeof s.at);memset(s.us,0,sizeof s.us);s.pos[0]=0;s.at[0]=0;s.rec(M);
 if(s.best==1<<29)return s.nodes>lim?-3:-1; for(int i=1;i<=M;i++)out[i]=s.bp[i];return s.best;}
