// Reader B, inner nodes of lobsters (lobster_every_node_B_27dec.md). Own code: trees of words, the alpha test from the definition,
// the count mod 2 of Statement D section 2, a search for short pieces, and Tools 1 (block) and 2 (cut) of D for long pieces.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef string W;
static int nodes(const W&w){int n=0;for(char c:w)n+=c-'0'+1;return n;}
// nodes on side 0 (side of the first spine node) and side 1
static array<int,2> sides(const W&w){array<int,2>a{0,0};int s=0;for(char c:w){int l=c-'0';a[s]+=1+(l==2)+2*(l==3);a[1-s]+=(l>0);s^=1;}return a;}
struct T{int n=0;vector<int>side,sp;vector<pair<int,int>>E;vector<vector<int>>adj;int sz[2]={0,0};
  int add(int s){side.push_back(s);adj.push_back({});sz[s]++;return n++;}
  void edge(int a,int b){E.push_back({a,b});adj[a].push_back(b);adj[b].push_back(a);}
  // letter by letter: spine node, then what it carries (the order used by lemmaW.txt)
  void word(const W&w,int s){int last=-1;for(char c:w){int v=add(s);if(last>=0)edge(last,v);last=v;sp.push_back(v);int l=c-'0';if(l){int m=add(1-s);edge(v,m);for(int k=1;k<l;k++)edge(m,add(s));}s^=1;}}
  T(){} T(const W&w){word(w,0);}};
static bool isAlpha(const T&t,const vector<int>&pl){if((int)pl.size()!=t.n)return false;vector<char>a(t.sz[0]),b(t.sz[1]),s(max(1,t.n));for(int v=0;v<t.n;v++){auto&u=t.side[v]?b:a;if(pl[v]<0||pl[v]>=(int)u.size()||u[pl[v]])return false;u[pl[v]]=1;}
  for(auto&e:t.E){int q=pl[e.first]+pl[e.second];if(q<0||q>t.n-2||s[q])return false;s[q]=1;}return (int)t.E.size()==t.n-1;}
// ---- the count mod 2 with forcing: p = place of first spine node, q = place of last. true = excluded
static bool excludedKnown(const T&t,vector<pair<int,int>>known){ // known = (node, place)
  int N[2]={t.sz[0],t.sz[1]};vector<int>pl(t.n,-1);for(auto&k:known){if(k.second<0||k.second>=N[t.side[k.first]])return true;if(pl[k.first]>=0&&pl[k.first]!=k.second)return true;pl[k.first]=k.second;}
  int total=0;for(int c=0;c<2;c++){bool u2=false,uo=false;int k2=0,ko=0;for(int v=0;v<t.n;v++){if(t.side[v]!=c)continue;bool two=t.adj[v].size()==2;if(pl[v]<0)(two?u2:uo)=true;else(two?k2:ko)+=pl[v];}
    if(u2&&uo)return false;total+=u2?N[c]*(N[c]-1)/2-ko:k2;}
  return ((total-(long)(N[0]-1)*(N[1]-1))&1)!=0;}
static bool excludedPair(const W&w,int p,int q){T t(w);vector<pair<int,int>>k;int ends[2]={t.sp[0],t.sp.back()},val[2]={p,q};
  for(int i=0;i<2;i++){int x=ends[i],s=t.side[x];if(val[i]<0||val[i]>=t.sz[s])return true;k.push_back({x,val[i]});if(t.adj[x].size()!=1)continue;
    for(int top=0;top<2;top++){if(val[i]!=(top?t.sz[s]-1:0))continue;int y=t.adj[x][0];k.push_back({y,top?t.sz[1-s]-1:0});if(t.adj[y].size()==2){int z=t.adj[y][0]==x?t.adj[y][1]:t.adj[y][0];k.push_back({z,top?t.sz[s]-2:1});}}}
  return excludedKnown(t,k);}
// pair of Statement D (places of first and last spine node), counted from the bottom or from the top
static bool inD(const W&w,int p,int q){auto a=sides(w);int e=(w.size()-1)&1,A=a[0],B=a[e];if(p<0||q<0||p>=A||q>=B||(!e&&p==q))return false;
  auto ok=[](int x,int y){return min(x,y)<=4&&(min(x,y)>0||max(x,y)>=5);};return ok(p,q)||ok(A-1-p,B-1-q);}
