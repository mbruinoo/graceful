// exact.cpp: stdin = bracket strings of rooted trees (T, v). For each: all graceful lines with v on slot 0, up to symmetries of (T, v); how many are P lines.
// Longest bracket first: the bracket of length d is made by naming one slot next to a named dot, or by naming two slots with a fresh edge; every bracket closed on the way must have a new length.
// env FIRST=1 stop at the first P line; SEC=s give up after s seconds (answer "open"); RND=seed random order with restarts every CUT nodes (proves nothing when it finds nothing); JOBS threads.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long u;
static u mix(u x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
bool FIRST;double SEC;long RND,CUT,WB;
struct S{int n;vector<int>par;vector<vector<int>>C,A,TW;vector<u>h,nm;vector<int>pos,at,un,tc;u F=0,U=0;long long lines=0,good=0,nodes=0,lim=0;bool stop=false,tout=false;vector<int>show,leaf;chrono::steady_clock::time_point t0;mt19937_64 R;
 S(const string&s){vector<int>st;for(char c:s)if(c=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else if(c==')')st.pop_back();
  n=par.size();C.resize(n);A.resize(n);TW.resize(n);h.assign(n,1);nm.assign(n,7);for(int i=1;i<n;i++)C[par[i]].push_back(i),A[i].push_back(par[i]),A[par[i]].push_back(i);
  for(int i=n-1;i>=0;i--){for(int y:C[i])h[i]+=mix(h[y]^0x5555);h[i]=mix(h[i]);}for(int i=1;i<n;i++)nm[i]=mix(nm[par[i]]*31+h[i]);
  for(int i=0;i<n;i++)for(size_t j=0;j<C[i].size();j++)for(size_t k=0;k<j;k++)if(h[C[i][j]]==h[C[i][k]])TW[C[i][j]].push_back(C[i][k]);
  pos.assign(n,-1);at.assign(n,-1);tc.assign(n,0);for(auto&a:A)un.push_back(a.size());for(int i=1;i<n;i++)if(C[i].empty())leaf.push_back(i);F=(n==64?~0ULL:(1ULL<<n)-1);U=F&~1ULL;t0=chrono::steady_clock::now();}
 bool lns=false;int cur=99,cap=0;vector<int>best;
 bool okname(int x){if(lns)return true;for(;x>0&&!tc[x];x=par[x])for(int q:TW[x])if(!tc[q])return false;return true;}
 // put x on slot s; every bracket it closes must be new and at most d. returns mask of new lengths, 0 marks failure through ok
 bool put(int x,int s,int d,u&m){m=0;for(int y:A[x])if(pos[y]>=0){int l=abs(pos[y]-s);u b=1ULL<<l;if(l>d||!(U&b)||(m&b))return false;m|=b;}
  U&=~m;F&=~(1ULL<<s);pos[x]=s;at[s]=x;for(int y:A[x])un[y]--;for(int z=x;z>=0;z=par[z])tc[z]++;return true;}
 void take(int x,u m){int s=pos[x];U|=m;F|=1ULL<<s;pos[x]=-1;at[s]=-1;for(int y:A[x])un[y]++;for(int z=x;z>=0;z=par[z])tc[z]--;}
 static u rev(u x){x=__builtin_bswap64(x);x=((x>>4)&0x0f0f0f0f0f0f0f0fULL)|((x&0x0f0f0f0f0f0f0f0fULL)<<4);x=((x>>2)&0x3333333333333333ULL)|((x&0x3333333333333333ULL)<<2);return((x>>1)&0x5555555555555555ULL)|((x&0x5555555555555555ULL)<<1);}
 bool live(){u r=rev(F);for(int s=0;s<n;s++){int x=at[s];if(x<0||!un[x])continue;if(__builtin_popcountll((F>>s)&U)+__builtin_popcountll((r>>(63-s))&U)<un[x])return false;}return true;}
 bool off(int a,int b){u seen=0;int k=n-(b<99?2:1);for(int i=1;i<n;i++){int x=pos[i],y=pos[par[i]];if(x>y)swap(x,y);if(x==a||y==a||x==b||y==b)continue;int l=y-x-(x<a&&a<y)-(x<b&&b<y);if(seen>>l&1)return false;seen|=1ULL<<l;}return seen==((1ULL<<k)-2);}
 int miss(){int k=leaf.size();vector<char>one(k);set<u>g,a;for(int i=0;i<k;i++){a.insert(nm[leaf[i]]);if((one[i]=off(pos[leaf[i]],99)))g.insert(nm[leaf[i]]);}
  for(int i=0;i<k;i++)if(!one[i])for(int j=0;j<i;j++)if(!one[j]&&!(g.count(nm[leaf[i]])&&g.count(nm[leaf[j]]))&&off(pos[leaf[i]],pos[leaf[j]])){g.insert(nm[leaf[i]]);g.insert(nm[leaf[j]]);}
  return a.size()-g.size();}
 bool P(){int k=leaf.size();vector<char>one(k);set<u>g;for(int i=0;i<k;i++)if((one[i]=off(pos[leaf[i]],99)))g.insert(nm[leaf[i]]);
  for(int i=0;i<k;i++)if(!one[i])for(int j=0;j<i;j++)if(!one[j]&&!(g.count(nm[leaf[i]])&&g.count(nm[leaf[j]]))&&off(pos[leaf[i]],pos[leaf[j]])){g.insert(nm[leaf[i]]);g.insert(nm[leaf[j]]);}
  for(int x:leaf)if(!g.count(nm[x]))return false;return true;}
 void rec(int d){if(stop)return;nodes++;if(!(nodes&4095)&&SEC>0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>SEC){stop=tout=true;return;}if(lim&&nodes>lim){stop=true;return;}
  while(d&&!(U>>d&1))d--; if(!d){lines++;if(lns){int z=miss();if(pos!=best&&z<=cap){best=pos;cur=z;if(!z){good=1;show=pos;}stop=true;}return;}if(P()){if(!good++)show=pos;if(FIRST)stop=true;}return;}
  if(!live())return;struct M{int x,s,y,t;};vector<M>mv;
  for(int a=0;a+d<n;a++){int p=at[a],q=at[a+d];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int x=p>=0?p:q,s=p>=0?a+d:a;if(!un[x])continue;for(int y:A[x])if(pos[y]<0&&okname(y))mv.push_back({y,s,-1,0});}
   else for(int c=1;c<n;c++)if(pos[c]<0&&pos[par[c]]<0&&okname(c)){mv.push_back({c,a,par[c],a+d});mv.push_back({c,a+d,par[c],a});}}
  if(RND)shuffle(mv.begin(),mv.end(),R);
  for(auto&m:mv){u k,l;if(!put(m.x,m.s,d,k))continue;if(m.y<0){rec(d-1);}else{if(put(m.y,m.t,d,l)){rec(d-1);take(m.y,l);}}take(m.x,k);if(stop)return;}}
 // local search: from a graceful line lift a random set of dots, look for another graceful line that agrees elsewhere and serves at least as many leaf classes (now and then one less)
 void local(){u m;put(0,0,n,m);for(long r=0;;r++){double t=chrono::duration<double>(chrono::steady_clock::now()-t0).count();if(t>SEC){tout=true;return;}
   S w=*this;w.R.seed(RND*7919+r);mt19937_64 Q(RND*104729+r);w.lns=true;w.cap=99;
   for(int q=0;q<400&&w.best.empty();q++){w.stop=false;w.nodes=0;w.lim=2000*(1+q/20);w.rec(n-1);}   // a first line
   if(w.best.empty())continue;
   auto load=[&](const vector<int>&p){for(int i=1;i<n;i++)if(w.pos[i]>=0)w.take(i,w.bits(i));for(int i=1;i<n;i++){u k;w.put(i,p[i],n,k);}};
   int stale=0;double t1=SEC/6;auto s0=chrono::steady_clock::now();
   while(chrono::duration<double>(chrono::steady_clock::now()-s0).count()<t1&&!w.good){load(w.best);int k=4+Q()%7;
     // half of the time a connected bunch of dots or the dots of the shortest brackets, else any dots
     vector<int>c;for(int i=1;i<n;i++)c.push_back(i);shuffle(c.begin(),c.end(),Q);if(Q()%2){int x=c[0],s=w.pos[x];sort(c.begin(),c.end(),[&](int a,int b){return abs(w.pos[a]-s)<abs(w.pos[b]-s);});}
     for(int i=0;i<k&&i<(int)c.size();i++)w.take(c[i],w.bits(c[i]));
     w.stop=false;w.tout=false;w.nodes=0;w.lim=1500;w.cap=w.cur+(Q()%WB==0);w.rec(n-1);lines++;}
   if(w.good){good=1;show=w.show;return;}}}
 u bits(int x){u m=0;for(int y:A[x])if(pos[y]>=0)m|=1ULL<<abs(pos[x]-pos[y]);return m;}
 void run(){if(getenv("LNS")){local();return;}u m;put(0,0,n,m);if(!RND){rec(n-1);return;}
  for(long r=0;!tout&&!good;r++){R.seed(RND*1000003+r);S w=*this;w.stop=false;w.nodes=0;w.lines=0;w.lim=CUT;w.rec(n-1);lines+=w.lines;good+=w.good;if(w.good)show=w.show;if(w.tout)tout=true;if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>SEC)tout=true;}}
};
int main(){auto g=[](const char*k,double d){const char*e=getenv(k);return e?atof(e):d;};FIRST=g("FIRST",0);SEC=g("SEC",0);RND=g("RND",0);CUT=g("CUT",3000);WB=g("WB",40);vector<string>in;string l;while(cin>>l)in.push_back(l);
 atomic<size_t>nx{0};mutex mu;vector<thread>th;for(int t=0;t<g("JOBS",4);t++)th.emplace_back([&]{size_t i;while((i=nx++)<in.size()){S s(in[i]);s.run();double sec=chrono::duration<double>(chrono::steady_clock::now()-s.t0).count();lock_guard<mutex>k(mu);
  printf("%s %d lines %lld P %lld %s %.1fs |",in[i].c_str(),s.n,s.lines,s.good,s.good?"FOUND":s.tout?"open":"NONE",sec);for(int x:s.show)printf(" %d",x);puts("");fflush(stdout);}});for(auto&t:th)t.join();}
