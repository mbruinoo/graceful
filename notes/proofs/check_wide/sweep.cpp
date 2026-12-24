// Which pairs (word, node) with n nodes have no usable cut (U1..U5) into two good pieces?
// good = 31 nodes or more, or 18..30 nodes and settled by base.cpp (bad pairs are read from the file).
// sweep badfile n outfile
// sweep badfile n outfile p : only pairs where some cut has an unsettled piece of p to 30 nodes. The words start with that piece
//   (either way round) and are read on from there: v is its unsettled node, or its last spine node is unsettled and v comes later.
//   On v's side the piece and the rest differ by at most 8 (Lemma 2).
// Words are read letter by letter; a pair is dropped as soon as the letters read prove a cut. What is left at the end is tested literally.
#define MX 128
#include "wide.h"
#include <omp.h>
#include <unordered_set>
#include <set>
#include <fstream>
#include <iostream>
#include <sstream>
std::unordered_set<str> bad;
str canon(const str&w,int v){Tree T(w);str m(w.rbegin(),w.rend());int s=T.step[v];bool leaf=v>=T.L;if(m<w){s=T.L-1-s;return m+(leaf?"L":"N")+std::to_string(s);}
  str a=w+(leaf?"L":"N")+std::to_string(s);if(m==w){str b=w+(leaf?"L":"N")+std::to_string(T.L-1-s);return std::min(a,b);}return a;}
bool good(const str&w,int s,bool leaf){int n=nodes(w);if(n>=31)return true;if(n<18)return false;
  int L=w.size();str m(w.rbegin(),w.rend());
  str k1=w+(leaf?"L":"N")+std::to_string(s),k2=m+(leaf?"L":"N")+std::to_string(L-1-s);
  return !bad.count(k1)&&!bad.count(k2);}
// literal test, both pieces known
bool usable(const str&w,int v,int c){ // v right of the cut, c letters in x
  Tree T(w);int L=T.L,s=T.step[v]+1;if(c<1||s<c+2)return false;
  int cnt[2][2]={{0,0},{0,0}};for(int x=0;x<T.n;x++)cnt[T.step[x]+1<=c?0:1][T.side[x]]++;
  for(int i=0;i<4;i++)if(cnt[i/2][i%2]<7)return false;
  int R=T.side[v],P=(c-1)&1,Q=1-P;str x=w.substr(0,c),y=w.substr(c);Tree X(x),Y(y);int vy=v<L?v-c:Y.lf[s-1-c];
  auto isfree=[&](const str&p,int av){for(int i=1;i+1<(int)p.size();i++)if(p[i]=='0'&&i!=av)return true;return false;};
  bool fx=isfree(x,-1),fy=isfree(y,vy<Y.L?vy:-1);Allow AY(y,vy),AX(x,X.L-1);bool ty=AY.tight();
  if(cnt[0][R]>cnt[1][R])return false;int miss=cnt[1][Q]-cnt[0][P];
  if(!(miss<=5||(miss==6&&fx&&fy&&!ty)))return false;
  if(x.back()=='0'&&!fx&&x[0]!='0')return false;
  bool vint=vy<Y.L-1&&y[vy]=='0';if(y[0]=='0'&&!fy&&!(y.back()=='0'&&!vint))return false;
  if(AX.tight()&&x[0]!='0')return false;
  if(ty&&(y[0]!='1'||!(fx||(AY.shR&&cnt[1][R]>=cnt[0][R]+2))))return false;
  return good(x,c-1,false)&&good(y,vy<Y.L?vy:s-1-c,vy>=Y.L);}
bool anycut(const str&w,int v){Tree T(w);int L=T.L;for(int c=1;c<L;c++)if(usable(w,v,c))return true;
  str m(w.rbegin(),w.rend());Tree M(m);int mv=v<L?L-1-v:M.lf[L-1-T.step[v]];for(int c=1;c<L;c++)if(usable(m,mv,c))return true;return false;}
