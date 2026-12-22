// fin R M B NMAX NODELIM ALPHABET : last pieces. Words of exactly R letters, x1 on slot 0, ANY graceful line. Cones on the grid 0..M as in cones.cpp.
// env TL seconds, FREE=1: x1 anywhere (whole trees). Output: F pattern | K L ... | vectors | nodes in slot order
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std;typedef vector<int>V;int R,M,B,NM;long long LIM;V AL;bool FREE;mutex mu;long long stp=0;
struct P{V p;int d;vector<char>g;long long left;vector<string>out;set<string>seen;V mul;int sz;};
struct E{P*q;V K,L;int m=0,par[40],tp[40],gr[40],at[40],pos[40];long long nodes=0;
 void init(){int px=-1;for(int i=0;i<R;i++){int x=m++;tp[x]=0;gr[x]=i;par[x]=px;px=x;for(int j=0;j<K[i];j++){tp[m]=2;par[m]=x;gr[m]=i;m++;}if(L[i]>=0){int y=m++;tp[y]=1;gr[y]=i;par[y]=x;for(int j=0;j<L[i];j++){tp[m]=3;par[m]=y;gr[m]=i;m++;}}}for(int i=0;i<40;i++)at[i]=pos[i]=-1;}
 void put(int v,int d){pos[d]=v;at[v]=d;}void rem(int v){pos[at[v]]=-1;at[v]=-1;}
 bool fl(int v){return tp[v]<2||!(tp[v-1]==tp[v]&&par[v-1]==par[v]&&at[v-1]<0);}
 bool fit(int v,int d){return FREE||((v==0)==(d==0));}
 void leaf(){V lv;for(int y=1;y<m;y++)if(tp[y]==2)lv.push_back(y);int c=lv.size();vector<unsigned>U(m),S(m);for(int v=1;v<m;v++){int a=at[v],b=at[par[v]];if(a>b)swap(a,b);for(int i=0;i<c;i++){int y=lv[i];if(a<at[y]&&at[y]<b)U[v]|=1u<<i;if(abs(at[y]-at[par[y]])<b-a)S[v]|=1u<<i;}}
  set<V>vs;auto ck=[&](unsigned D){for(int v=1;v<m;v++)if(__builtin_popcount(U[v]&D)!=__builtin_popcount(S[v]&D))return;V w(R,0);for(int i=0;i<c;i++)if(D>>i&1)w[gr[lv[i]]]++;vs.insert(w);};for(int i=0;i<c;i++){ck(1u<<i);for(int j=i+1;j<c;j++){ck(1u<<i|1u<<j);for(int l=j+1;l<c;l++)ck(1u<<i|1u<<j|1u<<l);}}
  if(!FREE){V w(R,0);w[0]=1;vs.insert(w);}   // x1 on slot 0: a leaf at the far end
  string key;for(int x:K)key+=to_string(x)+",";for(auto&w:vs){key+="|";for(int x:w)key+=to_string(x)+",";}lock_guard<mutex>lk(mu);if(!q->seen.insert(key).second)return;
  vector<char>vis(q->sz,0);V st;int o=0;for(int i=0;i<R;i++){if(K[i]>M)return;o+=K[i]*q->mul[i];}st.push_back(o);vis[o]=1;int nw=0;while(st.size()){int x=st.back();st.pop_back();if(!q->g[x])q->g[x]=1,nw++;for(auto&w:vs){int y=x;bool ok=true;for(int i=0;i<R;i++){if(x/q->mul[i]%(M+1)+w[i]>M){ok=false;break;}y+=w[i]*q->mul[i];}if(ok&&!vis[y])vis[y]=1,st.push_back(y);}}
  q->left-=nw;if(!nw)return;string s="F ";for(int z:q->p)s+=to_string(z)+",";s.back()=' ';s+="|";for(int i=0;i<R;i++)s+=" "+to_string(K[i])+" "+to_string(L[i]);s+=" |";for(auto&w:vs){s+=" ";for(int x:w)s+=to_string(x)+",";s.pop_back();}s+=" |";for(int i=0;i<m;i++)s+=string(" ")+"xykl"[tp[pos[i]]]+to_string(gr[pos[i]]+1);q->out.push_back(s);}
 void go(int len){if(!q->left||++nodes>LIM)return;if(!len){leaf();return;}for(int i=0;i+len<m;i++){int u=pos[i],v=pos[i+len];
   if(u>=0&&v>=0){if(par[u]==v||par[v]==u)go(len-1);}
   else if(u>=0||v>=0){int z=u>=0?u:v,d=u>=0?i+len:i;for(int w=0;w<m;w++)if(at[w]<0&&(par[w]==z||par[z]==w)&&fl(w)&&fit(w,d)){put(w,d);go(len-1);rem(w);}}
   else for(int w=1;w<m;w++)if(at[w]<0&&at[par[w]]<0&&fl(w))for(int f=0;f<2;f++){int a=f?w:par[w],b=f?par[w]:w;if(fit(a,i)&&fit(b,i+len)){put(a,i);put(b,i+len);go(len-1);rem(a);rem(b);}}}}};
int main(int c,char**v){R=atoi(v[1]);M=atoi(v[2]);B=atoi(v[3]);NM=atoi(v[4]);LIM=atoll(v[5]);{istringstream i(v[6]);string z;while(getline(i,z,','))AL.push_back(stoi(z));}FREE=getenv("FREE");double TL=getenv("TL")?atof(getenv("TL")):20;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<P*>W;V w(R,0);while(1){P*q=new P;for(int z:w)q->p.push_back(AL[z]);q->d=R;q->sz=1;for(int i=0;i<R;i++)q->mul.push_back(q->sz),q->sz*=M+1;q->g.assign(q->sz,0);q->left=q->sz;W.push_back(q);int i=R-1;while(i>=0&&++w[i]==(int)AL.size())w[i--]=0;if(i<0)break;}
 atomic<size_t>nx{0};double each=TL*4/W.size();auto job=[&]{for(size_t i;(i=nx++)<W.size();){P*q=W[i];double te=el()+each;vector<pair<int,V>>S;V b(R,0);while(1){int n=0;for(int j=0;j<R;j++)n+=2+b[j]+q->p[j];if(n<=NM)S.push_back({n,b});int j=R-1;while(j>=0&&++b[j]>B)b[j--]=0;if(j<0)break;}sort(S.begin(),S.end());for(auto&s:S){if(!q->left||el()>te)break;E e;e.q=q;e.K=s.second;e.L=q->p;e.init();e.go(e.m-1);if(e.nodes>LIM)stp++;}}};
 vector<thread>T;for(int i=0;i<4;i++)T.emplace_back(job);for(auto&t:T)t.join();for(auto q:W)for(auto&s:q->out)puts(s.c_str());int op=0;for(auto q:W)if(q->left){op++;if(op<9){fprintf(stderr," [");for(int z:q->p)fprintf(stderr,"%d ",z);fprintf(stderr,"] left %lld:",q->left);int k=0;for(int x=0;x<q->sz&&k<14;x++)if(!q->g[x]){k++;fputs(" ",stderr);for(int i=0;i<R;i++)fprintf(stderr,"%d",x/q->mul[i]%(M+1));}fputs("\n",stderr);}}fprintf(stderr,"length %d: patterns %zu open %d (stopped %lld, %.0f s)\n",R,W.size(),op,stp,el());}
