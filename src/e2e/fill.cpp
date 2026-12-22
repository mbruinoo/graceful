// fill.cpp : the only place where anything is searched, at most 12 new nodes at a time.
// A filling: q on slot 0, slots 1..t taken, M new nodes on slots t+1..t+M, new arcs of lengths 1..M once each.  par[i] = parent of new node i (0 = q, else 1..M).
// alpha=1: every new arc passes over one gap (the new throat).  Returns the best line met: least sum w[i]*depth[i] + penalty for leaf groups that cannot be doubled.
#include <cstring>
#include <algorithm>
#include <vector>
using namespace std;
#ifndef MX
#define MX 12   // the builder never searches more than 12 new nodes; two.py big compiles with -DMX=40
#endif
namespace{ struct S{int M,t,al,k; const int*par,*w,*grp,*need; vector<int>ad[MX+4]; int col[MX+4],pos[MX+4],at[3*MX+4]; bool us[3*MX+4]; long nodes,lim; int best,bp[MX+4]; long sols; int pen;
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
extern "C" int fill(int M,int t,const int*par,int al,const int*w,const int*grp,const int*need,int pen,long lim,int seed,int*out){ if(M>MX)return -2;
 S s;s.M=M;s.t=t;s.al=al;s.par=par;s.w=w;s.grp=grp;s.need=need;s.pen=pen;s.lim=lim;s.nodes=0;s.best=1<<29;s.sols=0;
 s.col[0]=0;int k=0;for(int i=1;i<=M;i++){s.col[i]=1-s.col[par[i]];k+=!s.col[i];s.ad[i].push_back(par[i]);s.ad[par[i]].push_back(i);}s.k=k;
 if(seed)for(int i=0;i<=M;i++)for(size_t j=s.ad[i].size();j>1;j--){seed=(seed*1103515245u+12345u)&0x7fffffff;swap(s.ad[i][j-1],s.ad[i][(seed>>8)%j]);}
 memset(s.pos,-1,sizeof s.pos);memset(s.at,-1,sizeof s.at);memset(s.us,0,sizeof s.us);s.pos[0]=0;s.at[0]=0;s.rec(M);
 if(s.best==1<<29)return s.nodes>lim?-3:-1; for(int i=1;i<=M;i++)out[i]=s.bp[i];return s.best;}
// tail : the plan itself, node by node, on a finished or stuck line: a waiting node goes in alone at a sorted gap (README 24, T1/T2), or two go in together (T4: old arcs keep their
// places, the two gaps are chosen so that all lengths come out different).  Nothing old is re-numbered.  v stays on slot 0.  Random choice among legal inserts; `tries` runs; keeps the best.
#include <random>
extern "C" int tail(int N,const int*par,const int*order,int m0,int tries,int seed,int pairs,int*out,int*np){
 mt19937 g(seed); int best=-1; vector<vector<int>>ch(N);for(int i=0;i<N;i++)if(par[i]>=0)ch[par[i]].push_back(i);
 for(int tr=0;tr<tries;tr++){ vector<int>o(order,order+m0);vector<int>P(N,-1);int cp=0;
  while((int)o.size()<N){int m=o.size();for(int i=0;i<m;i++)P[o[i]]=i; vector<int>lo(m),hi(m);for(int u:o)if(par[u]>=0){int a=P[u],b=P[par[u]];if(a>b)swap(a,b);lo[b-a]=a;hi[b-a]=b;}
   vector<int>ov(m+2);for(int L=1;L<m;L++){ov[lo[L]+1]++;ov[hi[L]+1]--;}for(int i=1;i<=m;i++)ov[i]+=ov[i-1];
   vector<vector<int>>wt(m);bool any=false;for(int i=0;i<m;i++)for(int c:ch[o[i]])if(P[c]<0){wt[i].push_back(c);any=true;} if(!any)break;
   vector<pair<int,int>>mv;int A=0,B=m;for(int k=0;k<m;k++){if(k){A=max(A,lo[m-k]);B=min(B,hi[m-k]);} for(int q=max(1,A+1);q<=min(B,m);q++)if(ov[q]==k){int h=m-1-k;for(int s:{q+h,q-h-1})if(s>=0&&s<m&&(s>=q||s<q)&&!wt[s].empty())mv.push_back({q,wt[s][g()%wt[s].size()]});}if(A>=B)break;}
   if(mv.size()&&!(pairs&&g()%6==0)){auto x=mv[g()%mv.size()];o.insert(o.begin()+x.first,x.second);continue;}
   if(!pairs)break; struct X{int a,b,u,w;};vector<X>pv; vector<int>us(m+3,0);int st=0;
   for(int a=1;a<=m;a++)for(int b=a;b<=m;b++){ // two new nodes: one before old slot a, one before old slot b (a<=b)
     st++;bool ok=true;for(int L=m-1;L>=1&&ok;L--){int z=L+(lo[L]<a&&a<=hi[L])+(lo[L]<b&&b<=hi[L]);if(us[z]==st)ok=false;us[z]=st;} if(!ok)continue;
     int q[2],c=0;for(int z=1;z<=m+1;z++)if(us[z]!=st)q[c++]=z; int sa=a,sb=b+1; auto np_=[&](int i){return i+(i>=a)+(i>=b);};
     auto old=[&](int s)->int{if(s<0||s>m+1||s==sa||s==sb)return -1;return s-(s>sa)-(s>sb);};
     for(int f=0;f<2;f++){int la=q[f],lb=q[1-f];
       for(int d1:{-1,1})for(int d2:{-1,1}){int i=old(sa+d1*la),j=old(sb+d2*lb);
         if(i>=0&&j>=0&&wt[i].size()&&wt[j].size()){int u=wt[i][g()%wt[i].size()],w=wt[j][g()%wt[j].size()];if(u!=w)pv.push_back({a,b,u,w});}}
       if(sb-sa==lb)for(int d:{-1,1}){int i=old(sa+d*la);if(i>=0)for(int u:wt[i])if(ch[u].size())pv.push_back({a,b,u,ch[u][g()%ch[u].size()]});}
       if(sb-sa==la)for(int d:{-1,1}){int j=old(sb+d*lb);if(j>=0)for(int w:wt[j])if(ch[w].size())pv.push_back({a,b,ch[w][g()%ch[w].size()],w});}}}
   if(pv.empty()){if(mv.empty())break;auto x=mv[g()%mv.size()];o.insert(o.begin()+x.first,x.second);continue;} auto x=pv[g()%pv.size()];o.insert(o.begin()+x.b,x.w);o.insert(o.begin()+x.a,x.u);cp++;}
  if((int)o.size()>best){best=o.size();for(int i=0;i<best;i++)out[i]=o[i];*np=cp;if(best==N)break;}}
 return best;}
// profile : a rooted piece (node 1 = root, 12 nodes at most), root with t slots behind it on its side, all arcs over the throat.
// For node p: which depths d can it have?  Returns the bit mask of depths; wit[d*(M+1)+i] = offset of node i (as in fill, q at depth t).  p=1 gives just "possible or not".
namespace{ struct Q:S{int p;unsigned long long got;int*wit;int full; void rec2(int L){if(++nodes>lim||full==0)return; while(L>0&&us[L])L--;
  if(L==0){int d=col[p]?pos[p]-(t+k+1):t+k-pos[p]; if(!(got>>d&1)){got|=1ull<<d;full--;for(int i=1;i<=M;i++)wit[d*(M+1)+i]=pos[i];}return;}
  if(pos[p]>=0){int d=col[p]?pos[p]-(t+k+1):t+k-pos[p];if(got>>d&1)return;}
  int un[16],u,u2[16],v2;
  for(int a=0;a+L<=t+M;a++){if(a>0&&a<=t)continue;int b=a+L;if(b<=t)continue;int x=at[a],y=at[b]; if(x>=0&&y>=0)continue;
   if(x>=0||y>=0){int q=x>=0?x:y,s=x>=0?b:a;int last=-1;for(int m:ad[q])if(pos[m]<0&&side(m,s)){ if(ad[m].size()==1&&m!=p){if(last==1)continue;last=1;} if(place(m,s,un,u)){rec2(L-1);un_(m,un,u);}}}
   else for(int m=1;m<=M;m++)if(pos[m]<0&&par[m]>0&&pos[par[m]]<0){int q=par[m];for(int o=0;o<2;o++){int i=o?q:m,j=o?m:q;if(!side(i,a)||!side(j,b))continue;
      if(place(i,a,un,u)){if(place(j,b,u2,v2)){rec2(L-1);un_(j,u2,v2);}un_(i,un,u);}}}}}
};}
extern "C" unsigned long long profile(int M,int t,const int*par,int p,long lim,int*wit,int*done){
 Q s;s.M=M;s.t=t;s.al=1;s.par=par;s.lim=lim;s.nodes=0;s.p=p;s.got=0;s.wit=wit;s.best=1;s.sols=0;s.col[0]=0;int k=0;
 for(int i=1;i<=M;i++){s.col[i]=1-s.col[par[i]];k+=!s.col[i];s.ad[i].push_back(par[i]);s.ad[par[i]].push_back(i);}s.k=k;s.full=p==1?1:(s.col[p]?M-k:k);
 memset(s.pos,-1,sizeof s.pos);memset(s.at,-1,sizeof s.at);memset(s.us,0,sizeof s.us);s.pos[0]=0;s.at[0]=0;
 int un[16],u; if(t+M>38||!s.place(1,M,un,u))return 0; s.rec2(M); *done=s.nodes<=lim; return s.got;}
// profile2 : the same for two nodes p, q at once: got[dp] = mask of dq; wit[(dp*13+dq)*(M+1)+i]
namespace{ struct Q2:S{int p,q;int*got;int*wit;int cnt; int dep(int x){return col[x]?pos[x]-(t+k+1):t+k-pos[x];}
 void rec3(int L){if(++nodes>lim)return; while(L>0&&us[L])L--;
  if(L==0){int d=dep(p),e=dep(q); if(!(got[d]>>e&1)){got[d]|=1<<e;cnt++;for(int i=1;i<=M;i++)wit[(d*13+e)*(M+1)+i]=pos[i];}return;}
  if(pos[p]>=0&&pos[q]>=0&&(got[dep(p)]>>dep(q)&1))return;
  int un[16],u,u2[16],v2;
  for(int a=0;a+L<=t+M;a++){if(a>0&&a<=t)continue;int b=a+L;if(b<=t)continue;int x=at[a],y=at[b]; if(x>=0&&y>=0)continue;
   if(x>=0||y>=0){int z=x>=0?x:y,s=x>=0?b:a;int last=-1;for(int m:ad[z])if(pos[m]<0&&side(m,s)){ if(ad[m].size()==1&&m!=p&&m!=q){if(last==1)continue;last=1;} if(place(m,s,un,u)){rec3(L-1);un_(m,un,u);}}}
   else for(int m=1;m<=M;m++)if(pos[m]<0&&par[m]>0&&pos[par[m]]<0){int z=par[m];for(int o=0;o<2;o++){int i=o?z:m,j=o?m:z;if(!side(i,a)||!side(j,b))continue;
      if(place(i,a,un,u)){if(place(j,b,u2,v2)){rec3(L-1);un_(j,u2,v2);}un_(i,un,u);}}}}}
};}
extern "C" int profile2(int M,int t,const int*par,int p,int q,long lim,int*got,int*wit){
 Q2 s;s.M=M;s.t=t;s.al=1;s.par=par;s.lim=lim;s.nodes=0;s.p=p;s.q=q;s.got=got;s.wit=wit;s.cnt=0;s.best=1;s.sols=0;s.col[0]=0;int k=0;
 for(int i=1;i<=M;i++){s.col[i]=1-s.col[par[i]];k+=!s.col[i];s.ad[i].push_back(par[i]);s.ad[par[i]].push_back(i);}s.k=k;for(int i=0;i<13;i++)got[i]=0;
 memset(s.pos,-1,sizeof s.pos);memset(s.at,-1,sizeof s.at);memset(s.us,0,sizeof s.us);s.pos[0]=0;s.at[0]=0;
 int un[16],u; if(t+M>38||!s.place(1,M,un,u))return 0; s.rec3(M);return s.cnt;}
