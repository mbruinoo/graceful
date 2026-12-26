// jumpA CORE READ : q = p+1, no prefix has p+1 nodes on side 0, so some letter 2 at an even position takes the count from p to p+2.
// Layout: w = u M1 M2 v ; M1 lowest, then u and v together in one layer (at most CORE nodes), M2 highest.  tau = a(u M1) - p.
// Reads first letters, last letters, and letters around the jump; M1 and M2 are pieces of T. A branch closes when a layout exists.
#include "lab.h"
struct Need{int i,s;bool operator<(const Need&o)const{return tie(i,s)<tie(o.i,o.s);}};
int CORE,READ;map<string,vector<array<int,2>>> memo; // u|v -> list (tau, side of last node of M1)
struct Rec{string u,v;int tau,s1;V pl;int d1,d2,e,f;};vector<Rec> recs;map<array<int,2>,int> usedT;
vector<array<int,2>>& opts(const string&u,const string&v){string key=u+"|"+v;auto it=memo.find(key);if(it!=memo.end())return it->second;auto&R=memo[key];
 G g;g.add(u,0);g.add(v,(v.size()-1)&1);int c=g.n,au=cnt(u,0,0);int lu=g.last[0],fv=g.first[1];int su=g.side[lu],sf=g.side[fv];int m1first=su^1,m2last=sf^1;
 for(int s1=0;s1<2;s1++)for(int tau=-3;tau<=6;tau++){if(tau==1)continue; int i=au-tau;if(i<0||i+1>=g.c[0])continue;bool ok=false;
  for(int mu=1;mu<c&&!ok;mu++){V S;for(int s=1;s<c;s++)if(s!=mu)S.push_back(s-1);
   for(int r=0;r<g.c[su]&&!ok;r++)for(int r2=0;r2<g.c[sf]&&!ok;r2++){
    // links, relative to |M1|-1: l1=r-d1, l2=c[1-s1]+e-d2, l3=1+c[m2last]+f+r2 : a permutation of {0,mu,c}
    int L[3]={0,mu,c};sort(L,L+3);Rec rec;bool link=false;
    do{int d1=r-L[0],f=L[2]-1-g.c[m2last]-r2;if(d1<0||f<0||f>5||d1>5)continue;for(int d2=0;d2<=5&&!link;d2++){int e=L[1]-g.c[1-s1]+d2;if(e<0||e>5)continue;
      if(lowT(d1,d2,m1first==s1)&&lowT(e,f,(1-s1)==m2last)){link=true;rec.d1=d1;rec.d2=d2;rec.e=e;rec.f=f;}}}while(!link&&next_permutation(L,L+3));
    if(!link)continue;Dir D(g,S,200000);if(!(D.put(g.first[0],i)&&D.put(g.last[1],i+1)&&D.put(lu,r)&&D.put(fv,r2)))continue;if(D.go()){ok=true;rec.u=u;rec.v=v;rec.tau=tau;rec.s1=s1;rec.pl=D.pl;recs.push_back(rec);}}}
  if(ok)R.push_back({tau,s1});}
 return R;}
ll closed=0,open_=0;int deep=0;string ex;set<string> usedR;
// M: letters read before the jump (nearest last) and after it
bool has(const string&S,const string&E,const string&bf,const string&af,int&need){for(size_t a=1;a<=S.size();a++)for(size_t b=1;b<=E.size();b++){string u=S.substr(0,a),v=E.substr(E.size()-b);if(sz(u)+sz(v)>CORE)continue;
  for(auto&o:opts(u,v)){ // cut position j letters after (j>=1 includes the 2) or before
   int t=0;if(o[0]==0&&o[1]==1)return true; // cut just before the 2: M1 ends on side 1
   t=2;if(t==o[0]&&o[1]==0)return true;for(size_t k=0;k<af.size();k++){int s=1-(k&1);t+=s?(af[k]=='0'?0:1):(af[k]=='2'?2:1);if(t==o[0]&&s==o[1])return true;}
   t=0;for(size_t k=0;k<bf.size();k++){char ch=bf[bf.size()-1-k];int s=1-(k&1);t-=s?(ch=='0'?0:1):(ch=='2'?2:1);if(t==o[0]&&(s^1)==o[1])return true;}}}
 (void)need;return false;}
