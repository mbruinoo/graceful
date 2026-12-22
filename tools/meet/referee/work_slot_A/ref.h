// Referee slot_A: own library, written from the definitions only.
// Word: digits = leaves on x1,x2,...; type of the first letter 'B' (all letters at odd places bare) or 'F'.
// Throat line of n nodes = two lists, outermost first: P[0] = colour of x1, P[1] = other colour.
// An edge between place i of one list and place j of the other has length n-1-i-j; so the sums i+j must be 0..n-2, each once.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U; typedef vector<short> V; struct Line{V a[2];};
inline int nn(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
// ---- table of rings: DFS along the spine (x1, its leaves, x2, ...), sums kept as a bit set
struct Ring{ // (slot of x1, depth of last spine node) -> line; node numbers along the word: spine node, then its leaves
 string w;int n,l[2];vector<int>par,side,nx;int y;map<pair<int,int>,Line>lines;U used;vector<int>pos;U occ[2];
 void dfs(int u){ if(u==n){auto k=make_pair(pos[0],l[side[y]]-1-pos[y]);if(!lines.count(k)){Line L;for(int s=0;s<2;s++)L.a[s].assign(l[s],-1);for(int v=0;v<n;v++)L.a[side[v]][pos[v]]=v;lines[k]=L;}return;}
  int p=par[u],s=side[u],from=0; if(nx[u])from=pos[u-1]+1; // leaves of one node in increasing order
  for(int i=from;i<l[s];i++)if(!(occ[s]>>i&1)){int z=p<0?-1:i+pos[p]; if(p>=0&&(z>n-2||(used>>z&1)))continue;
   if(p>=0)used|=1ull<<z;occ[s]|=1ull<<i;pos[u]=i;dfs(u+1);occ[s]&=~(1ull<<i);if(p>=0)used&=~(1ull<<z);}}
 Ring(){} Ring(const string&w_):w(w_){n=0;l[0]=l[1]=0;int prev=-1;for(size_t i=0;i<w.size();i++){int me=n++;par.push_back(prev);side.push_back(i%2);nx.push_back(0);l[i%2]++;y=me;for(int k=0;k<w[i]-'0';k++){par.push_back(me);side.push_back(1-i%2);nx.push_back(k>0);l[1-i%2]++;n++;}prev=me;}
  used=0;occ[0]=occ[1]=0;pos.assign(n,0);dfs(0);}};
inline void words(int N,int q,const function<void(const string&,int)>&f){for(int t=0;t<2;t++){function<void(string,int)>g=[&](string w,int n){if(w.size())f(w,t);bool F=(w.size()+t)%2;for(int a=0;a<=(F?q:0);a++)if(n+1+a<=N)g(w+char('0'+a),n+1+a);};g("",0);}}
extern unordered_map<string,Ring> RT; extern int RE;
inline void mkrings(int E,int q){RE=E;set<string>S;words(E,q,[&](const string&w,int){S.insert(w);});vector<string>A(S.begin(),S.end());vector<Ring>R(A.size());
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<A.size();i++)R[i]=Ring(A[i]);
 for(size_t i=0;i<A.size();i++)RT[A[i]]=R[i];}
