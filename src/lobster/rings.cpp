// All rings (lines with a gap under every arc) for every class word of 1..R letters; prints  word s t  for s,t <= D.
// rings R D NMAX NODELIM letter letter ...   letter = K,L  with K = number or number+ ; L = -1 (no arm), number, or number+
// With LINES=1 the line itself is printed too: slots of A outside-in, then B inside-out, as tokens x1 y1 k1 l1.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; int R,D,NM;long long LIM;bool LN; struct Lt{int k,l;bool kp,lp;};vector<Lt>A; mutex mu; atomic<long long> stopped{0};
thread_local mt19937_64 rg{random_device{}()};
struct E{bool rnd=false;int k,m=0,na=0,nb=0;int par[64],sd[64],tp[64],gr[64],at[64]={0},pos[2][64];long long nodes=0;int x1,xk;vector<int>need;vector<string>out;vector<char>got;bool full=false;int ngot=0;
 void init(const vector<int>&w,const vector<int>&K,const vector<int>&L){k=w.size();int px=-1;for(int i=0;i<k;i++){int x=m++;tp[x]=0;gr[x]=2*i;par[x]=px;sd[x]=i%2;if(!i)x1=x;xk=x;px=x;for(int j=0;j<K[i];j++){tp[m]=2;par[m]=x;sd[m]=1-i%2;gr[m]=2*i;m++;}
   if(L[i]>=0){int y=m++;tp[y]=1;gr[y]=2*i;par[y]=x;sd[y]=1-i%2;for(int j=0;j<L[i];j++){tp[m]=3;par[m]=y;sd[m]=i%2;gr[m]=2*i+1;m++;}}
   if(A[w[i]].kp)need.push_back(2*i);if(A[w[i]].lp)need.push_back(2*i+1);} for(int i=0;i<m;i++)(sd[i]?nb:na)++;memset(pos,-1,sizeof pos);}
 bool clean(int y){int ly=at[y]+at[par[y]]-1;for(int v=1;v<m;v++)if(v!=y){int u=par[v];int o=sd[u]==sd[y]?u:v;if((at[o]>at[y])!=(at[u]+at[v]-1>ly))return false;}return true;}
 // s = -1: first piece (any slot, doubling allowed outside x1); t = -1: last piece (any depth, doubling allowed below xk). seen has (D+2)^2 places, -1 last.
 void leaf(vector<char>&seen){int s0=na-at[x1],t0=at[xk]-1;vector<char>cl(m,2);for(int fs=0;fs<2;fs++)for(int ft=0;ft<2;ft++){if(!fs&&s0>D||!ft&&t0>D)continue;int s=fs?D+1:s0,t=ft?D+1:t0;if(seen[s*(D+2)+t])continue;bool all=true;
   for(int g:need){if(g==0&&s0==0)continue;if(g==2*(k-1)&&t0==0)continue;bool ok=false;for(int y=1;y<m&&!ok;y++)if(tp[y]>=2&&gr[y]==g){if(!fs&&sd[y]==0&&at[y]>at[x1])continue;if(!ft&&sd[y]==sd[xk]&&at[y]<at[xk])continue;if(cl[y]==2)cl[y]=clean(y);ok=cl[y];}if(!ok){all=false;break;}}
   if(!all)continue;seen[s*(D+2)+t]=1;string o=to_string(fs?-1:s)+" "+to_string(ft?-1:t);if(LN){o+=" :";static const char*N[]={"x","y","k","l"};for(int i=na;i;i--)o+=string(" ")+N[tp[pos[0][i]]]+to_string(gr[pos[0][i]]/2+1);o+=" |";for(int i=1;i<=nb;i++)o+=string(" ")+N[tp[pos[1][i]]]+to_string(gr[pos[1][i]]/2+1);}out.push_back(o);}}
 bool fl(int v){if(tp[v]<2)return true;return !(v>0&&tp[v-1]==tp[v]&&par[v-1]==par[v]&&!at[v-1]);}
 bool fits(int v,int d){return true;}
 void put(int v,int d){pos[sd[v]][d]=v;at[v]=d;}void rem(int v){pos[sd[v]][at[v]]=-1;at[v]=0;}
 // random order, stops after LIM nodes: used for long words
 void gor(int len,vector<char>&seen){if(++nodes>LIM)return;if(!len){leaf(seen);return;}array<int,4>c[600];int q=0;for(int p=max(1,len+1-nb);p<=min(na,len);p++){int d=len+1-p,u=pos[0][p],v=pos[1][d];
   if(u>=0&&v>=0){if(par[u]==v||par[v]==u)c[q++]={-1,0,0,0};}
   else if(u>=0||v>=0){int z=u>=0?u:v,S=u>=0?1:0,e=u>=0?d:p;for(int w=0;w<m;w++)if(!at[w]&&sd[w]==S&&(par[w]==z||par[z]==w)&&fl(w))c[q++]={w,e,-1,0};}
   else for(int w=1;w<m;w++)if(!at[w]&&!at[par[w]]&&fl(w)&&q<590){int a=sd[w]?par[w]:w,b=sd[w]?w:par[w];c[q++]={a,p,b,d};}}
  shuffle(c,c+q,rg);for(int i=0;i<q&&nodes<=LIM;i++){auto&x=c[i];if(x[0]<0)gor(len-1,seen);else{put(x[0],x[1]);if(x[2]>=0)put(x[2],x[3]);gor(len-1,seen);rem(x[0]);if(x[2]>=0)rem(x[2]);}}}
 void go(int len,vector<char>&seen){if(++nodes>LIM)return;if(!len){leaf(seen);return;}for(int p=max(1,len+1-nb);p<=min(na,len);p++){int q=len+1-p,u=pos[0][p],v=pos[1][q];
   if(u>=0&&v>=0){if(par[u]==v||par[v]==u)go(len-1,seen);}
   else if(u>=0||v>=0){int z=u>=0?u:v,S=u>=0?1:0,d=u>=0?q:p;for(int w=0;w<m;w++)if(!at[w]&&sd[w]==S&&(par[w]==z||par[z]==w)&&fl(w)&&fits(w,d)){put(w,d);go(len-1,seen);rem(w);}}
   else for(int w=1;w<m;w++)if(!at[w]&&!at[par[w]]&&fl(w)){int a=sd[w]?par[w]:w,b=sd[w]?w:par[w];if(fits(a,p)&&fits(b,q)){put(a,p);put(b,q);go(len-1,seen);rem(a);rem(b);}}}}
};
int main(int c,char**v){R=atoi(v[1]);D=atoi(v[2]);NM=atoi(v[3]);LIM=atoll(v[4]);LN=getenv("LINES");for(int i=5;i<c;i++){Lt a;string s=v[i];int q=s.find(',');string k=s.substr(0,q),l=s.substr(q+1);a.kp=k.back()=='+';a.lp=l.back()=='+';a.k=atoi(k.c_str());a.l=atoi(l.c_str());A.push_back(a);}
 vector<vector<int>>W;int MS=getenv("MS")?atoi(getenv("MS")):0;if(getenv("LIST")){ifstream f(getenv("LIST"));string l;while(f>>l){for(char&ch:l)if(ch==',')ch=' ';istringstream i(l);vector<int>w;int z;while(i>>z)w.push_back(z);W.push_back(w);}}else for(int r=1;r<=R;r++){vector<int>w(r,0);while(1){W.push_back(w);int i=r-1;while(i>=0&&++w[i]==(int)A.size())w[i--]=0;if(i<0)break;}}
 atomic<size_t>nx{0};auto job=[&]{for(size_t i;(i=nx++)<W.size();){auto&w=W[i];int r=w.size();vector<char>seen((D+2)*(D+2),0);string buf;
   // bases: a plus number may start from any smaller number >= 1 (clean leaf), or 0 at the ends
   vector<int>lo,hi;for(int j=0;j<r;j++){auto&a=A[w[j]];lo.push_back(a.kp?((j==0||j==r-1)?0:1):a.k);hi.push_back(a.k);lo.push_back(a.lp?1:a.l);hi.push_back(a.l);}
   for(int j=0;j<2*r;j++)if(lo[j]>hi[j])lo[j]=hi[j];vector<int>b=lo;if(MS){auto t0=chrono::steady_clock::now();set<string>res;while(chrono::duration<double,milli>(chrono::steady_clock::now()-t0).count()<MS){int n=0;for(int j=0;j<2*r;j++)b[j]=lo[j]+rg()%(hi[j]-lo[j]+1);for(int j=0;j<r;j++)n+=1+b[2*j]+(b[2*j+1]>=0?1+b[2*j+1]:0);if(n>NM||n<2)continue;E e;vector<int>K,L;for(int j=0;j<r;j++)K.push_back(b[2*j]),L.push_back(b[2*j+1]);e.init(w,K,L);e.gor(n-1,seen);for(auto&o:e.out){for(int z:w)buf+=to_string(z)+",";buf.back()=' ';buf+=o+"\n";}}}
   else while(1){int n=0;for(int j=0;j<r;j++)n+=1+b[2*j]+(b[2*j+1]>=0?1+b[2*j+1]:0);if(n<=NM){E e;vector<int>K,L;for(int j=0;j<r;j++)K.push_back(b[2*j]),L.push_back(b[2*j+1]);e.init(w,K,L);if(n==1){if(!seen[0]){seen[0]=1;for(string z:{"0 0","0 -1","-1 0","-1 -1"})e.out.push_back(LN?z+" : x1 |":z);}}else e.go(n-1,seen);if(e.nodes>LIM)stopped++;for(auto&o:e.out){for(int z:w)buf+=to_string(z)+",";buf.back()=' ';buf+=o+"\n";}}
     int j=2*r-1;while(j>=0&&++b[j]>hi[j]){b[j]=lo[j];j--;}if(j<0)break;}
   lock_guard<mutex>g(mu);fputs(buf.c_str(),stdout);}};
 vector<thread>T;for(int i=0;i<4;i++)T.emplace_back(job);for(auto&t:T)t.join();fprintf(stderr,"words %zu, stopped searches %lld\n",W.size(),(long long)stopped);}
