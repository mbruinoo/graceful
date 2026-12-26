// endings of the word, three-layer stacks, trees of readings. C = distance.
#pragma once
#include "lib.hpp"
static int C=23;
struct St{int si;int a0,b0;string X,pre,L,T; // a0=a(w_i)-p, b0=b(w_i)-q
  string key()const{return to_string(si)+","+to_string(a0)+","+to_string(b0)+","+X+","+pre+","+L+","+T;}};
struct Lay{int nx,f,k,i0,t,g,n0,d1,d2;V pl;}; // X=first nx letters; M starts f letters after letter i (f<0: before); Y=last k letters
struct Node{int kind=-1;Lay l;}; // kind 0..3: read X,pre,L,T ; 4 layout
struct Links{int c0,c1,c,sg,s,v; int Mn[2],Nn[2];
  bool get(int e,int h,int m,int&g,int&n0,int&d1,int&d2)const{
    int cz[2]={c0,c1};
    for(int w=0;w<2;w++){int E1=w?c-1:m,o=w?m:c-1;g=E1-e-cz[!sg];if(g<0||g>=Nn[!sg])continue;
      for(int u=0;u<2;u++){int E2=u?-1:o,E3=u?o:-1;d2=h-1-E3;if(d2<0||d2>=Mn[v])continue;
        for(n0=0;n0<Nn[s]&&n0<30;n0++){d1=cz[s]+n0-1-E2;if(d1<0)continue;if(d1>=Mn[!s])break;
          if(lowpair(g,n0,(!sg)==s)&&lowpair(d1,d2,(!s)==v))return true;}}}
    return false;}};
static bool tryLay(const St&S,int nx,int f,int k,long bud,bool rnd,Lay&L){
  string X=S.X.substr(0,nx),Y=S.T.substr(S.T.size()-k);
  int fy=(1-(k-1))&1; // side of first letter of Y
  int fx=0;
  // a(M)-p
  int da=S.a0-cnt(Y,fy,0),db=S.b0-cnt(Y,fy,1);
  if(f>0){string q=S.L.substr(0,f);da-=cnt(q,S.si,0);db-=cnt(q,S.si,1);}
  if(f<0){string q=S.pre.substr(S.pre.size()+f);int s=(S.si+f+100)&1;da+=cnt(q,s,0);db+=cnt(q,s,1);}
  int i0=-da,t=-db;if(i0<0||t<0)return false;
  int c0=cnt(X,fx,0)+cnt(Y,fy,0),c1=cnt(X,fx,1)+cnt(Y,fy,1);if(i0>=c0||t>=c1)return false;
  Links K;K.c0=c0;K.c1=c1;K.c=c0+c1;K.sg=(nx-1)&1;K.v=!fy;K.s=!((S.si+f+100)&1);
  K.Mn[0]=C-i0;K.Mn[1]=C-t;K.Nn[0]=C+1+i0-c0;K.Nn[1]=C+1+t-c1;
  if(min({K.Mn[0],K.Mn[1],K.Nn[0],K.Nn[1]})<1)return false;
  if(K.Mn[0]+K.Mn[1]<20||K.Nn[0]+K.Nn[1]<20)return false;
  if(K.c>40)return false;
  Dfs D;D.rnd=rnd;D.f.add(X,fx,false);D.f.add(Y,fy,true);D.fix.assign(D.f.N,-1);
  int nX=nodes(X);D.fix[0]=i0;int lastid=D.f.N-(Y.back()-'0'+1);D.fix[lastid]=t;
  int eid=nX-(X.back()-'0'+1),hid=nX;
  uint64_t full=(1ull<<(K.c-1))-1;
  auto term=[&](V&pl,uint64_t sums){int m=__builtin_ctzll(full&~sums);int g,n0,d1,d2;
    if(!K.get(pl[eid],pl[hid],m,g,n0,d1,d2))return false;
    L={nx,f,k,i0,t,g,n0,d1,d2,pl};return true;};
  return D.luby(term,bud);}
struct Tab{map<string,Node> T;long layouts=0;int depthmax=0;};
static bool leaf(const St&S,long bud,Lay&L){
  for(int pass=0;pass<3;pass++)
  for(int k=1;k<=(int)S.T.size();k++)for(int nx=1;nx<=(int)S.X.size();nx++)for(int f=-(int)S.pre.size();f<=(int)S.L.size();f++)
    if(tryLay(S,nx,f,k,pass==2?bud:pass?bud/10:bud/100,pass,L))return true;
  return false;}
