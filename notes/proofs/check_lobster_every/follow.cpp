// follow: does what the text of ../lobster_every_node_27dec.md says, literally, on whole words: chooses the pieces, tests every size
// condition, every pair against Statement D and the count, and (BUILD) labels all pieces, stacks them and tests the whole tree from the definition.
// follow spine|all N0 N1 count seed build(0/1)
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "../../../src/lobster/solve.h"
typedef vector<int> V; static mt19937 g(1);
static const int OWN[4]={1,1,2,3},OTH[4]={0,1,1,1};
static string rv(string s){reverse(s.begin(),s.end());return s;}
static int nod(const string&s){int n=0;for(char c:s)n+=c-'0'+1;return n;}
// nodes on the side of the first spine node, and on the other
static array<int,2> sd(const string&w){array<int,2> a{0,0};for(size_t i=0;i<w.size();i++){int l=w[i]-'0';a[i&1]+=OWN[l];a[(i&1)^1]+=OTH[l];}return a;}
// pair (p,q) = places of first and last spine node. Promised by Statement D? (pieces of at least 26 nodes, so no exception)
static bool D(const string&w,int p,int q){if(nod(w)<26)return false;auto a=sd(w);int A=a[0],l=(w.size()-1)&1,B=a[l];if(p<0||q<0||p>=A||q>=B||(!l&&p==q))return false;auto low=[](int x,int y){int m=min(x,y),M=max(x,y);return m<=4&&(m>0||M>=5);};if(!low(p,q)&&!low(A-1-p,B-1-q))return false;Tree t(w);Demand d;d.add(t.sp[0],p);d.add(t.sp.back(),q);int r=t.reason(d);if(r==2){puts("clash");exit(1);}return r==0;}
// ---- labelling a piece: solver for short ones, Tools 1 and 2 of Statement D for long ones
static Tree forest(const string&x,const string&y,int off){Tree t("0");t=Tree(x);int n0=t.n;Tree s(y);Tree r=t;r.deg.clear();r.ed.clear();r.sz[0]=r.sz[1]=0;r.n=n0+s.n;for(int i=0;i<s.n;i++){r.ad.push_back({});for(int j:s.ad[i])r.ad.back().push_back(j+n0);r.side.push_back(s.side[i]^off);r.twin.push_back(s.twin[i]<0?-1:s.twin[i]+n0);}for(int v:s.sp)r.sp.push_back(v+n0);r.fin();return r;}
static bool lab(const string&w,int p,int q,V&out,int depth=0);
static bool labLow(const string&w,int p,int q,V&out,int depth){auto a=sd(w);int L=w.size();if(p>q){V o;if(!labLow(rv(w),q,p,o,depth))return false;// map nodes back
   vector<int> st(L+1,0);string r=rv(w);for(int i=0;i<L;i++)st[i+1]=st[i]+r[i]-'0'+1;out.clear();for(int i=0;i<L;i++){int j=L-1-i;for(int k=st[j];k<st[j+1];k++)out.push_back(o[k]);}return true;}
 for(int tr=0;tr<60;tr++){bool cut=q>=12?(g()%8!=0):(q>=5&&g()%3==0);if(cut){int k=1+g()%8;if(k>=L-3)continue;string x=w.substr(0,k),y=w.substr(k);int nx=nod(x);if(nx>18||nx<2||nod(y)<26&&nod(y)>22)continue;auto X=sd(x);int z=X[(k-1)&1],G=X[(L-1)&1],d=g()%5;if(z-1-d<0||q-G<0)continue;if(k==1&&z-1-d!=p)continue;if(nod(y)>=26&&!D(y,d,q-G))continue;V lx,ly;Tree t(x);Demand e;e.add(t.sp[0],p);if(k>1){if(((k-1)&1)==0&&p==z-1-d)continue;e.add(t.sp[k-1],z-1-d);}if(p>=X[0]||t.reason(e))continue;if(solve(t,e,g,20000,&lx)!=1)continue;if(!lab(y,d,q-G,ly,depth+1))continue;
    out=lx;Tree ty(y);for(int i=0;i<ty.n;i++)out.push_back(ly[i]+X[(ty.side[i]+k)&1]);return true;}
  int i=1+g()%6,j=1+g()%6;if(i+j>L-4)continue;string x=w.substr(0,i),y=w.substr(L-j),m=w.substr(i,L-i-j);int k=nod(x)+nod(y);if(k<6||k>17)continue;int nm=nod(m);if(nm<26&&nm>22)continue;Tree t=forest(x,y,(L-j)&1);int f=t.sp[0],l=t.sp.back();if(p>=t.sz[t.side[f]]||q>=t.sz[t.side[l]])continue;Solver s(t,g,20000);V un;if(!s.put(f,p,un,0,k-3)||(f!=l&&!s.put(l,q,un,0,k-3)))continue;if(s.rec(0,k-3)!=1)continue;int e1=t.sp[i-1],e2=t.sp[i];int aa=t.sz[t.side[e1]]-1-s.pl[e1],bb=t.sz[t.side[e2]]-1-s.pl[e2];for(int c=0;c<2;c++){int P=c?aa:aa-1,Q=c?bb-1:bb;if(P<0||Q<0)continue;auto M=sd(m);if(P>=M[0]||Q>=M[(m.size()-1)&1])continue;if(nm>=26&&!D(m,P,Q))continue;V lm;if(!lab(m,P,Q,lm,depth+1))continue;
    out.assign(s.pl.begin(),s.pl.begin()+nod(x));Tree tm(m);for(int u=0;u<tm.n;u++)out.push_back(lm[u]+t.sz[(tm.side[u]+i)&1]);out.insert(out.end(),s.pl.begin()+nod(x),s.pl.end());return true;}}
 return false;}