static bool promised(const W&w,int p,int q){return nodes(w)>=26&&inD(w,p,q)&&!excludedPair(w,p,q);}
// ---- search: give the missing edge sums in increasing order
static mt19937 RNG(12345);
struct Search{const T&t;int lo,hi;vector<int>pl;vector<int>at[2];vector<char>used;long left;
  Search(const T&t,int hi,long b):t(t),lo(0),hi(hi),pl(t.n,-1),used(hi+1),left(b){at[0].assign(t.sz[0],-1);at[1].assign(t.sz[1],-1);}
  bool put(int v,int x,vector<int>&un){int s=t.side[v];if(x<0||x>=t.sz[s]||at[s][x]>=0||pl[v]>=0)return false;pl[v]=x;at[s][x]=v;un.push_back(~v);
    for(int u:t.adj[v])if(pl[u]>=0){int q=x+pl[u];if(q>hi||used[q])return false;used[q]=1;un.push_back(q);}return true;}
  void undo(vector<int>&un){for(int k=un.size()-1;k>=0;k--){int e=un[k];if(e>=0)used[e]=0;else{int v=~e;at[t.side[v]][pl[v]]=-1;pl[v]=-1;}}un.clear();}
  int rec(int s){while(s<=hi&&used[s])s++;if(s>hi)return 1;if(--left<0)return -1;
    vector<array<int,4>>o;for(auto&e:t.E){int u=e.first,v=e.second;if(t.side[u])swap(u,v);int a=pl[u],b=pl[v];if(a>=0&&b>=0)continue;
      if(a>=0){int y=s-a;if(y>=0&&y<t.sz[1]&&at[1][y]<0)o.push_back({v,y,-1,0});}else if(b>=0){int x=s-b;if(x>=0&&x<t.sz[0]&&at[0][x]<0)o.push_back({u,x,-1,0});}
      else for(int x=max(0,s-t.sz[1]+1);x<t.sz[0]&&x<=s;x++)if(at[0][x]<0&&at[1][s-x]<0)o.push_back({u,x,v,s-x});}
    shuffle(o.begin(),o.end(),RNG);vector<int>un;for(auto&c:o){bool ok=put(c[0],c[1],un)&&(c[2]<0||put(c[2],c[3],un))&&used[s];if(ok){int z=rec(s+1);if(z)return z;}undo(un);}return 0;}};