// words with at least one unsettled pair, both ways round, by (nodes on the side of step 1, nodes on the other side)
std::vector<str> badw[64][64];
struct Walk{ int n,tot[2]; str w; int cn[MX][2]; bool gz[MX]; std::set<str>*out; long nodesv=0; bool part=false;
  bool bare(int i){return w[i-1]=='0';}
  int zc[MX]={0}; // bare steps among the first k
  bool zero(int i,int j,int not_=-1){if(j<i)return false;int z=zc[j]-zc[i-1];if(not_>=i&&not_<=j)z--;return z>0;}
  // A cut that is proved except that the right piece y has 18 to 30 nodes: it can fail only if y is one of the unsettled words.
  // Those are written out here and tested literally. kind 0: later v on side R; 1: v = node q of w right of the cut; 2: v left of the cut
  void written(int c,int kind,int R,int q){int f=c&1;int na=tot[f]-cn[c][f],nb=tot[1-f]-cn[c][1-f];int k=w.size();if(na>=64||nb>=64)return;
    for(const str&y:badw[na][nb]){ if((int)y.size()<k-c||y.compare(0,k-c,w,c,k-c))continue; str full=w.substr(0,c)+y;if(!inclass(full))continue;
      Tree T(full);auto test=[&](int v){if(!anycut(full,v)){
        #pragma omp critical
        out->insert(canon(full,v));}};
      if(kind==0){for(int v=0;v<T.n;v++)if(T.side[v]==R&&T.step[v]>=k&&!good(y,T.step[v]-c,v>=T.L))test(v);}
      else{int st=q>>1;int v=(q&1)?T.lf[st-1]:st-1;if(kind==1?!good(y,st-1-c,q&1):!good(y,0,false))test(v);}}}
  // later v (step > k) on side R: is some left cut proved?
  bool later(int R){int k=w.size(),cond=0;
    for(int c=k-2;c>=1;c--){ if(!gz[c])continue; if(2*cn[c][R]>tot[R])continue; if(2*cn[c][R]<tot[R]-16)break;
      if(c<=0)break;int P=(c-1)&1,Q=1-P;int xs=cn[c][0]+cn[c][1];if(n-xs<18)continue;
      if(cn[c][0]<7||cn[c][1]<7||tot[0]-cn[c][0]<7||tot[1]-cn[c][1]<7)continue;
      int miss=tot[Q]-cn[c][Q]-cn[c][P];if(miss>6)continue;
      bool fx=zero(2,c-1);if(bare(c)&&!fx&&!bare(1))continue; if(bare(c)&&bare(c-1)&&!bare(1)&&!zero(2,c-2))continue;
      bool nt=false;for(int j=c+2;j<k&&!nt;j++)if(bare(j)&&zero1(j+1,k))nt=true; // a bare step, then a leafed one: not tight at the far end
      bool ul=!bare(c+1);
      if(miss==6&&!(fx&&nt))continue;
      if(!ul&&!nt)continue;
      if(!nt&&!(fx||tot[R]-2*cn[c][R]>=2))continue;
      if(n-xs<31){if(!cond)cond=c;continue;} return true;}
    if(cond){written(cond,0,R,0);return true;}
    return false;}
  bool zero1(int i,int j){return j>=i&&zc[j]-zc[i-1]<j-i+1;}
  bool known(int s,bool leaf){ // v at a step already read
    int k=w.size(),R=leaf?1-((s-1)&1):(s-1)&1;bool vb=!leaf&&bare(s)&&s>1;int nv=vb?s:-1,cond=0,ckind=0;
    if(k>=s+2)for(int c=s-2;c>=1;c--){ if(2*cn[c][R]<tot[R]-16)break;if(!gz[c]||2*cn[c][R]>tot[R])continue;int P=(c-1)&1,Q=1-P;int xs=cn[c][0]+cn[c][1];if(n-xs<18)continue;
      if(cn[c][0]<7||cn[c][1]<7||tot[0]-cn[c][0]<7||tot[1]-cn[c][1]<7)continue;
      int miss=tot[Q]-cn[c][Q]-cn[c][P];if(miss>6)continue;
      bool fx=zero(2,c-1);if(bare(c)&&!fx&&!bare(1))continue;if(bare(c)&&bare(c-1)&&!bare(1)&&!zero(2,c-2))continue;
      bool fy=zero(c+2,k-1,nv),near=s==c+2; // v is not at the last two steps, so not tight at the far end
      if(near){ // surely not tight?
        if(!leaf&&!(vb&&bare(s+1)))near=false; if(leaf&&!bare(s+1))near=false;}
      if(!fy&&bare(c+1))continue; if(miss==6&&!(fx&&fy&&!near))continue; if(near&&!(fx&&!bare(c+1)))continue;
      if(n-xs<31){if(!cond)cond=c,ckind=1;continue;} return true;}
    for(int c=s+1;c<=k-3;c++){ // right cut, read backwards
      if(2*cn[c][R]<tot[R])continue;if(2*cn[c][R]>tot[R]+16)break;int Pz=(c-1)&1,U=1-Pz;int xs=cn[c][0]+cn[c][1];if(n-xs<18||xs<18)continue;
      if(cn[c][0]<7||cn[c][1]<7||tot[0]-cn[c][0]<7||tot[1]-cn[c][1]<7)continue;
      int miss=cn[c][Pz]-(tot[U]-cn[c][U]);if(miss>6)continue;
      bool ff=zero(c+2,k-1); // the piece without v is free
      if(bare(c+1)&&!ff)continue; if(bare(c+1)&&bare(c+2)&&!zero(c+3,k-1))continue;
      bool fv=zero(2,c-1,nv);if(bare(c)&&!fv&&!(bare(1)&&!vb))continue;
      bool t=false,tl=false;if(zc[c-1]-zc[1]<=3){str x=w.substr(0,c);Tree X(x);Allow A(x,leaf?X.lf[s-1]:s-1);t=A.tight();tl=A.shL;}
      if(miss==6&&!(ff&&fv&&!t))continue;
      if(t&&!(!bare(c)&&(ff||(tl&&2*cn[c][R]-tot[R]>=2))))continue;
      if(xs<31&&!good(w.substr(0,c),s-1,leaf))continue;
      if(n-xs<31){if(!cond)cond=c,ckind=2;continue;} return true;}
    if(cond){written(cond,ckind,R,s*2+leaf);return true;}
    return false;}
  bool okclass(bool full){int k=w.size();if(k>=3&&bare(k)&&bare(k-1)&&bare(k-2))return false;
    for(int h=0;h<2;h++){int cur=0,best=0;for(int i=2;i<=(full?k-1:k-1);i++)if(bare(i)){cur=std::max(0,cur)+((i&1)==h?1:-1);best=std::max(best,cur);}if(best<=1)return true;}return false;}
  void go(int lat,std::vector<int> un){ nodesv++; // lat: bit R = still open for later v on side R; un: open nodes, step*2+leaf
    int k=w.size();int a=k?cn[k][0]:0,b=k?cn[k][1]:0;
    if(a==tot[0]&&b==tot[1]){if(!okclass(true))return;Tree T(w);
      for(int q:un){int s=q>>1;int v=(q&1)?T.lf[s-1]:s-1;if(!anycut(w,v)){
        #pragma omp critical
        out->insert(canon(w,v));}}
      return;}
    if(k){ for(int R=0;R<2;R++)if((lat>>R&1)&&later(R))lat&=~(1<<R);
      std::vector<int> u2;for(int q:un){int s=q>>1;bool lf=q&1;if(!known(s,lf))u2.push_back(q);}un.swap(u2);
      // by mirroring: only words whose part up to the balance point has at most n/2+4 nodes.
      auto drop=[&](int R){lat&=~(1<<R);std::vector<int>u3;for(int q:un){int s=q>>1;int r=(q&1)?1-((s-1)&1):(s-1)&1;if(r!=R)u3.push_back(q);}un.swap(u3);};
      if(!part)for(int R=0;R<2;R++)if(2*(a+b)>n+8&&2*cn[k][R]<=tot[R])drop(R);
      if(!lat&&un.empty())return; if(!okclass(false))return;}
    int sd=k&1; // side of the next step
    for(int ch=0;ch<2;ch++){ int na=a+(sd==0)+(ch&&sd==1),nb=b+(sd==1)+(ch&&sd==0);if(na>tot[0]||nb>tot[1])continue;
      // a rest with ra, rb nodes: each step puts one on its side; crude limits ra<=2rb+2, rb<=2ra+2
      int ra=tot[0]-na,rb=tot[1]-nb;if(ra>2*rb+2||rb>2*ra+2)continue;
      w.push_back('0'+ch);zc[k+1]=zc[k]+!ch;cn[k+1][0]=na;cn[k+1][1]=nb;gz[k+1]=good(w,k,false);
      std::vector<int> u=un;if(lat>>sd&1)u.push_back((k+1)*2);if(ch&&(lat>>(1-sd)&1))u.push_back((k+1)*2+1);
      go(lat,u);w.pop_back();}
  }};
