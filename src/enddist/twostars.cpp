// Node v joined to the centres of two stars with a >= b leaves (n = a+b+3). For every (a,b): the least distance of v's
// number from an end of the line over ALL graceful labellings. Exact, polynomial: fix the numbers x,p,q of v and the two
// centres. Every other number m is a leaf of p (length |m-p|) or of q (length |m-q|). Lengths are the vertices of a graph,
// each m an edge between its two lengths; a graceful labelling orients every edge so that every length is hit once, so each
// component has one cycle and at most two orientations; which a are reached is a subset sum. Usage: ./twostars NMAX
#include <bits/stdc++.h>
using namespace std;
typedef bitset<512> B;
int main(int c,char**v){ int N=atoi(v[1]);
 for(int n=5;n<=N;n++){ vector<int> best(n,1<<30); 
  for(int x=0;2*x<=n-1;x++) for(int p=0;p<n;p++) if(p!=x) for(int q=0;q<n;q++) if(q!=x&&q!=p){
   int d1=abs(x-p),d2=abs(x-q); if(d1==d2) continue;
   vector<vector<array<int,3>>> g(n); bool ok=true; // (other length, m, 1 if this end is the p-length)
   vector<int> lp(n),lq(n); vector<vector<int>> in(n);
   auto bad=[&](int d){return d==d1||d==d2;};
   for(int m=0;m<n&&ok;m++) if(m!=x&&m!=p&&m!=q){ lp[m]=abs(m-p); lq[m]=abs(m-q); if(bad(lp[m])&&bad(lq[m])) ok=false; if(!bad(lp[m])) in[lp[m]].push_back(m); if(!bad(lq[m])&&lq[m]!=lp[m]) in[lq[m]].push_back(m); }
   if(!ok) continue;
   // peel lengths with a single candidate; the rest are cycles
   vector<int> to(n,-1),deg(n); vector<char> done(n,0); vector<int> st; int cnt=0;
   for(int d=1;d<n;d++) if(!bad(d)){ deg[d]=in[d].size(); if(!deg[d]) ok=false; if(deg[d]==1) st.push_back(d);} 
   if(!ok) continue;
   B S; S[0]=1; int fixed=0;
   auto assign=[&](int m,int d,int&sum){ to[m]=d; if(lp[m]==d&&lq[m]!=d) sum++; };
   // forced numbers (one end forbidden) also start a peel: they take their only length
   vector<int> fq; for(int m=0;m<n;m++) if(m!=x&&m!=p&&m!=q&&(bad(lp[m])||bad(lq[m]))) fq.push_back(m);
   bool amb=false;
   auto take=[&](int m,int d){ if(done[d]||to[m]>=0){ok=false;return;} if(lp[m]==lq[m]) amb=true; assign(m,d,fixed); done[d]=1; for(int y:in[d]) if(to[y]<0){ int o=lp[y]==d?lq[y]:lp[y]; if(bad(o)||done[o]) {ok=false;return;} fq.push_back(y);} int o=lp[m]==d?lq[m]:lp[m]; if(o!=d&&!bad(o)&&!done[o]){ deg[o]--; if(!deg[o]) ok=false; else if(deg[o]==1) st.push_back(o);} };
   while(ok&&(!fq.empty()||!st.empty())){ if(!fq.empty()){ int m=fq.back(); fq.pop_back(); if(to[m]>=0) continue; int d=(bad(lp[m])||done[lp[m]])?lq[m]:lp[m]; if(bad(d)||done[d]){ok=false;break;} take(m,d);} else { int d=st.back(); st.pop_back(); if(done[d]) continue; int w=-1; for(int y:in[d]) if(to[y]<0) w=y; if(w<0){ok=false;break;} take(w,d);} }
   if(!ok) continue; int pairs=0; // |m-p|=|m-q| only for the midpoint: it may go to either centre
   S<<=fixed; if(amb) S|=S<<1;
   for(int d=1;d<n&&ok;d++) if(!bad(d)&&!done[d]){ // a component left over: two orientations round its cycle
     int cp=0,len=0,cur=d,m=-1; for(int y:in[d]) if(to[y]<0){m=y;break;} if(m<0){ok=false;break;}
     do{ len++; done[cur]=1; to[m]=cur; if(lp[m]==cur) cp++; int nx=lp[m]==cur?lq[m]:lp[m]; cur=nx; if(cur==d) break; int m2=-1; for(int y:in[cur]) if(y!=m&&to[y]<0) m2=y; if(m2<0){ok=false;break;} m=m2; }while(true);
     if(ok) S=(S<<cp)|(S<<(len-cp)); }
   if(!ok) continue; for(int a=0;a<=n-3;a++) if(S[a]) best[a]=min(best[a],x);
  }
  int w=-1; string who; for(int a=(n-3+1)/2;a<=n-3-1;a++){ int b=n-3-a; int k=min(best[a],best[b]); if(k>w){w=k;who="";} if(k==w) who+=" "+to_string(a)+"+"+to_string(b);} 
  printf("n=%d worst distance %s at%s\n",n,w>=(1<<30)?"NONE":to_string(w).c_str(),who.substr(0,90).c_str()); fflush(stdout);} }