// places fixed for some nodes; sums 0..hi. returns empty if not found
static vector<int> solve(const T&t,const vector<pair<int,int>>&fix,int hi,int tries=30,long budget=3000){for(int k=0;k<tries;k++){Search s(t,hi,budget<<(k/6));vector<int>un;bool ok=true;for(auto&f:fix){if(s.pl[f.first]>=0){ok&=s.pl[f.first]==f.second;continue;}ok&=ok&&s.put(f.first,f.second,un);}if(!ok)return{};int z=s.rec(0);if(z==1){for(int x:s.pl)if(x<0)return{};return s.pl;}if(z==0)return{};}return{};}
static vector<int> flip(const T&t,vector<int>pl){for(int v=0;v<t.n;v++)pl[v]=t.sz[t.side[v]]-1-pl[v];return pl;}
// labelling of the reversed word turned into one of the word (letter blocks reversed; sides renamed)
static vector<int> unreverse(const W&w,const vector<int>&o){vector<int>out;W r(w.rbegin(),w.rend());vector<int>st{0};for(char c:r)st.push_back(st.back()+c-'0'+1);for(int i=w.size()-1;i>=0;i--)out.insert(out.end(),o.begin()+st[i],o.begin()+st[i+1]);return out;}
// ---- a piece of any length with its first spine node on p and last on q: search, Tool 1 (block), Tool 2 (cut)
static long labCalls;
static bool label(const W&w,int p,int q,vector<int>&out,int depth=0){
  int n=nodes(w);auto a=sides(w);int e=(w.size()-1)&1,A=a[0],B=a[e];if(p<0||q<0||p>=A||q>=B||(!e&&p==q&&w.size()>1))return false;
  if(++labCalls>200000)return false;
  if(n<=30){T t(w);if(excludedPair(w,p,q))return false;out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},n-2,10);return !out.empty()&&isAlpha(t,out);}
  if(!inD(w,p,q)||excludedPair(w,p,q))return false;
  auto small=[](int x,int y){return min(x,y)<=4&&(min(x,y)>0||max(x,y)>=5);};
  if(!small(p,q)){vector<int>o;if(!label(w,A-1-p,B-1-q,o,depth))return false;out=flip(T(w),o);return true;}
  if(p>q){W r(w.rbegin(),w.rend());vector<int>o;if(!label(r,q,p,o,depth))return false;out=unreverse(w,o);return true;}
  int L=w.size();
  if(n<=60){T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},n-2,2,2000);if(!out.empty()&&isAlpha(t,out))return true;}
  for(int tr=0;tr<120;tr++){
    bool cut=q>=24||(q>=6&&RNG()%2);
    if(cut){int k=1+RNG()%(tr<40?8:12);if(k>=L-2)continue;W x=w.substr(0,k),y=w.substr(k);int nx=nodes(x);if(nx>(tr<40?16:26)||nx<2)continue;if(nodes(y)<14)continue;auto X=sides(x);int z=X[(k-1)&1],g=X[e],d=RNG()%(tr<60?5:14);
      if(z-1-d<0||q-g<0||p>=X[0])continue;if(k==1&&z-1-d!=p)continue;if(nodes(y)>=26&&(!inD(y,d,q-g)||excludedPair(y,d,q-g)))continue;
      T t(x);vector<pair<int,int>>fx{{t.sp[0],p},{t.sp.back(),z-1-d}};vector<int>lx=solve(t,fx,nx-2,4);if(lx.empty())continue;vector<int>ly;if(!label(y,d,q-g,ly,depth+1))continue;
      T ty(y);out=lx;for(int v=0;v<ty.n;v++)out.push_back(ly[v]+X[(ty.side[v]+k)&1]);return true;}
    int i=1+RNG()%(tr<40?6:9),j=1+RNG()%(tr<40?6:9);if(i+j>L-3)continue;W x=w.substr(0,i),y=w.substr(L-j),m=w.substr(i,L-i-j);int k=nodes(x)+nodes(y);if(k>(tr<40?16:28)||k<4||nodes(m)<14)continue;
    T t;t.word(x,0);int xl=t.sp.back(),ns=t.sp.size();t.word(y,(L-j)&1);int yf=t.sp[ns],f=t.sp[0],l=t.sp.back();if(p>=t.sz[t.side[f]]||q>=t.sz[t.side[l]])continue;
    vector<int>bl=solve(t,{{f,p},{l,q}},k-3,3,1500);if(bl.empty())continue;auto M=sides(m);int aa=t.sz[t.side[xl]]-1-bl[xl],bb=t.sz[t.side[yf]]-1-bl[yf];
    for(int c=0;c<2;c++){int P=aa-(c==0),Q=bb-(c==1);if(P<0||Q<0||P>=M[0]||Q>=M[(m.size()-1)&1])continue;if(nodes(m)>=26&&(!inD(m,P,Q)||excludedPair(m,P,Q)))continue;vector<int>lm;if(!label(m,P,Q,lm,depth+1))continue;
      T tm(m);out.assign(bl.begin(),bl.begin()+nodes(x));for(int v=0;v<tm.n;v++)out.push_back(lm[v]+t.sz[(tm.side[v]+i)&1]);out.insert(out.end(),bl.begin()+nodes(x),bl.end());return true;}
  }
  return false;}
static W randomWord(int n,int kind){W w;auto add=[&](const W&s){for(char c:s){if(nodes(w)>=n)return;W z=w+c;if(z.find("000")!=W::npos)continue;w=z;}};W per;for(int k=1+RNG()%5;k;k--)per+='0'+RNG()%4;if(per.find_first_not_of('0')==W::npos)per="01";
  while(nodes(w)<n){int k=kind>=0?kind:RNG()%6,len=1+RNG()%(k==5?150:40);for(int j=0;j<len&&nodes(w)<n;j++){if(k==0)add(W(1,'0'+RNG()%4));else if(k==1)add(W(1,RNG()%2?'1':'3'));else if(k==2)add("20");else if(k==3)add("31");else if(k==4)add(per);else add(RNG()%2?"3":"1");}if(RNG()%2)add(W(1,'0'+RNG()%4));}return w;}