// ---- exact search for one line with x1 on slot t (first line found): sums from 0 up, i.e. longest bracket first. cap = node limit, returns 1 yes, 0 no, -1 unknown
struct Exact{Ring r;int t;long cap,cnt;vector<vector<int>>ad;vector<int>at[2];Line sol;bool leaf(int u){return ad[u].size()==1&&u!=0;}
 bool put(int u,int i){int s=r.side[u];if(i>=r.l[s]||at[s][i]>=0||((u==0)!=(s==0&&i==t)))return false;vector<int>zs;for(int v:ad[u])if(r.pos[v]>=0){int z=i+r.pos[v];if(z>r.n-2||(r.used>>z&1)){for(int q:zs)r.used&=~(1ull<<q);return false;}r.used|=1ull<<z;zs.push_back(z);}r.pos[u]=i;at[s][i]=u;return true;}
 void del(int u){int s=r.side[u];for(int v:ad[u])if(r.pos[v]>=0&&v!=u)r.used&=~(1ull<<(r.pos[u]+r.pos[v]));at[s][r.pos[u]]=-1;r.pos[u]=-1;}
 int rec(int k){while(k<=r.n-2&&(r.used>>k&1))k++;if(k==r.n-1){for(int s=0;s<2;s++){sol.a[s].assign(r.l[s],-1);for(int i=0;i<r.l[s];i++)sol.a[s][i]=at[s][i];}return 1;}if(++cnt>cap)return -1;
  for(int i=0;i<=k&&i<r.l[0];i++){int j=k-i;if(j>=r.l[1])continue;int p=at[0][i],q=at[1][j];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int h=p>=0?p:q,s=p>=0?j:i;bool lf=false;for(int v:ad[h])if(r.pos[v]<0){if(leaf(v)){if(lf)continue;lf=true;}if(put(v,s)){int z=rec(k+1);if(z)return z;del(v);}}}
   else for(int u=0;u<r.n;u++)if(r.side[u]==0&&r.pos[u]<0)for(int v:ad[u])if(r.pos[v]<0){if(put(u,i)){if(put(v,j)){int z=rec(k+1);if(z)return z;del(v);}del(u);}}}
  return 0;}
 Exact(const string&w,int t_,long cap_=1e9):t(t_),cap(cap_),cnt(0){r.w=w;r.n=0;r.l[0]=r.l[1]=0;int prev=-1;for(size_t i=0;i<w.size();i++){int me=r.n++;r.par.push_back(prev);r.side.push_back(i%2);r.l[i%2]++;for(int k=0;k<w[i]-'0';k++){r.par.push_back(me);r.side.push_back(1-i%2);r.l[1-i%2]++;r.n++;}prev=me;}
  ad.resize(r.n);for(int u=0;u<r.n;u++)if(r.par[u]>=0)ad[u].push_back(r.par[u]),ad[r.par[u]].push_back(u);r.used=0;r.pos.assign(r.n,-1);at[0].assign(r.l[0],-1);at[1].assign(r.l[1],-1);}
 int run(){return r.n==1?(sol.a[0]={0},1):rec(0);}};
