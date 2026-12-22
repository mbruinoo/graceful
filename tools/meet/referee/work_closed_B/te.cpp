// te.cpp: exact decider for closed / two-ended builds. Written from scratch by referee B (22 Dec 2026).
// input lines:  "START e e e ..." with edges a-b on nodes 0..n-1 (n <= 64); START = a node, "all", or "3" with D3=1 (all nodes of degree >= 3)
// env: BX blocks of unused labels allowed (2 = TE, 1 = closed), XY=1 only steps on x and y (BX=1), CAP states kept per start (default 6e7), RST restarts
// output: "Y|N|? start n states edges" ; N only when the whole state space was exhausted.
// State = unused label set, shortest unused length, and for each placed node with children still to come: its label and the multiset of
// subtree shapes still to hang there. Nothing else matters for the future. Failed states kept as 128-bit hashes.
// Bracket m is put first (it can only be 0-m, and moving it to the front never adds a block).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef pair<u64,u64> K;
struct H{size_t operator()(const K&k)const{return k.first;}};
static u64 mx(u64 x){x+=0x9e3779b97f4a7c15ull;x=(x^(x>>30))*0xbf58476d1ce4e5b9ull;x=(x^(x>>27))*0x94d049bb133111ebull;return x^(x>>31);}
map<vector<int>,int> id; vector<vector<int>> ty; vector<vector<pair<int,int>>> mv; // type = sorted child types
int mk(vector<int> v){sort(v.begin(),v.end());auto it=id.find(v);if(it!=id.end())return it->second;int i=ty.size();id[v]=i;ty.push_back(v);mv.push_back({});
 vector<pair<int,int>> r;for(size_t j=0;j<v.size();j++)if(!j||v[j]!=v[j-1]){auto w=v;w.erase(w.begin()+j);r.push_back({v[j],mk(w)});}mv[i]=r;return i;}
vector<vector<int>> A;int shape(int v,int p){vector<int>c;for(int u:A[v])if(u!=p)c.push_back(shape(u,v));return mk(c);}
int m,BX,XY,LOOK=1;u64 X,F;int lab[64];u64 CAP;unordered_set<K,H> bad;mt19937_64 rng(1);long long lim;int res;vector<array<int,3>> tr;bool SHOW;
int blocks(u64 x){return __builtin_popcountll(x&~(x<<1));}
int go(int q,int Q){ // 1 yes, 0 no, -1 stopped
 if(q>Q)return 1; if(--lim<0)return -1;
 if(LOOK){ // every length left needs a pair of labels: one unused, other unused or still open
  for(int l=q;l<=Q;l++)if(!((X&((X|F)<<l))|(X&((X|F)>>l))))return 0; }
 K k{mx(X^mx(q)),mx(X*3+q)};for(u64 f=F;f;f&=f-1){int u=__builtin_ctzll(f);u64 z=(u64)lab[u]*64+u+1;k.first+=mx(z*0x1234567);k.second+=mx(mx(z)^0xabcdef);}
 k.first=mx(k.first);if(bad.count(k))return 0;
 int c[256][3],n=0;
 for(int s=0;s<2;s++){int l=s?q:Q;if(s&&q==Q)break;
  for(int sg=0;sg<2;sg++){u64 t=X&(sg?F<<l:F>>l);for(;t;t&=t-1){int w=__builtin_ctzll(t);if(blocks(X&~(1ull<<w))>BX)continue;int u=sg?w-l:w+l;
   if(XY){int p=__builtin_ctzll(X),P=63-__builtin_clzll(X);if(u!=p-q&&u!=P+q)continue;}
   for(int i=0;i<(int)mv[lab[u]].size();i++){c[n][0]=w;c[n][1]=u;c[n++][2]=i|(s<<16);}}}}
 for(int i=n-1;i>0;i--){int j=rng()%(i+1);swap(c[i],c[j]);}
 bool st=false;for(int i=0;i<n;i++){int w=c[i][0],u=c[i][1];auto e=mv[lab[u]][c[i][2]&65535];int s=c[i][2]>>16,ol=lab[u];u64 oX=X,oF=F;
  X&=~(1ull<<w);lab[u]=e.second;if(ty[lab[u]].empty())F&=~(1ull<<u);lab[w]=e.first;if(!ty[e.first].empty())F|=1ull<<w;
  int r=go(q+s,Q-(1-s));X=oX;F=oF;lab[u]=ol;if(r==1){if(SHOW)tr.push_back({u,w,e.first});return 1;}if(r<0){st=true;if(lim<0)return -1;}}
 if(st)return -1; if(bad.size()<CAP)bad.insert(k);else {lim=-1;res=-2;return -1;} return 0;}
int main(){auto ge=[](const char*s,double d){char*p=getenv(s);return p?atof(p):d;};BX=ge("BX",2);XY=ge("XY",0);CAP=ge("CAP",6e7);int RST=ge("RST",12);double L0=ge("LIM",2e4);SHOW=ge("SHOW",0);LOOK=ge("LOOK",1);
 bool brief=ge("BRIEF",0);string s;long Yc=0,Nc=0,U=0;while(getline(cin,s)){istringstream in(s);string a,e;in>>a;vector<pair<int,int>>E;while(in>>e){int x,y;if(sscanf(e.c_str(),"%d-%d",&x,&y)==2)E.push_back({x,y});}
  m=E.size();int n=m+1;if(n>64)continue;A.assign(n,{});for(auto&p:E)A[p.first].push_back(p.second),A[p.second].push_back(p.first);
  vector<int>st;if(a=="all")for(int i=0;i<n;i++)st.push_back(i);else if(a=="d3"){for(int i=0;i<n;i++)if(A[i].size()>=3)st.push_back(i);}else st.push_back(stoi(a));
  set<int> done;for(int v:st){int t=shape(v,-1);if(!done.insert(t).second)continue;
   bad.clear();int r=-1;res=0;double L=L0;for(int i=0;r<0&&res!=-2;i++,L*=2){if(i>=RST)L=1e18;lim=(long long)L;tr.clear();
     X=(m==63?~0ull:((1ull<<n)-1))&~1ull;F=1;lab[0]=t;r=0;bool stp=false;
     auto ms=mv[t];shuffle(ms.begin(),ms.end(),rng);
     for(auto&e2:ms){X=((m==63?~0ull:((1ull<<n)-1))&~1ull)&~(1ull<<m);F=0;lab[0]=e2.second;if(!ty[e2.second].empty())F|=1;lab[m]=e2.first;if(!ty[e2.first].empty())F|=1ull<<m;
       int z=go(1,m-1);if(z==1){r=1;if(SHOW)tr.push_back({0,m,e2.first});break;}if(z<0)stp=true;}
     if(r==0&&stp)r=-1; }
   (r==1?Yc:r==0?Nc:U)++;
   if(!brief||r!=1){printf("%c %d %d %zu %s\n",r==1?'Y':r==0?'N':'?',v,n,bad.size(),s.substr(s.find(' ')+1).c_str());if(SHOW&&r==1){for(int i=tr.size()-1;i>=0;i--)printf(" %d>%d",tr[i][0],tr[i][1]);puts("");}fflush(stdout);}
  }}
 printf("# yes %ld no %ld undecided %ld\n",Yc,Nc,U);}