static bool lab(const string&w,int p,int q,V&out,int depth){int n=nod(w);auto a=sd(w);int l=(w.size()-1)&1;if(p<0||q<0||p>=a[0]||q>=a[l]||(!l&&p==q&&w.size()>1))return false;if(n<=25){Tree t(w);Demand d;d.add(t.sp[0],p);if(w.size()>1)d.add(t.sp.back(),q);if(t.reason(d))return false;return solve(t,d,g,60000,&out)==1;}
 int m=min(p,q),M=max(p,q);if(m<=4&&(m>0||M>=5))return labLow(w,p,q,out,depth);V o;if(!labLow(w,a[0]-1-p,a[l]-1-q,o,depth))return false;Tree t(w);out=o;for(int i=0;i<t.n;i++)out[i]=t.sz[t.side[i]]-1-o[i];return true;}
// ---- stacking: pieces = letters [c_i, c_{i+1}); order = pieces from low to high; labels per piece in own places
struct Pc{int a,b,p,q;V fix;};// p,q places of first/last spine node in the piece; fix: labelling given (window B)
static long nbuilt=0,nnot=0;
static bool stackTest(const string&w,vector<Pc> P,vector<int> ord,int v,int t,bool build){ // checks: the sums of the cut edges are the missing ones; v on t if known; whole tree if build
 int k=P.size();vector<array<int,2>> sz(k),below(k);vector<int> N(k+1,0);for(int i=0;i<k;i++){auto s=sd(w.substr(P[i].a,P[i].b-P[i].a));sz[i]={s[P[i].a&1],s[(P[i].a&1)^1]};}// by global side
 array<int,2> cur{0,0};int tot=0;set<int> need;for(int r=0;r<k;r++){int i=ord[r];below[i]=cur;cur[0]+=sz[i][0];cur[1]+=sz[i][1];tot+=sz[i][0]+sz[i][1];if(r<k-1)need.insert(tot-1);}
 for(int i=0;i+1<k;i++){int s1=(P[i].b-1)&1,s2=P[i+1].a&1;int S=below[i][s1]+P[i].q+below[i+1][s2]+P[i+1].p;if(!need.erase(S)){printf("cut edge %d has a wrong sum\n",i);return false;}}
 for(int i=0;i<k;i++){if(P[i].fix.size())continue;if(!D(w.substr(P[i].a,P[i].b-P[i].a),P[i].p,P[i].q)){printf("piece %d not promised\n",i);return false;}}
 if(!build)return true;V all;for(int i=0;i<k;i++){V l=P[i].fix;string x=w.substr(P[i].a,P[i].b-P[i].a);if(l.empty()){bool ok=false;for(int z=0;z<4&&!ok;z++)ok=lab(x,P[i].p,P[i].q,l);if(!ok){nnot++;return true;}}Tree q(x);for(int u=0;u<q.n;u++)all.push_back(l[u]+below[i][(q.side[u]+P[i].a)&1]);}
 Tree T(w);Demand d;d.add(v,t);if(!verify(T,all,d)){puts("BAD LABELLING");return false;}nbuilt++;return true;}
