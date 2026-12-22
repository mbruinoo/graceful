// Spiders with v (slot 0) in the centre: upward search. Set S(legs) = lines got by a leaf insert from smaller spiders inside the target, then
// closed under re-numberings that move at most J brackets (tree kept), stopped at W lines. It is exact (a true NO) only when no set hit the cap.
// usage: spid J W seed leg leg ...   ALL=1: report every smaller leg vector missed
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8; typedef unsigned long long U;
struct L{int N;array<u8,128>i;}; // left end of bracket of length l at i[l-1]
struct H{size_t operator()(const string&s)const{return hash<string>()(s);}};
typedef vector<int> V; int J;size_t W;V tgt;mt19937 rg;
string key(const L&x){return string((const char*)x.i.data(),x.N);}
bool legs(const L&x,V&o){static thread_local int a[130][2];static thread_local u8 dg[130];int n=x.N+1;memset(dg,0,n);V ch;for(int l=1;l<=x.N;l++){int p=x.i[l-1],q=p+l;if(p==0){ch.push_back(q);if(dg[q]==2)return false;a[q][dg[q]++]=0;}else{if(dg[p]==2||dg[q]==2)return false;a[p][dg[p]++]=q;a[q][dg[q]++]=p;}}
  o.clear();int tot=0;for(int c:ch){int pr=0,u=c,k=1;while(dg[u]==2){int w=a[u][0]==pr?a[u][1]:a[u][0];if(w==0)return false;pr=u;u=w;k++;if(k>n)return false;}o.push_back(k);tot+=k;}if(tot!=x.N)return false;sort(o.rbegin(),o.rend());return true;}
bool fits(const V&a){if(a.size()>tgt.size())return false;for(size_t i=0;i<a.size();i++)if(a[i]>tgt[i])return false;return true;}
template<class F>void moves(const L&x,const V&lg,F f){int N=x.N,n=N+1;vector<int>dg(n);for(int l=1;l<=N;l++)dg[x.i[l-1]]++,dg[x.i[l-1]+l]++;int D=lg.size();dg[0]=2-(int)(D-(int)dg[0]); // v may have D
  // dg[v] is kept as 2 when full
  vector<int>R(J);V o;L y=x;
  function<void(int,int)>place=[&](int t,int J2){if(t==J2){if(legs(y,o)&&o==lg)f(y);return;}int l=R[t];
     for(int s=0;s+l<=N;s++)if(dg[s]<2&&dg[s+l]<2&&(s!=x.i[l-1])){dg[s]++;dg[s+l]++;y.i[l-1]=s;place(t+1,J2);dg[s]--;dg[s+l]--;}y.i[l-1]=x.i[l-1];};
  function<void(int,int,int)>pick=[&](int t,int from,int J2){if(t==J2){place(0,J2);return;}for(int l=from;l<=N;l++){R[t]=l;int p=x.i[l-1];dg[p]--;dg[p+l]--;pick(t+1,l+1,J2);dg[p]++;dg[p+l]++;}};
  for(int j=1;j<=J;j++)pick(0,1,j);}