// ---- a word and its tails; lines by the moves: table, zigzag, inside out, chip turned, chip as it stands. Nodes of a tail are numbered from the END of the word:
// the letter whose tail has m nodes behind it gets numbers m (spine), m+1.. (leaves); so numbers do not change when letters are put in front.
struct Tail{string w;int n,l[2];vector<char>st;vector<Line>L;struct C{vector<array<pair<short,short>,0>>x;};vector<vector<int>>D;bool hasD=false;}; // D[c][s*32+e] = prev cut*32+a  (-1 none)
struct Arm{vector<Tail>T; // T[i]: tail of i letters
 int NS=8;long exacts=0;map<pair<string,int>,Line>*extra=nullptr;
 Arm(){Tail t;t.n=0;t.l[0]=t.l[1]=0;T.push_back(t);}
 Arm(const string&w){Tail t;t.n=0;t.l[0]=t.l[1]=0;T.push_back(t);for(int i=w.size()-1;i>=0;i--)push(w[i]);}
 void push(char c){Tail&o=T.back();Tail t;t.w=string(1,c)+o.w;int a=c-'0';t.n=o.n+1+a;t.l[0]=o.l[1]+1;t.l[1]=o.l[0]+a;t.st.assign(t.l[0],0);t.L.resize(t.l[0]);T.push_back(move(t));}
 int glob(int i,int c,int v){ // node v of the ring that starts at letter c (0-based from the front) of tail i -> number
  const string&w=T[i].w;int j=c;while(v>=1+w[j]-'0'){v-=1+w[j]-'0';j++;}return T[i-j-1].n+v;}
 void chains(int i){Tail&t=T[i];if(t.hasD)return;t.hasD=true;int k=t.w.size();t.D.assign(k,vector<int>(NS*32,-1));vector<int>pre(k+1,0);for(int c=0;c<k;c++)pre[c+1]=pre[c]+1+t.w[c]-'0';
  for(int c=1;c<k;c++)for(int j=c-1;j>=0&&pre[c]-pre[j]<=RE;j--){auto&R=RT.at(t.w.substr(j,c-j));for(auto&x:R.lines){int a=x.first.first,e=x.first.second;if(j==0){if(a<NS&&t.D[c][a*32+e]<0)t.D[c][a*32+e]=a;}
    else if(a<32)for(int s=0;s<NS;s++)if(t.D[j][s*32+a]>=0&&t.D[c][s*32+e]<0)t.D[c][s*32+e]=j*32+a;}}}
 Line chain(int i,int c,int s,int e){Tail&t=T[i];vector<array<int,4>>P;while(c>0){int z=t.D[c][s*32+e],j=z/32,a=z%32;P.push_back({j,c,a,e});c=j;e=a;}reverse(P.begin(),P.end());Line r;
  for(auto&p:P){auto&L=RT.at(t.w.substr(p[0],p[1]-p[0])).lines.at({p[2],p[3]});for(int s2=0;s2<2;s2++)for(int v:L.a[s2])r.a[(s2+p[0])%2].push_back(glob(i,p[0],v));}return r;}
 const Line* line(int i,int s){Tail&t=T[i];if(s<0||s>=t.l[0])return nullptr;if(t.st[s]==1)return &t.L[s];if(t.st[s]==2)return nullptr;t.st[s]=2;
  if(raw(i,s,t.L[s])){t.st[s]=1;return &t.L[s];}
  int m=t.l[0]-1-s;if(m!=s){Line r;if(t.st[m]==1)r=t.L[m];else if(!raw(i,m,r))return nullptr;reverse(r.a[0].begin(),r.a[0].end());reverse(r.a[1].begin(),r.a[1].end());t.L[s]=r;t.st[s]=1;return &t.L[s];}
  return nullptr;}
 bool raw(int i,int s,Line&out){Tail&t=T[i];
  if(t.n<=RE){for(auto&x:RT.at(t.w).lines)if(x.first.first==s){out=Line();for(int z=0;z<2;z++)for(int v:x.second.a[z])out.a[z].push_back(glob(i,0,v));return true;}return false;}
  if(extra){auto it=extra->find({t.w,s});if(it!=extra->end()){out=Line();for(int z=0;z<2;z++)for(int v:it->second.a[z])out.a[z].push_back(glob(i,0,v));return true;}}
  if(s==0){out=Line();for(int j=0;j<(int)t.w.size();j++){int b=T[i-j-1].n;out.a[j%2].push_back(b);for(int q=0;q<t.w[j]-'0';q++)out.a[1-j%2].push_back(b+1+q);}return true;}
  chains(i);int cnt[2]={0,0};int k=t.w.size();
  for(int c=1;c<k;c++){cnt[(c-1)%2]++;cnt[c%2]+=t.w[c-1]-'0';int cy=cnt[(c-1)%2],z=cnt[0]-1-s;if(z>14)break;
   if(z>=0&&z<NS)for(int e=0;e<32;e++)if(t.D[c][z*32+e]>=0){const Line*r=line(i-c,cy-1-e);if(r){Line u=chain(i,c,z,e);for(int q=0;q<2;q++)reverse(u.a[q].begin(),u.a[q].end());for(int q=0;q<2;q++)u.a[(q+c)%2].insert(u.a[(q+c)%2].end(),r->a[q].begin(),r->a[q].end());out=u;return true;}}
   if(s<NS&&z>=0)for(int e=0;e<32;e++)if(t.D[c][s*32+e]>=0){const Line*r=line(i-c,e);if(r){Line u=chain(i,c,s,e);for(int q=0;q<2;q++)u.a[(q+c)%2].insert(u.a[(q+c)%2].end(),r->a[q].begin(),r->a[q].end());out=u;return true;}}}
  return false;}};
// edges of a word, numbering as in Arm (from the end), offset off, first spine node joined to v if v>=0
inline void wedges(const string&w,int off,int v,vector<pair<int,int>>&E){int n=nn(w),prev=v;for(char c:w){int a=c-'0';n-=1+a;int me=off+n;if(prev>=0)E.push_back({prev,me});for(int q=0;q<a;q++)E.push_back({me,me+1+q});prev=me;}}
// THE CHECK, from the definition: ord = node on label 0,1,..,n-1; every node once; n-1 edges, connected; differences 1..n-1
inline bool graceful(const vector<int>&ord,const vector<pair<int,int>>&E){int n=ord.size();if((int)E.size()!=n-1)return false;static thread_local vector<int>pos,f;static thread_local vector<char>us;pos.assign(n,-1);for(int i=0;i<n;i++){if(ord[i]<0||ord[i]>=n||pos[ord[i]]>=0)return false;pos[ord[i]]=i;}
 us.assign(n,0);f.resize(n);iota(f.begin(),f.end(),0);auto g=[&](int x){while(f[x]!=x)x=f[x]=f[f[x]];return x;};
 for(auto&e:E){int d=abs(pos[e.first]-pos[e.second]);if(!d||us[d])return false;us[d]=1;int a=g(e.first),b=g(e.second);if(a==b)return false;f[a]=b;}return true;}
inline vector<int> order(const Line&L){vector<int>o(L.a[0].begin(),L.a[0].end());o.insert(o.end(),L.a[1].rbegin(),L.a[1].rend());return o;}
