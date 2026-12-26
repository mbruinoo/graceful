// The finite check behind the all-sizes statement.  Only letters in zones are read; everything else is a gap ('G').  A leaf is closed when one of the three tools works with
// cuts in the zones only, pieces with a gap taken from Statement T (parity aside), pieces without a gap from the exact tables.
//   word = [L read in full]            I ..gap1.. J1 | J2 ..gap2.. K          mode B  (L has at most LMAX nodes)
//   word = [F ..gap0.. I0]             I ..gap1.. J1 | J2 ..gap2.. K          mode A
// W = I..J1 is the window: first place p = a(W)-al, last place q = b(W)-be, al in 1..a(last letter of W), be in 1..2.   mode S: both ends on one side, L empty, q=p+1, last letter of W a 2 on that side.
// usage: zones TABDIR A|B|S K maxread [LMIN LMAX]
#include "core.h"
#include <thread>
typedef array<string,6> Z; // F I0 I J1 J2 K   (I0, J1, K are read inwards, i.e. backwards)
enum{ZF,ZI0,ZI,ZJ1,ZJ2,ZK};
struct Scen{array<int,2> g0,g1,g2;const char*nm;};
static int K,MX,XM=getenv("XM")?atoi(getenv("XM")):4;static char mode;static bool anyw=false; // anyw (mode C): the window is any shortest window with p+1 nodes on side 0; q may be below or above its count

struct Job{string L;int sI,sl,al,be;Scen sc;};
static string rev(string s){reverse(s.begin(),s.end());return s;}
static mutex hm;static map<int,long> how;
static bool closed(const Job&J,const Z&z,bool wide=false){string w;vector<array<int,2>> g;int is;
 auto gap=[&](array<int,2> c,int side){ // side wanted for the letter after the gap
  w+='G';if((int)(w.size()&1)!=side)w+='G';g.push_back(c);};
 if(mode=='A'){if(z[ZI0].empty()&&z[ZI].empty())return false;/* else the gaps in front of W and inside W touch */w=z[ZF];int s=(J.sI+(int)z[ZI0].size())&1;gap(J.sc.g0,s);w+=rev(z[ZI0]);}else w=J.L;
 is=w.size();w+=z[ZI];gap(J.sc.g1,(J.sl+(int)z[ZJ1].size()-1)&1);w+=rev(z[ZJ1]);int js=w.size();w+=z[ZJ2];int last=mode=='S'?0:1;gap(J.sc.g2,(last+(int)z[ZK].size()+1)&1);w+=rev(z[ZK]);
 if(z[ZK].empty()){ // the last piece ends inside the gap: side of its last node must be `last`
  if((int)((w.size()-1)&1)!=last){if(w[w.size()-2]=='G')w.pop_back();else w+='G';}}
 Fast Q(w,g);if(getenv("NEAR"))const_cast<Word&>(Q.F).near=const_cast<Word&>(Q.R).near=300;Core C(Q);const Word&W=Q.F;int p,q;
 // W is the LAST crossing: its first letter has at least be nodes on side 1, and every later shortest window with p+1 nodes on side 0 has at most q on side 1.  A reading against this cannot occur.
 if(mode!='S'&&!anyw){int P=W.c(0,is,js)-J.al,R=W.c(1,is,js)-J.be;if(!z[ZI].empty()&&W.c(1,is,is+1)<J.be)return true;for(int i=is+1;i<=is+(int)z[ZI].size();i++)for(int j=js;j<=js+(int)z[ZJ2].size();j++)if(W.c(0,i,j)>P){if(W.c(1,i,j)>R)return true;break;}}
if(mode=='S'){p=W.c(0,is,js)-2;q=p+1;}else{p=W.c(0,is,js)-J.al;q=W.c(1,is,js)-J.be;}
 if(mode=='A'){int gi=z[ZF].size();auto&a=J.sc.g0;auto&r=J.sc.g2;if(!anyw&&(!(a[0]<=p||a[1]>q)||!(r[1]<=q||r[0]>p))){printf("scenario has a cut\n");exit(1);}}
 if(mode=='A'){if(Q.form(0,false,p,q))return true;}else for(int k=0;k<4;k++)if(Q.form(k,true,p,q)||Q.form(k,false,p,q)){if(getenv("HOW")){lock_guard<mutex> l(hm);how[Q.form(k,true,p,q)?k:4+k]++;}return true;}
 if(mode=='A'){static const bool only4=getenv("ONLY4")!=0;if(only4)return XM>0&&Q.gform(0,XM,p,q);
  if(Q.gform(0,XM,p,q)||Q.five(Q.F,p,q,XM)||Q.fiveb(Q.F,p,q,3,8))return true;if(!wide)return false;
  // a stuck leaf: every order of up to WIDE pieces
  for(int r=3;r<=atoi(getenv("WIDE"));r++){Reach X(Q.F,p,q);if(X.run(r)){lock_guard<mutex> l(hm);printf("  wide %d: %s\n",r,show(Q.F,X.g).c_str());fflush(stdout);return true;}}
  return false;}
 for(int k=0;k<4;k++)if(Q.gform(k,3,p,q))return true;return C.run(p,q,K);}
