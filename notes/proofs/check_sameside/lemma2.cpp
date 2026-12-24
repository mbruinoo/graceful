// Lemma 2 of sameside_24dec.md, transcribed: for every word and node the text names one cut; is it usable (U1 to U5)?
//   lemma2 Lmin Lmax            all words with that many letters
//   lemma2 Lmin Lmax random N   N random words per length
// Also prints the least number of nodes of a tree from which the named cut leaves two pieces of >= 31 nodes.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<char> V; // V[1..L], entry 0 unused
struct C{int L;V w;int s;bool leaf;}; // node = spine node at s, or its leaf
static C mir(const C&x){C y=x;for(int i=1;i<=x.L;i++)y.w[i]=x.w[x.L+1-i];y.s=x.L+1-x.s;return y;}
// ---- U1..U5 straight from their statement; cut after c letters, v in the right part
static bool shapes(const V&y,int s,bool leaf){ // y[1..k], v = leaf at step s near the left end
  int k=y.size()-1;if(!leaf||s>2||!y[s])return false; vector<int> z;for(int i=2;i<k;i++)if(!y[i])z.push_back(i);
  if(s==1)return z.empty()||z==vector<int>{2}; return z==vector<int>{3};}
static bool usable(const C&x,int c){ int L=x.L,s=x.s;if(c<3||c>L-3||s<c+2)return false;
  auto cnt=[&](int from,int to,int par){int n=0;for(int i=from;i<=to;i++){if((i&1)==par)n++;else if(x.w[i])n++;}return n;};
  int R=x.leaf?1-(s&1):(s&1),P=c&1,Q=1-P;
  int Rx=cnt(1,c,R),Ry=cnt(c+1,L,R),Px=cnt(1,c,P),Qy=cnt(c+1,L,Q);
  if(Rx>Ry||Qy-Px>5)return false;
  bool x0=false;for(int i=2;i<c;i++)x0|=!x.w[i];
  if(!x.w[c]&&!x0&&x.w[1])return false;
  if(!x.w[c+1]){bool o=false;for(int i=c+2;i<L;i++)o|=!x.w[i]&&!(i==s&&!x.leaf);bool vin=!x.leaf&&!x.w[s]&&s<L;if(!o&&!(!x.w[L]&&!vin))return false;}
  V y(1,0);for(int i=c+1;i<=L;i++)y.push_back(x.w[i]);V r(1,0);for(int i=L;i>c;i--)r.push_back(x.w[i]);
  bool near=shapes(y,s-c,x.leaf),far=shapes(r,L+1-s,x.leaf);
  if(near||far){if(!x.w[c+1])return false;if(!x0&&!(far&&Ry>=Rx+2))return false;}
  return true;}
static int nodes(const V&w,int a,int b){int n=0;for(int i=a;i<=b;i++)n+=1+w[i];return n;}
static map<string,long> tally;
// ---- the text. Returns cut in x (left cut) or in the mirror image (mirrored=true)
struct Ans{int c;bool m;const char*why;};
static Ans text(const C&x,bool secondTry=false){
  int L=x.L,s=x.s;const V&w=x.w;int R=x.leaf?1-(s&1):(s&1);
  int ez=-1;for(int i=2;i<L;i++)if(!w[i])ez=i&1;
  int E=ez; if(ez<0){E=R;if(!w[1]&&!w[L]&&(1&1)!=R&&(L&1)!=R)E=1-R;}
  int e1=(!w[1]&&1!=E),e2=(!w[L]&&(L&1)!=E);
  auto Z=[&](int a,int b){int n=0;for(int i=max(a,1);i<=min(b,L);i++)if((i&1)==E&&!w[i])n++;return n;};
  auto M=[&](int c){return Ans{c,false,""};};(void)M;
  auto left=[&](int e,const char*y){return Ans{e,false,y};}; auto right=[&](int e,const char*y){return Ans{L+1-e,true,y};};
  auto noin=[&](int a,int b){for(int i=max(a,2);i<=min(b,L-1);i++)if(!w[i])return false;return true;}; // no interior 0 in steps a..b
  auto U3fails=[&](int e){return !w[e]&&noin(2,e-1)&&w[1];}; auto U3failsR=[&](int e){return !w[e]&&noin(e+1,L-1)&&w[L];};
  auto farTight=[&](int c){V r(1,0);for(int i=L;i>c;i--)r.push_back(w[i]);return shapes(r,L+1-s,x.leaf);};
  if(R==E){int Mm=L+1+e1-e2;int ds=2*s-Mm;
    if(ds<0){if(secondTry)abort();Ans a=text(mir(x),true);a.m=!a.m;return a;}
    int e0=0;for(int e=1;e<=L;e++)if((e&1)==E&&2*e<Mm)e0=e;int d0=2*e0-Mm;
    if(e0<=s-2){ bool u3=U3fails(e0),u5=noin(2,e0-1)&&farTight(e0)&&-d0-1<2;
      if(!u3&&!u5)return left(e0,"E1 e0");
      int k=Z(e0+1,L);
      if(!u3||-d0<=3-e2+k)return left(e0-2,"E2 e0-2");
      if(s>=e0+3)return left(e0+1,"E3 weak e0+1");
      return right(e0+4,"E4 right e0+4");}
    // central
    if(ds==0&&e2==1&&Z(s-2,L)==0){if(secondTry)abort();Ans a=text(mir(x),true);a.m=!a.m;return a;}
    if(!U3fails(s-3))return left(s-3,"E5 s-3");
    if(w[s-1])return left(s-2,"E6 weak s-2");
    if(!U3failsR(s+3))return right(s+3,"E7 right s+3");
    if(w[s+1])return right(s+2,"E8 weak right s+2");
    return left(s-5,"E9 s-5");}
  auto lam=[&](int c){int g=0;for(int i=1;i<=L;i++){int o=((i&1)!=E)||w[i]?1:0;g+=i<=c?-o:o;}return g;};
  int a=0;for(int e=1;e<=L;e++)if((e&1)==E&&lam(e)>=0)a=e; int p=lam(a);
  if(s>=a+2){bool u5=noin(2,a-1)&&farTight(a)&&p<2;if(U3fails(a)||u5)return left(a-2,"O2 a-2");return left(a,"O1 a");}
  int b=p<=2?a+2:a+4;
  if(s<=b-2||p==2){if(secondTry)abort();Ans q=text(mir(x),true);q.m=!q.m;return q;}
  bool U2f=p==1&&w[a]&&e1&&Z(1,a-2)==0;
  if(!U2f){if(!U3fails(a-2))return left(a-2,"O3 a-2");
    if(!w[a])return left(a-4,"O4 a-4");
    if(Z(a,L)<=3-p+e2)return left(a-1,"O5 weak a-1");
    return right(a+4,"O6 right a+4");}
  if(!U3failsR(a+4))return right(a+4,"O7 right a+4");
  if(!w[a+2])return right(a+6,"O8 right a+6");
  return right(a+3,"O9 weak right a+3");}