// free end: a second place for the end that is not asked: 1,2 or 5,6 (as in the text). joint = first spine node of the piece
static int freeEnd(const string&w,int p){for(int q:{p>=5?1:5,p>=5?2:6})if(D(w,p,q))return q;return -1;}
struct Res{string tool;bool ok;};static map<string,long> cntT;static int bigc=0;
// ---- Theorem 1. v = spine node of letter i. returns false if the text fails
static bool thm1(string w,int i,int t,bool build){int L=w.size();auto place=[&](const string&w,int i){return i;};int R=0;{string x=rv(w.substr(0,i+1)),y=w.substr(i);auto a=sd(x),b=sd(y);R=a[0]+b[0]-OWN[w[i]-'0'];}
 if(t>(R-1)/2)t=R-1-t;// inside out
 {auto a=sd(rv(w.substr(0,i+1))),b=sd(w.substr(i));if(b[0]<a[0]){w=rv(w);i=L-1-i;}}
 string X=w.substr(0,i),Yp=w.substr(i),Xp=w.substr(0,i+1),Yh=w.substr(i+1);int r=OWN[w[i]-'0'],o=OTH[w[i]-'0'];int vn=nod(X);int ypR=sd(Yp)[0],xO=sd(rv(X))[0];
 int dl=ypR-1-t;if(dl<0){puts("orientation");return false;}
 if(dl<=xO-1){// tool A: v-hat Y below X
  int q1=freeEnd(rv(X),dl),A=ypR;int q2=-1;// v at place t in Y+, far end free
  q2=freeEnd(Yp,t);if(q1<0||q2<0){printf("A: no free end %s %d %d\n",w.c_str(),i,t);return false;}cntT["A"]++;return stackTest(w,{{0,i,q1,dl},{i,L,t,q2}},{1,0},vn,t,build);}
 // tool B: M below X+ below Y, M's last letter on the other side
 auto xs=sd(rv(Xp));for(int c=7;c<=22;c++){int m=0,k=0,mo=0;while(m<t-c&&k<(int)Yh.size()){int l=Yh[k]-'0';if(k&1)m+=OWN[l],mo+=OTH[l];else mo+=OWN[l],m+=OTH[l];k++;}
  if(m!=t-c)continue;if(!(k&1)){int l=k<(int)Yh.size()?Yh[k]-'0':9;if(l==0){k++;mo++;}else continue;}// last letter on O; a bare node on O changes nothing on R
  string M=Yh.substr(0,k),Y=Yh.substr(k);auto ms=sd(M);auto ys=sd(Y);
  // size conditions of the text
  if(nod(M)<26||mo<c+2||xs[0]<c+2||nod(Xp)<26||nod(Y)<26||ys[0]<2+xs[1]+2){printf("B: a size condition fails %s %d %d c=%d\n",w.c_str(),i,t,c);return false;}
  int q1=freeEnd(rv(Xp),c);if(q1<0)continue;for(int d=1;d<=2;d++){int q3=freeEnd(Y,d+xs[1]);if(q3<0)continue;if(!D(M,ms[0]-1-c,ms[0]-1-d))continue;cntT["B"]++;bigc=max(bigc,c);return stackTest(w,{{0,i+1,q1,c},{i+1,i+1+k,ms[0]-1-c,ms[0]-1-d},{i+1+k,L,d+xs[1],q3}},{1,0,2},vn,t,build);}}
 printf("B: no c works %s %d %d\n",w.c_str(),i,t);return false;}