static vector<St> children(const St&S,int kind){vector<St> r;for(char c='0';c<'3';c++){St U=S;bool ok=true;
    if(kind==0){U.X+=c;ok=irr(U.X);}if(kind==1){U.pre=c+U.pre;ok=irr(U.pre+U.L);}if(kind==2){U.L+=c;ok=irr(U.pre+U.L);}if(kind==3){U.T=c+U.T;ok=irr(U.T);
      }
    if(ok)r.push_back(U);}return r;}
static bool solve(const St&S,int depth,long bud,map<string,Node>&out,map<string,Node>&done,set<string>&bad){
  string key=S.key();if(done.count(key)){out[key]=done[key];Node nd=done[key];if(nd.kind<4)for(auto&U:children(S,nd.kind))solve(U,depth-1,bud,out,done,bad);return true;}
  Node nd;
  if(!S.X.empty()&&!bad.count(key)){if(leaf(S,bud,nd.l)){nd.kind=4;done[key]=out[key]=nd;return true;}bad.insert(key);}
  if(depth==0)return false;
  for(int kind:{0,3,2,1}){if(S.X.empty()&&kind)break;
    bool ok=true;map<string,Node> o2;for(auto&U:children(S,kind))if(!solve(U,depth-1,bud,o2,done,bad)){ok=false;break;}
    if(ok){nd.kind=kind;done[key]=nd;out.insert(o2.begin(),o2.end());out[key]=nd;return true;}}
  return false;}
// irregular words by nodes on side 1 / by size, last letter on side 1
static void backwords(int maxn,int maxb,vector<string>&res){ // grown from the end
  vector<string> st={""};while(!st.empty()){string w=st.back();st.pop_back();res.push_back(w);
    for(char c='0';c<'3';c++){string u=c+w;int first=(1-((int)u.size()-1))&1;if(!irr(u)||nodes(u)>maxn||cnt(u,first,1)>maxb)continue;st.push_back(u);}}}
// good letter? run starting there, window ends at T[0..e] ; a,b = window counts relative to p,q
static bool goodAt(const string&T,int e,int first,int a,int b){ // take letters away from the end while a>=0
  while(e>=0&&a>=0){int s=(first+e)&1;a-=on(T[e],s,0);b-=on(T[e],s,1);e--;if(a==0&&b<=-1)return true;}return false;}
static vector<St> heavyStarts(){
  vector<string> R;backwords(99,8,R);map<string,St> S;
  for(auto&r:R)for(char c1='0';c1<'3';c1++)for(char c2='0';c2<'3';c2++){string T=string(1,c1)+c2+r;if(!irr(T))continue;
    int first=(1-((int)T.size()-1))&1;int a2=on(c2,(first+1)&1,0);
    for(int da=1;da<=min(2,a2);da++)for(int db=1;db<=6;db++)for(int si=0;si<2;si++){
      // walk over the letters i, i+1, ...
      function<void(string,int,int,int)> go=[&](string L,int e,int a,int b){ // window of the current letter ends at T[e]
        int j=L.size();if(j>=7)return;int s=(si+j)&1;
        int rest=0;for(int x=e+1;x<(int)T.size();x++)rest+=on(T[x],(first+x)&1,1);
        int bw=b+rest; if(bw<1)return;
        for(char c='0';c<'3';c++){string L2=L+c;if(!irr(L2))continue;int bn=bw-on(c,s,1);
          if(bn<=0){St U{si,da+cnt(r,first,0),db+cnt(r,first,1),"","",L2,T};S[U.key()]=U;continue;}
          int a2=a-on(c,s,0),b2=b-on(c,s,1),e2=e;while(a2<1&&e2+1<(int)T.size()){e2++;a2+=on(T[e2],(first+e2)&1,0);b2+=on(T[e2],(first+e2)&1,1);}
          if(a2<1)continue; // no window: impossible by C1
          if(b2>0)continue; // heavy again: i would not be the last
          if(goodAt(T,e2,first,a2,b2))continue;
          go(L2,e2,a2,b2);}};
      go("",1,da,db);}}
  vector<St> v;for(auto&x:S)v.push_back(x.second);return v;}