static long leaves=0;static mutex mu;static map<string,long> fails;
// next zone to read: letters near the window first, few at the far ends of the word
static int wt(int x,int n){if(mode!='A')return n*2;return x==ZJ2||x==ZI?n*2:x==ZF?n*3+1:x==ZJ1?n*4+1:x==ZI0?n*6+9:n*3+2;}
static void dfs(const Job&J,const Z&z,int rd,long&lv,bool&bad,string&ex){if(bad)return;if(closed(J,z)){lv++;return;}if(rd>=MX){if(getenv("WIDE")&&closed(J,z,true)){lv++;return;}bad=true;for(int i=0;i<6;i++)ex+=(i?"/":"")+z[i];return;}
 static const vector<int> oB={ZJ2,ZJ1,ZI,ZK},oA={ZJ2,ZJ1,ZI,ZF,ZK,ZI0};const vector<int>&o=mode=='A'?oA:oB;int b=o[0];for(int x:o)if(wt(x,z[x].size())<wt(b,z[b].size()))b=x;
 for(char c='0';c<'3';c++){Z y=z;y[b]+=c;string a=(mode=='A'?rev(y[ZI0]):J.L)+y[ZI],d=rev(y[ZJ1])+y[ZJ2];if(a.find("000")!=string::npos||d.find("000")!=string::npos||y[ZF].find("000")!=string::npos||y[ZK].find("000")!=string::npos)continue;dfs(J,y,rd+1,lv,bad,ex);}}
int main(int c,char**v){loadtabs(v[1]);mode=v[2][0];if(mode=='C'){mode='A';anyw=true;}K=atoi(v[3]);MX=atoi(v[4]);int l0=c>5?atoi(v[5]):0,l1=c>6?atoi(v[6]):0;vector<Job> js;vector<string> Ls;
 if(mode=='B'){if(l0==0)Ls.push_back("");for(int n=max(1,l0);n<=l1;n++)for(auto&kv:TAB[n]){string w;for(int i=(63-__builtin_clzll(kv.first))/2-1;i>=0;i--)w+=char('0'+(kv.first>>(2*i)&3));if(w.find("000")==string::npos)Ls.push_back(w);}}else Ls.push_back("");
 vector<Scen> sc;if(mode!='A')sc={{{0,0},{170,150},{400,430},"L short"}};if(getenv("SG")){int x[4];sscanf(getenv("SG"),"%d,%d,%d,%d",x,x+1,x+2,x+3);sc={{{0,0},{x[0],x[1]},{x[2],x[3]},"sizes given"}};} // sizes of the two gaps
 else{ // left gap, window, right gap.  form 1 (left small): only one of b_W>=a_L, a_W>=b_L is given; form 0 (right small) likewise; ties: b_L = a_R + t
  // scenario a: only a_W >= b_R + slack is given (b_W < a_R);  scenario b: only b_W >= a_R + slack (a_W < b_R).  In both no cut exists: a_L <= p or b_L > q, and b_R <= q or a_R > p (guarded in closed()).
  int sl=getenv("SLACK")?atoi(getenv("SLACK")):25;array<int,2> Wa={30+sl,35},Ra={60,30},Wb={40,45+sl},Rb={45,37+sl};
  sc={{{330,300},Wa,Ra,"right smaller, a_W>=b_R only"},{{330,300},Wb,Rb,"right smaller, b_W>=a_R only"}};
  if(anyw){int g=30+sl;sc={{{330,300},{g+20,g+20},{40,40},"both"}};}
  if(!anyw&&!getenv("NOTIE"))for(int t=-6;t<=12;t++){sc.push_back({{90,60+t},Wa,Ra,"tie a"});sc.push_back({{30,45+t},Wb,Rb,"tie b"});}}
 for(auto&L:Ls)for(auto&s:sc)for(int sl=0;sl<2;sl++)for(int sI=0;sI<2;sI++){if(mode!='A'&&sI!=(int)(L.size()&1))continue;if(mode=='S'){if(sl==0)js.push_back({L,sI,0,2,1,s});continue;}for(int al=1;al<=2;al++)for(int be=anyw?-12:1;be<=2;be++)js.push_back({L,sI,sl,al,be,s});}
 atomic<size_t> nx{0};atomic<long> tot{0},nb{0};vector<thread> th;for(int t=0;t<4;t++)th.emplace_back([&]{size_t i;while((i=nx++)<js.size()){auto&J=js[i];long lv=0;for(char l='0';l<'3';l++){int a=J.sl==0?(l=='2'?2:1):(l=='0'?0:1);if(a<J.al)continue;if(mode=='S'&&l!='2')continue;Z z;z[ZJ1]=string(1,l);bool bad=false;string ex;dfs(J,z,1,lv,bad,ex);if(bad){nb++;lock_guard<mutex> g(mu);string k=string(J.sc.nm)+" (left "+to_string(J.sc.g0[0])+","+to_string(J.sc.g0[1])+")";if(fails[k]++<(getenv("NEX")?atoi(getenv("NEX")):1))printf("OPEN %s: L=%s sI=%d sl=%d al=%d be=%d zones F/I0/I/J1/J2/K %s\n",k.c_str(),J.L.c_str(),J.sI,J.sl,J.al,J.be,ex.c_str());fflush(stdout);}}tot+=lv;}});for(auto&t:th)t.join();
 printf("mode %c K=%d slack %s, at most %d letters read, L of %d..%d nodes (%zu): %zu cases, %ld closed leaves, OPEN %ld\n",mode,K,getenv("SLACK")?getenv("SLACK"):"25",MX,l0,l1,Ls.size(),js.size(),(long)tot,(long)nb);for(auto&f:fails)printf("  %s: %ld\n",f.first.c_str(),f.second); for(auto&h:how)printf(" %s form %d: %ld;",h.first<4?"cut":"four",h.first&3,h.second);if(how.size())puts("");}