// ---- windows of Lemma W, found by search
struct Win{int a,b;V pl;int c;};// letters i-a..i+b
static map<string,vector<pair<int,Win>>> wm;
static const vector<pair<int,Win>>& windows(const string&w,int i,int off,int ty){int lo=max(0,i-13),hi=min((int)w.size(),i+14);string key=w.substr(lo,hi-lo)+"/"+to_string(off)+to_string(ty);auto it=wm.find(key);if(it!=wm.end())return it->second;vector<pair<int,Win>> r;set<int> have;
 for(int tot=0;tot<=18;tot++)for(int a=0;a<=i;a++)for(int b=0;i+b<(int)w.size();b++){int na=nod(w.substr(i-a,a)),nb=nod(w.substr(i+1,b));if(nb>18)break;if(na+nb!=tot)continue;string x=w.substr(i-a,a+b+1);Tree t(x);int v=na+off,e=t.sp[0],f=t.sp.back(),out=0;for(int y=0;y<t.n;y++)if(t.side[y]==t.side[v]&&((y<na&&!ty)||y>=na+(w[i]-'0')+1))out++;
   for(int k=-7;k<=5;k++){if(have.count(k))continue;int c=k+out;if(c<0||c>=t.sz[t.side[v]])continue;for(int A=0;A<=4&&!have.count(k);A++)for(int B=0;B<=4;B++){int p=ty?t.sz[t.side[e]]-1-A:A;if(p<0||p>=t.sz[t.side[e]]||B>=t.sz[t.side[f]])continue;if(e==f&&p!=B)continue;if(e!=f&&t.side[e]==t.side[f]&&p==B)continue;Demand d;d.add(v,c);auto ad=[&](int y,int z){for(int j=0;j<d.k;j++)if(d.v[j]==y)return d.p[j]==z;d.add(y,z);return true;};if(!ad(e,p)||!ad(f,B))continue;bool cl=false;for(int j=0;j<d.k;j++)for(int l=0;l<j;l++)if(t.side[d.v[j]]==t.side[d.v[l]]&&d.p[j]==d.p[l])cl=true;if(cl||(t.n>1&&t.reason(d)))continue;V pl;if(t.n==1)pl=V(1,0);else if(solve(t,d,g,20000,&pl)!=1)continue;r.push_back({k,{a,b,pl,c}});have.insert(k);break;}}
   int run=0;for(int k=-7;k<=5;k++){run=have.count(k)?run+1:0;if(run>=4){vector<pair<int,Win>> z;for(auto&q:r)if(q.first<=k&&q.first>k-4)z.push_back(q);return wm[key]=z;}}}
 return wm[key]={};}
