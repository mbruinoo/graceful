// base FILE X BX: read the author's base lines (data only). For every a,b<=X reachable by cloning, actually build the line by cloning and
// test literally: graceful, right tree, each star served by a clean single/pair of its own (c: with another dot's leaf) whose removal is graceful; for a,b<=BX and L<=4 also buildable (line and rests).
#include "gl.h"
struct Sh{string k;int j,L;vector<int> hub;vector<int> n;};
vector<int> leavesOf(const Line&L,int w){auto d=degs(L);vector<int> r;for(int y=1;y<dots(L);y++)if(d[y]==1&&parent(L,y)==w)r.push_back(y);return r;}
vector<vector<int>> adj(const Line&L){vector<vector<int>> A(dots(L));for(auto&e:L){A[e.first].push_back(e.second);A[e.second].push_back(e.first);}return A;}
bool shape(const Line&L,Sh&s){auto A=adj(L);auto lf=[&](int x){return x&&A[x].size()==1;};auto cnt=[&](int w){int c=0;for(int y:A[w])c+=lf(y);return c;};
 s.j=cnt(0);if((int)A[0].size()!=s.j+1)return false;int p=0,c=-1;for(int y:A[0])if(!lf(y))c=y;s.L=1;while(A[c].size()==2){int q=A[c][0]==p?A[c][1]:A[c][0];p=c;c=q;s.L++;}
 vector<int> h;for(int y:A[c])if(y!=p){if(lf(y))return false;h.push_back(y);}if(h.size()!=2)return false;sort(h.begin(),h.end());auto isst=[&](int w){return cnt(w)==(int)A[w].size()-1;};
 if(isst(h[0])&&isst(h[1])){s.k="star";s.hub=h;s.n={cnt(h[0]),cnt(h[1])};return true;}
 if(isst(h[1]))swap(h[0],h[1]);if(!isst(h[0])||cnt(h[1])!=1||A[h[1]].size()!=3)return false;int b=-1;for(int y:A[h[1]])if(y!=c&&!lf(y))b=y;if(!isst(b))return false;s.k="hook";s.hub={h[0],b,h[1]};s.n={cnt(h[0]),cnt(b)};return true;}
Builder B;
// returns mark and set. rest graceful always literally tested
char mark(const Line&L,int w,bool bld,vector<int>&D){auto me=leavesOf(L,w);auto good=[&](vector<int> E){return clean(L,E)&&graceful(take(L,E))&&(!bld||B.ok(take(L,E)));};
 for(int y:me)if(good({y})){D={y};return 's';}for(size_t i=0;i<me.size();i++)for(size_t j=i+1;j<me.size();j++)if(good({me[i],me[j]})){D={me[i],me[j]};return 'p';}
 auto d=degs(L);for(int y:me)for(int z=1;z<dots(L);z++)if(d[z]==1&&parent(L,z)!=w&&good({y,z})){D={y,z};return 'c';}return '-';}
int main(int c,char**v){int X=atoi(v[2]),BX=atoi(v[3]);ifstream f(v[1]);string k,T;int L,j,a,b;map<pair<string,int>,set<pii>> cov;map<pair<string,int>,int> nb;long built=0,bbuilt=0,bad=0;
 string ln;while(getline(f,ln)){istringstream is(ln);is>>k>>L>>j>>a>>b>>T;Line E;string e;while(is>>e){int x,y;sscanf(e.c_str(),"%d-%d",&x,&y);E.push_back({x,y});}norm(E);Sh s;if(!graceful(E)||!shape(E,s)||s.k!=k||s.L!=L||s.j!=j||s.n!=vector<int>{a,b}){printf("BAD BASE %s\n",ln.c_str());bad++;continue;}
  nb[{k,L}]++;bool bl=L<=4;if(bl&&!B.ok(E)){puts("BASE NOT BUILDABLE");bad++;}string t;for(int w:s.hub){vector<int> D;t+=mark(E,w,bl,D);}if(t!=T){printf("marks differ %s vs %s\n",t.c_str(),ln.c_str());}
  auto grow=[&](Line P,int h){Sh q;shape(P,q);// find hub h: identify by count & role: follow position through clone
   return P;};(void)grow;
  int sa=T[0]=='s'?1:T[0]=='p'?2:0,sb=T[1]=='s'?1:T[1]=='p'?2:0;
  // walk: clone on hub A repeatedly, and for each on hub B; hubs tracked by slot
  auto step=[&](Line&P,vector<int>&hub,int h){vector<int> D,pos,cp;char m=mark(P,hub[h],false,D);if(m!=T[h])return false;P=clone(P,D,pos,cp);for(int&x:hub)x=pos[x];return true;};
  Line PA=E;vector<int> HA=s.hub;for(int aa=a;aa<=X;aa+=sa){Line P=PA;auto H=HA;for(int bb=b;bb<=X;bb+=sb){built++;Sh q;bool ok=graceful(P)&&shape(P,q)&&q.k==k&&q.L==L&&q.j==j;multiset<int> n1(q.n.begin(),q.n.end()),n2={aa,bb};ok=ok&&(k=="star"?n1==n2:q.n==vector<int>{aa,bb});
     bool wb=bl&&aa<=BX&&bb<=BX;if(wb){bbuilt++;ok=ok&&B.ok(P);}for(size_t h=0;h<H.size()&&ok;h++){vector<int> D;ok=mark(P,H[h],wb,D)==T[h];}
     // two spares outside: still served?
     if(ok&&aa<=12&&bb<=12){Line Q=P;Q.push_back({0,dots(P)});Q.push_back({0,dots(P)+1});ok=graceful(Q);for(size_t h=0;h<H.size()&&ok;h++){vector<int> D;ok=mark(Q,H[h],false,D)==T[h];}}
     if(!ok){bad++;if(bad<10)printf("FAIL %s at (%d,%d)\n",ln.c_str(),aa,bb);}else{cov[{k,L}].insert({aa,bb});if(k=="star")cov[{k,L}].insert({bb,aa});}
     if(!sb||!step(P,H,1))break;}
   if(!sa||!step(PA,HA,0))break;}}
 for(auto&z:cov){printf("%s L=%d, %d base lines; not reached with a,b<=%d:",z.first.first.c_str(),z.first.second,nb[z.first],X);int q=0;for(int x=1;x<=X;x++)for(int y=1;y<=X;y++)if((z.first.first=="hook"||x<=y)&&!z.second.count({x,y})){if(q++<14)printf(" (%d,%d)",x,y);}printf(" [%d]\n",q);}
 printf("descendants built %ld, of which buildability tested %ld, failures %ld\n",built,bbuilt,bad);}