void go(string S,string E,string bf,string af,int turn){int nd=0;if(!K(S)||!K(E)||!K(bf+"2"+af))return;if(has(S,E,bf,af,nd)){closed++;deep=max(deep,(int)(S.size()+E.size()+bf.size()+af.size()));return;}
 int tot=S.size()+E.size()+bf.size()+af.size();if(tot>=READ){open_++;if(ex.empty())ex=S+" ... "+bf+"[2]"+af+" ... "+E;return;}
 for(char c='0';c<'3';c++){int k=turn%4;if(k==0)go(S+c,E,bf,af,turn+1);else if(k==1)go(S,c+E,bf,af,turn+1);else if(k==2)go(S,E,bf,af+c,turn+1);else go(S,E,c+bf,af,turn+1);}}
int main(int c,char**v){CORE=atoi(v[1]);READ=atoi(v[2]);go("","","","",0);
 printf("core %d, letters read <= %d: closed %lld, open %lld %s; deepest %d\n",CORE,READ,closed,open_,ex.c_str(),deep);(void)c;
 // build whole words from the layouts
 Build B;mt19937 rg(7);ll built=0,bad=0,gave=0,tried=0;for(int it=0;it<4000&&tried<1500;it++){string w;while(sz(w)<130+(int)(rg()%30)){static const vector<string>P={"1","20","02","01","10","001","0012","2","21","12"};string p=P[rg()%P.size()];for(int r=1+rg()%4;r--;)w+=p;if(rg()%3==0)w+=char('0'+rg()%3);size_t z;while((z=w.find("000"))!=string::npos)w[z+1]='1';}
  if(w.size()%2==0)w+='1';if(!K(w))continue;V J;for(size_t k=0;k<w.size();k+=2)if(w[k]=='2'){int p=cnt(w.substr(0,k),0,0);if(p>=34&&cnt(w,0,0)-p>=36)J.push_back(k);}if(J.empty())continue;int k=J[rg()%J.size()],p=cnt(w.substr(0,k),0,0),q=p+1;tried++;bool done=false;
  for(size_t ri=0;ri<recs.size()&&!done;ri++){Rec r=recs[ri];if(w.compare(0,r.u.size(),r.u)||w.compare(w.size()-r.v.size(),r.v.size(),r.v))continue;for(int j=k-6;j<=k+7&&!done;j++){if(((j-1)&1)!=r.s1||cnt(w.substr(0,j),0,0)-p!=r.tau)continue;
    int U=r.u.size();string M1=w.substr(U,j-U),M2=w.substr(j,w.size()-j-r.v.size());int m[2]={cnt(M1,U&1,0),cnt(M1,U&1,1)};G cg;cg.add(r.u,0);cg.add(r.v,(r.v.size()-1)&1);int s0=U&1;
    if(sz(M1)<25||sz(M2)<25||ptype(M1)||ptype(M2))continue;int P2s=j&1,ls=(w.size()-r.v.size()-1)&1;(void)ls;(void)P2s;V a=B.solve(M1,m[s0]-1-r.d1,m[r.s1]-1-r.d2),b=B.solve(M2,r.e,r.f);if(a.empty()||b.empty()){gave++;continue;}
    V o;int ku=sz(r.u);for(int x=0;x<cg.n;x++)r.pl[x]+=m[cg.side[x]];o.insert(o.end(),r.pl.begin(),r.pl.begin()+ku);for(int x:a)o.push_back(x);G g2;g2.add(M2,j&1);for(int x=0;x<g2.n;x++)o.push_back(b[x]+m[g2.side[x]]+cg.c[g2.side[x]]);o.insert(o.end(),r.pl.begin()+ku,r.pl.end());
    if(check(w,p,q,o)){built++;done=true;}else{bad++;done=true;printf("WRONG %s %d\n",w.c_str(),p);}}}}
 printf("whole words with q=p+1 at a jump: tried %lld, built and checked %lld, wrong %lld, gave up %lld\n",tried,built,bad,gave);}