// second value of a middle piece whose inner end stands at measure x: 1,2 or 5,6
static array<int,2> two(int x){return x>=5?array<int,2>{1,2}:array<int,2>{5,6};}
// ---- Theorem 2. v = node off of letter i, any kind
static bool thm2(string w,int i,int off,int t,bool build){int L=w.size();bool sp=off==0;auto onO=[&](){return off==1;};auto sideof=[&](int j,int i){return ((j-i)&1)^(off==1);};// 0 = R (v's side), 1 = O for the spine node of letter j
 auto cum=[&](const string&w,int i,int j){// nodes strictly between letter i and cut: letters i+1..j (j>i) or j..i-1 (j<i) : [R,O]
  array<int,2> a{0,0};int lo=j>i?i+1:j,hi=j>i?j:i-1;for(int x=lo;x<=hi;x++){int s=((x-i)&1)^(off==1),l=w[x]-'0';a[s]+=OWN[l];a[1-s]+=OTH[l];}return a;};
 int rh=0;{Tree q(string(1,w[i]));for(int y=0;y<q.n;y++)rh+=q.side[y]==q.side[off];}
 auto X=cum(w,i,0),Y=cum(w,i,L-1);if(i==0||i==L-1)return false;int R=X[0]+Y[0]+rh;if(t>(R-1)/2)t=R-1-t;if(Y[0]<X[0]){w=rv(w);i=L-1-i;swap(X,Y);}int vn=nod(w.substr(0,i))+off;
 int N1=Y[0]-t;string tool=N1<157?"G":X[1]>=N1+271?"b":"a";const auto&W=windows(w,i,off,tool=="G"?1:0);if(W.size()<4){puts("no window");return false;}
 int U0=tool=="b"?30:tool=="a"?296:200;int prev=-9;int goodL=0;
 // left cuts, outward; right cuts by exactness
 vector<int> LR(1,0);array<int,2> l{0,0};for(int j=i-1;j>0;j--){int s=((i-j)&1)^(off==1),q=w[j]-'0';l[s]+=OWN[q];l[1-s]+=OTH[q];if(l[0]<U0)continue;if(l[0]>U0+51)break;if(tool=="b"&&s!=0)continue;if(tool=="G"&&s!=1)continue;
  array<int,2> m{0,0};for(int z=i+1;z<L-1;z++){int s2=((z-i)&1)^(off==1),q2=w[z]-'0';m[s2]+=OWN[q2];m[1-s2]+=OTH[q2];if(s2!=1)continue;for(auto&kw:W){int kp=kw.first;const Win&B=kw.second;bool hit=tool=="G"?(X[0]-l[0]+m[0]+kp==t):(l[0]+m[0]+kp==t);if(!hit)continue;
    // pieces X1 = [0,j) X2=[j,i-a) B=[i-a,i+b+1) M=[i+b+1,z+1) Y=[z+1,L)
    int a=i-B.a,b=i+B.b+1;string x1=w.substr(0,j),x2=w.substr(j,a-j),bb=w.substr(a,b-a),mm=w.substr(b,z+1-b),yy=w.substr(z+1);if(nod(x2)<26||nod(mm)<26||nod(x1)<26||nod(yy)<26){printf("%s: short piece\n",tool.c_str());return false;}
    Tree tb(bb);int e=tb.sp[0],f=tb.sp.back();auto X1=sd(rv(x1)),X2=sd(x2),MM=sd(mm),YY=sd(yy);int ls=(x2.size()-1)&1,ms=(mm.size()-1)&1;
    // sides are named by "side of the first spine node of the piece": convert when needed with S(piece, global side)
    auto G=[&](const array<int,2>&c,int first,int gs){return c[(first^gs)&1];};array<int,2> gB{tb.sz[a&1],tb.sz[(a&1)^1]};auto X1g=[&](int gs){return G(X1,(j-1)&1,gs);};auto X2g=[&](int gs){return G(X2,j&1,gs);};auto Mg=[&](int gs){return G(MM,b&1,gs);};auto Yg=[&](int gs){return G(YY,(z+1)&1,gs);};
    int ye=(z+1)&1;int yl=z&1;int x1s=(j-1)&1,x2s=j&1;int al=B.pl[e],be=B.pl[f];
    if(tool!="G"){int D1=be+X2g((b-1)&1);if(Mg(b&1)<D1+2){printf("%s: M too short\n",tool.c_str());return false;}
      for(int d3:two(al))for(int d:two(D1)){int x1p=d3+gB[x2s]+(tool=="b"?Yg(x2s):0),yp=d+gB[yl]+X2g(yl)+(tool=="a"?X1g(yl):0);
        if(X1g(x1s)<x1p+2||Yg(ye)<yp+2){printf("%s: a size condition fails\n",tool.c_str());return false;}
        int q1=freeEnd(rv(x1),x1p),q2=freeEnd(yy,yp);if(q1<0||q2<0)continue;Pc p2{j,a,X2[0]-1-d3,X2[ls]-1-al};Pc p4{b,z+1,MM[0]-1-D1,MM[ms]-1-d};if(!D(x2,p2.p,p2.q)||!D(mm,p4.p,p4.q))continue;cntT[tool]++;return stackTest(w,{{0,j,q1,x1p},p2,{a,b,al,be,B.pl},p4,{z+1,L,yp,q2}},tool=="b"?vector<int>{3,1,2,4,0}:vector<int>{3,1,2,0,4},vn,t,build);}}
    else{int ad=tb.sz[tb.side[e]]-1-al;for(int P:two(ad))for(int d:two(be)){int dep=P+Mg(x2s)+gB[x2s],yp=d+gB[yl]+X2g(yl);if(X1g(x1s)<dep+2||Yg(ye)<yp+2){puts("G: a size condition fails");return false;}int x1p=X1g(x1s)-1-dep;int q1=freeEnd(rv(x1),x1p),q2=freeEnd(yy,yp);/* X1 is asked by depth: free end by depth too */ if(q1<0){auto r=sd(rv(x1));int le=(x1.size()-1)&1;for(int q:two(dep)){if(D(rv(x1),x1p,r[le]-1-q))q1=r[le]-1-q;}}if(q1<0||q2<0)continue;Pc p2{j,a,P,ad},p4{b,z+1,MM[0]-1-be,MM[ms]-1-d};if(!D(x2,p2.p,p2.q)||!D(mm,p4.p,p4.q))continue;cntT[tool]++;return stackTest(w,{{0,j,q1,x1p},p2,{a,b,al,be,B.pl},p4,{z+1,L,yp,q2}},{0,3,2,1,4},vn,t,build);}}
   }if((tool=="G"?X[0]-l[0]+m[0]-7:l[0]+m[0]-7)>t)break;}}
 printf("%s: nothing works, t=%d N1=%d\n",tool.c_str(),t,N1);return false;}