template<class F>void ins(const L&x,F f){int N=x.N;for(int s=1;s<=N+1;s++){int K=0,mn=999;for(int l=1;l<=N;l++){int i=x.i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<0||q>N+1)continue;L y;y.N=N+1;for(int l=1;l<=N;l++){int i=x.i[l-1],j=i+l;int a=i+(i>=s),b=j+(j>=s);y.i[b-a-1]=a;}y.i[d-1]=min(s,q);V o;if(legs(y,o)&&fits(o))f(y,o);}}}
int main(int c,char**v){J=atoi(v[1]);W=atol(v[2]);rg.seed(atoi(v[3]));for(int i=4;i<c;i++)tgt.push_back(atoi(v[i]));sort(tgt.rbegin(),tgt.rend());int tot=accumulate(tgt.begin(),tgt.end(),0);
 map<V,vector<L>>cur;L e;e.N=1;e.i[0]=0;cur[{1}]={e};bool cap=false;long miss=0;
 for(int s=1;s<=tot;s++){map<V,vector<L>>nx;map<V,unordered_set<string>>seen;
   vector<pair<const V,vector<L>>*>kk;for(auto&kv:cur)kk.push_back(&kv);
   #pragma omp parallel for schedule(dynamic,1)
   for(size_t g=0;g<kk.size();g++){auto&kv=*kk[g];auto&A=kv.second;mt19937 rg(s*1000+g);unordered_set<string>S;for(auto&x:A)S.insert(key(x));if(A.size()>W){shuffle(A.begin(),A.end(),rg);A.resize(W);cap=true;}
     if(J)for(size_t i=0;i<A.size();i++){if(A.size()>=W){cap=true;break;}L x=A[i];moves(x,kv.first,[&](const L&y){if(A.size()<W&&S.insert(key(y)).second)A.push_back(y);});}
   }
   if(s==tot){printf("FOUND %zu lines%s J=%d legs",cur.begin()->second.size(),cap?" (cap hit)":" (exact)",J);for(int g:tgt)printf(" %d",g);printf(" :");for(int l=s;l;l--)printf(" %d-%d",cur.begin()->second[0].i[l-1],cur.begin()->second[0].i[l-1]+l);puts("");
     if(getenv("DEG")){auto&A=cur.begin()->second;const V&lg=cur.begin()->first;int T=min<int>(atoi(getenv("DEG")),A.size());double sm=0,sq=0;int z=0,le=0;
       #pragma omp parallel for schedule(dynamic,1)
       for(int t=0;t<T;t++){L x=A[(size_t)t*A.size()/T];unordered_set<string>S;moves(x,lg,[&](const L&y){S.insert(key(y));});
         #pragma omp critical
         {double k=S.size();sm+=k;sq+=k*(k-1);z+=k==0;le+=k==1;}}
       printf("   neighbours of a line: mean %.2f, none %.3f, one %.3f, mean seen by a walker (excess) %.2f, of %d lines\n",sm/T,(double)z/T,(double)le/T,sm?sq/sm:0,T);}
     if(getenv("DIST")){auto&A=cur.begin()->second;const V&lg=cur.begin()->first;int T=atoi(getenv("DIST"));size_t C=getenv("CAPB")?atol(getenv("CAPB")):3000;set<int>ls(lg.begin(),lg.end());map<int,vector<int>>D;map<int,vector<long>>Q;
       #pragma omp parallel for schedule(dynamic,1)
       for(int t=0;t<T;t++){mt19937 r(t);L x0=A[r()%A.size()];map<int,int>dist;map<int,long>vis;vector<pair<L,int>>B{{x0,0}};unordered_set<string>S{key(x0)};bool capd=false;auto save=tgt;
         auto look=[&](const L&x,int d){int N=x.N;for(int s=1;s<=N+1;s++){int K=0,mn=999;for(int l=1;l<=N;l++){int i=x.i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int e=N+1-K;for(int q:{s-e,s+e}){if(q<0||q>N+1)continue;L y;y.N=N+1;for(int l=1;l<=N;l++){int i=x.i[l-1],j=i+l,a=i+(i>=s),b=j+(j>=s);y.i[b-a-1]=a;}y.i[e-1]=min(s,q);V o;if(!legs(y,o)||o.size()!=lg.size())continue;for(size_t k=0;k<o.size();k++)if(o[k]!=lg[k]){if(!dist.count(lg[k]))dist[lg[k]]=d,vis[lg[k]]=B.size();break;}}}};
         look(x0,0);for(size_t i=0;i<B.size()&&dist.size()<ls.size();i++){if(B.size()>=C){capd=true;break;}auto[x,d]=B[i];moves(x,lg,[&](const L&y){if(dist.size()<ls.size()&&S.insert(key(y)).second){B.push_back({y,d+1});look(y,d+1);}});}
         #pragma omp critical
         for(int l:ls){D[l].push_back(dist.count(l)?dist[l]:(capd?98:99));if(dist.count(l))Q[l].push_back(vis[l]);}}
       for(int l:ls){auto&d=D[l];map<int,int>h;for(int x:d)h[x]++;printf("   feed leg %d: steps",l);for(auto&e:h)if(e.first==98)printf("  cap:%d",e.second);else if(e.first==99)printf("  never:%d",e.second);else printf(" %d:%d",e.first,e.second);auto q=Q[l];sort(q.begin(),q.end());printf("   lines looked at, median %ld\n",q.empty()?0:q[q.size()/2]);}}
     return 0;}
   for(auto&kv:cur){auto&A=kv.second;
     for(auto&x:A)ins(x,[&](const L&y,const V&o){if(seen[o].insert(key(y)).second)nx[o].push_back(y);});}
   if(getenv("ALL")){V o(tgt.size());function<void(size_t,int)>r=[&](size_t i,int left){if(i==tgt.size()){if(left)return;V p;for(int g:o)if(g)p.push_back(g);if(!nx.count(p)){miss++;printf(" missed");for(int g:p)printf(" %d",g);puts("");}return;}int hi=min(tgt[i],i?o[i-1]:999);for(int g=0;g<=min(hi,left);g++)o[i]=g,r(i+1,left-g);};r(0,s+1);}
   cur=nx;if(cur.empty())break;}
 printf("NOT FOUND%s J=%d legs",cap?" (cap hit, no answer)":" (exact NO)",J);for(int g:tgt)printf(" %d",g);puts("");}