int main(int c,char**a){std::ifstream f(a[1]);str w;int s;char t;str l;while(std::getline(f,l)){std::istringstream i(l);str k;i>>k;bad.insert(k);}
  {std::set<str> ws;for(auto&k:bad){str x=k.substr(0,k.find_first_of("LN"));ws.insert(x);ws.insert(str(x.rbegin(),x.rend()));}
   for(auto&x:ws){Tree T(x);badw[T.sz[0]][T.sz[1]].push_back(x);}}
  int n=atoi(a[2]);std::set<str> out;double t0=omp_get_wtime();long tot=0;
  // work units: sizes of the sides and the first 8 letters are spread by dynamic scheduling over (A, first letters)
  struct Job{int A;int pre;};std::vector<Job> J;
  struct Pre{str w;int s;bool leaf,later;};std::vector<Pre> P;
  if(c>4){int p=atoi(a[4]);for(auto&k:bad){size_t i=k.find_first_of("LN");str x=k.substr(0,i);bool lf=k[i]=='L';int s=atoi(k.c_str()+i+1);if(nodes(x)<p||nodes(x)>30||nodes(x)>=n)continue;
      for(int m=0;m<2;m++){P.push_back({x,s,lf,false});if(!lf&&s==(int)x.size()-1)P.push_back({x,s,lf,true});x=str(x.rbegin(),x.rend());s=(int)x.size()-1-s;}}
    for(int A=0;A<=n;A++)if(A<=2*(n-A)+2&&n-A<=2*A+2)for(size_t i=0;i<P.size();i++)J.push_back({A,(int)i});}
  else for(int A=0;A<=n;A++)if(A<=2*(n-A)+2&&n-A<=2*A+2)for(int p=0;p<64;p++)J.push_back({A,p});
  #pragma omp parallel for schedule(dynamic,1) reduction(+:tot)
  for(size_t j=0;j<J.size();j++){Walk W;W.n=n;W.tot[0]=J[j].A;W.tot[1]=n-J[j].A;W.out=&out;std::vector<int> un;bool ok=true;int x[2]={0,0};
    if(c>4){Pre&q=P[J[j].pre];W.part=true;int k=0;for(char ch:q.w){int sd=k&1;x[sd]++;if(ch=='1')x[1-sd]++;W.w.push_back(ch);k++;W.zc[k]=W.zc[k-1]+(ch=='0');W.cn[k][0]=x[0];W.cn[k][1]=x[1];W.gz[k]=good(W.w,k-1,false);}
      if(x[0]>W.tot[0]||x[1]>W.tot[1])continue;int lat=0;auto near=[&](int R){return std::abs(2*x[R]-W.tot[R])<=8;};
      if(q.later){for(int R=0;R<2;R++)if(near(R))lat|=1<<R;if(!lat)continue;}else{int R=q.leaf?1-(q.s&1):q.s&1;if(!near(R))continue;un.push_back((q.s+1)*2+q.leaf);}
      W.go(lat,un);tot+=W.nodesv;continue;}
    for(int k=0;k<6&&ok;k++){int ch=J[j].pre>>k&1,sd=k&1;x[sd]++;if(ch)x[1-sd]++;W.w.push_back('0'+ch);W.zc[k+1]=W.zc[k]+!ch;W.cn[k+1][0]=x[0];W.cn[k+1][1]=x[1];W.gz[k+1]=false;un.push_back((k+1)*2);if(ch)un.push_back((k+1)*2+1);if(!W.okclass(false))ok=false;}
    if(ok)W.go(3,un);tot+=W.nodesv;}
  std::ofstream o(a[3]);for(auto&s:out)o<<s<<"\n";
  std::set<str> ws;for(auto&s:out)ws.insert(s.substr(0,s.find_first_of("LN")));
  printf("n=%d pairs without a usable cut %zu words %zu steps %ld %.1fs\n",n,out.size(),ws.size(),tot,omp_get_wtime()-t0);}