// stiff side (text, section 2): letters z read outward from v; the first k0 (3 for Theorem 1, 23 for Theorem 2) and the last left out, the rest all 1/3 or 0,2 in turn, and a stiff last letter
static bool stiff(const string&z,int k0){int n=z.size();if(n<k0+3)return true;bool I=true,II=true;for(int i=k0;i<n-1;i++){if(z[i]!='1'&&z[i]!='3')I=false;if(z[i]!='0'&&z[i]!='2')II=false;if(i>k0&&z[i]==z[i-1])II=false;}char l=z[n-1],p=z[n-2];return (I&&l=='0')||(II&&((l=='1'&&p=='2')||(l=='0'&&p=='0')));}
static string word(int n,int kind){string w;auto add=[&](const string&s){for(char c:s){if((w+c).find("000")!=string::npos)continue;if((int)nod(w)>=n)return;w+=c;}};int per=1+g()%5;string p;while((int)p.size()<per)p+=char('0'+g()%4);if(p.find_first_not_of('0')==string::npos)p="0"+string("1");
 while(nod(w)<n){int k=kind>=0?kind:g()%6;int len=1+g()%(kind==5?40:120);for(int j=0;j<len&&nod(w)<n;j++){if(k==0)add(string(1,'0'+g()%4));else if(k==1)add(string(1,g()%2?'1':'3'));else if(k==2)add("20");else if(k==3)add("31");else if(k==4)add(p);else add(g()%2?"3":"1");}if(g()%2)add(string(1,'0'+g()%4));}return w;}
int main(int c,char**v){string mode=v[1];int N0=atoi(v[2]),N1=atoi(v[3]),cnt=atoi(v[4]);g.seed(atoi(v[5]));bool build=atoi(v[6]);long asked=0,fail=0,stf=0;int side=mode=="spine"?(c>7?atoi(v[7]):73):(c>7?atoi(v[7]):1200),far=mode=="spine"?(c>8?atoi(v[8]):71):(c>8?atoi(v[8]):1800);
 while(asked<cnt){string w=word(N0+g()%(N1-N0+1),(int)(g()%8)-2);int L=w.size();for(int rep=0;rep<6;rep++){int i;{vector<int> ok;int s=0,n=nod(w);for(int j=0;j<L;j++){int l=w[j]-'0'+1;if(s>=side&&n-s-l>=side)ok.push_back(j);s+=l;}if(ok.empty())break;i=ok[g()%3==0?0:g()%ok.size()];}
   string a=rv(w.substr(0,i)),b=w.substr(i+1);int off=0;if(mode!="spine"){int l=w[i]-'0';if(!l)continue;off=1+g()%min(l,2);}int k0=mode=="spine"?3:23;if(stiff(a,k0)||stiff(b,k0)){stf++;continue;}
   Tree q(string(1,w[i]));int R=0;{Tree T(w);R=T.sz[T.side[nod(w.substr(0,i))+off]];}if(R<2*far+1)continue;int t=g()%3==0?far+g()%4:g()%3==0?(R-1)/2-g()%3:far+g()%(R-2*far);t=min(t,R-1-far);asked++;bool ok=mode=="spine"?thm1(w,i,t,build):thm2(w,i,off,t,build);if(!ok){fail++;if(fail>10){puts("many failures");return 1;}}}}
 printf("%s: asked %ld failed %ld (stiff sides skipped %ld)  tools:",mode.c_str(),asked,fail,stf);for(auto&x:cntT)printf(" %s %ld",x.first.c_str(),x.second);printf("  largest c %d  whole labellings built and right %ld, builder gave up %ld\n",bigc,nbuilt,nnot);return fail>0;}