int main(int ac,char**av){int l0=atoi(av[1]),l1=atoi(av[2]);bool rnd=ac>4;long NR=rnd?atol(av[4]):0;long tot=0,bad=0;int worst=0;
  for(int L=l0;L<=l1;L++){vector<V> ws;set<V> S;mt19937_64 g(L);
    if(!rnd){for(int ep=0;ep<2;ep++){vector<int> pos;for(int i=2;i<L;i++)if((i&1)==ep)pos.push_back(i);
        for(long m=0;m<(1L<<pos.size());m++)for(int q=0;q<4;q++){V w(L+1,1);w[1]=q&1;w[L]=q>>1;for(size_t i=0;i<pos.size();i++)if(m>>i&1)w[pos[i]]=0;
          if((!w[1]&&!w[2])||(!w[L]&&!w[L-1]))continue; if(m==0&&ep)continue; ws.push_back(w);}}}
    else for(long r=0;r<NR;r++){int ep=g()&1;V w(L+1,1);w[1]=g()&1;w[L]=g()&1;
        // few 0s, many 0s, or 0s piled on one part
        int mode=g()%4;double p1=(g()%1000)/1000.0,p2=(g()%1000)/1000.0;int cutp=2+g()%(L-2);if(mode==0)p1=p2=1.5/L;if(mode==1){p1=1;p2=0.05;}
        for(int i=2;i<L;i++)if((i&1)==ep&&(g()%100000)/1e5<(i<cutp?p1:p2))w[i]=0;
        if(!w[1]&&!w[2])w[1]=1;if(!w[L]&&!w[L-1])w[L]=1;ws.push_back(w);}
    #pragma omp parallel
    {map<string,long> my;long t=0,b=0;int wo=0;
      #pragma omp for schedule(dynamic,64)
      for(size_t i=0;i<ws.size();i++)for(int s=1;s<=L;s++)for(int lf=0;lf<=(int)ws[i][s];lf++){C x{L,ws[i],s,(bool)lf};Ans a=text(x);C y=a.m?mir(x):x;t++;my[a.why]++;
          if(!usable(y,a.c)){b++;
            #pragma omp critical
            if(bad+b<6){string q;for(int j=1;j<=L;j++)q+=ws[i][j]?'1':'0';printf("BAD %s s=%d leaf=%d %s c=%d m=%d\n",q.c_str(),s,lf,a.why,a.c,a.m);}}
          int n1=nodes(y.w,1,a.c),n2=nodes(y.w,a.c+1,L);if(min(n1,n2)<=30)wo=max(wo,n1+n2);}
      #pragma omp critical
      {for(auto&p:my)tally[p.first]+=p.second;tot+=t;bad+=b;worst=max(worst,wo);}}
    }
  printf("letters %d to %d%s: pairs (word, node) %ld, named cut not usable %ld; largest tree with a piece under 31 nodes: %d nodes\n",l0,l1,rnd?" random":"",tot,bad,worst);
  for(auto&p:tally)printf("  %-22s %ld\n",p.first.c_str(),p.second);}
