// referee's own program: path blocks by search, six-leg spiders assembled and checked from the definition
#include <bits/stdc++.h>
using namespace std;
static mt19937 rng(12345);
struct PS{int n,sz[2];vector<int>path;vector<char>used[2],sum;long nodes,lim;bool rnd;
 int freec(int col,int p){int f=0;for(int r=0;r<sz[col^1];r++)if(!used[col^1][r]&&!sum[p+r])f++;return f;}
 bool can(int s,int col,int p){ // is sum s still formable
  int o=col^1; if(s-p>=0&&s-p<sz[o]&&!used[o][s-p])return true;
  for(int r=0;r<sz[0];r++){int t=s-r;if(!used[0][r]&&t>=0&&t<sz[1]&&!used[1][t])return true;} return false;}
 bool go(int i,int col,int p){ if(i==n)return true; if(++nodes>lim)return false;
  int o=col^1; int lo=0,hi=n-2; while(sum[lo])lo++; while(sum[hi])hi--;
  if(!can(lo,col,p)||!can(hi,col,p))return false;
  vector<pair<double,int>>c;
  for(int r=0;r<sz[o];r++)if(!used[o][r]&&!sum[p+r]){double key=min(p+r-lo,hi-p-r)+freec(o,r)*0.1; if(rnd)key+=(rng()%1000)/400.0; c.push_back({key,r});}
  sort(c.begin(),c.end());
  for(auto&x:c){int r=x.second;used[o][r]=1;sum[p+r]=1;path.push_back(r);
   if(go(i+1,o,r))return true; path.pop_back();used[o][r]=0;sum[p+r]=0; if(nodes>lim)return false;}
  return false;}
};
// path of n nodes, end node on place s; result: places from that end
static map<pair<int,int>,vector<int>>memo;
vector<int> solve(int n,int s){
 auto key=make_pair(n,s); auto it=memo.find(key); if(it!=memo.end())return it->second;
 vector<int>res;
 for(int t=0;t<300;t++){PS P;P.n=n;P.sz[0]=(n+1)/2;P.sz[1]=n/2; if(s<0||s>=P.sz[0])break;
  P.used[0].assign(P.sz[0],0);P.used[1].assign(P.sz[1]+1,0);P.sum.assign(n+1,0);P.nodes=0;
  P.lim= n<=18?2000000000L:200000; P.rnd=t>0; P.used[0][s]=1;P.path={s};
  if(P.go(1,0,s)){res=P.path;break;} if(n<=18)break;}
 if(res.empty()&&n>18&&!(n%4==1&&4*s==n-1))fprintf(stderr,"gave up n=%d s=%d\n",n,s); return memo[key]=res;}
struct Edge{int u,v;};
// label one triple by the rule. returns 0 ok, else code. places[leg][j], centre place
int rule(int a,int b,int c,int choice,vector<int>L[3],int&cen){
 int al=a/2,be=b/2,bp=(b+1)/2,ga=(c+1)/2,hc=c/2;
 int Q=al+be+choice-ga,k=ga-choice,p=2*k,q=2*Q;
 if(Q<1||k<1||q>=b||p>=c)return 1;
 int w=(a+1)/2-1,x=bp+ga-1-al-k,eb=bp-1-al,y=ga+2*Q-1-al-be,ec=y-Q;
 L[0].assign(a+1,-1);L[1].assign(b+1,-1);L[2].assign(c+1,-1);
 int off[2]={0,0}; // colour0 (even j, centre), colour1 (odd j)
 auto block=[&](int leg,int from,int len,int s)->bool{ vector<int>r=solve(len,s); if(r.empty())return false;
   int cnt[2]={0,0}; for(int i=0;i<len;i++){int j=from+i,col=j&1;L[leg][j]=off[col]+r[i];cnt[col]++;}
   off[0]+=cnt[0];off[1]+=cnt[1];return true;};
 if(!block(2,1,p,y))return 2;
 if(!block(1,1,q,x))return 3;
 if(!block(2,p+1,c-p,ec))return 4;
 if(!block(1,q+1,b-q,eb))return 5;
 if(!block(0,1,a,w))return 6;
 cen=off[0];off[0]++;
 return 0;}
// check places of a spider from the definition; also inside-out so centre -> 0; fills labels
bool check(vector<vector<int>>&legs,vector<vector<int>>&P,int cen,vector<vector<int>>&lab,int&clab){
 int n=1,C[2]={1,0};for(auto&l:legs){}
 for(size_t i=0;i<P.size();i++){int len=P[i].size()-1;n+=len;C[0]+=len/2;C[1]+=(len+1)/2;}
 lab=P; vector<char>seen(n,0),diff(n,0);
 auto f=[&](int col,int place){int q=C[col]-1-place; return col==0?q:n-1-q;};
 clab=f(0,cen); if(clab<0||clab>=n)return false; seen[clab]=1;
 for(size_t i=0;i<P.size();i++){int prev=clab;for(int j=1;j<(int)P[i].size();j++){int v=f(j&1,P[i][j]);if(v<0||v>=n||seen[v])return false;seen[v]=1;lab[i][j]=v;
   int d=abs(v-prev);if(d<1||d>=n||diff[d])return false;diff[d]=1;prev=v;
   int col=j&1; if(col==0? v>=C[0] : v<C[0])return false; }}
 return true;}
int triple(int a,int b,int c,vector<vector<int>>&lab,int&clab,int&used){
 vector<int>L[3];int cen;int ga=(c+1)/2;
 int al=a/2,bp=(b+1)/2,be=b/2; int s=bp-1-al; int Q=al+be+1-ga; int choice=(s>=1&&b-2*Q==4*s+1)?2:1; used=choice;
 int r=rule(a,b,c,choice,L,cen); if(r)return r;
 vector<vector<int>>P={L[0],L[1],L[2]},legs; if(!check(legs,P,cen,lab,clab))return 9;
 return 0;}
// HKR glue of alpha labelling (centre 0) and graceful H (centre 0): from the definition
bool glue(vector<vector<int>>&A,int ca,vector<vector<int>>&B,int cb){
 int m1=0,m2=0;for(auto&l:A)m1+=l.size()-1;for(auto&l:B)m2+=l.size()-1;
 int C0=1;for(auto&l:A)C0+=(l.size()-1)/2; int lam=C0-1;
 // inside-out on A so that the centre is on lam
 auto g=[&](int v){int w= v<=lam? lam-v : m1+lam+1-v; return w<=lam? w: w+m2;};
 int n=m1+m2+1; vector<char>seen(n,0),diff(n,0);
 int cen=g(ca); if(cen!=cb+lam||cen>=n)return false; seen[cen]=1;
 auto add=[&](vector<vector<int>>&T,function<int(int)>h){for(auto&l:T){int prev=cen;for(size_t j=1;j<l.size();j++){int v=h(l[j]);if(v<0||v>=n||seen[v])return false;seen[v]=1;int d=abs(v-prev);if(!d||diff[d])return false;diff[d]=1;prev=v;}}return true;};
 return add(A,g)&&add(B,[&](int v){return v+lam;});}
int main(int argc,char**argv){
 string mode=argv[1];
 if(mode=="paths"){ // exhaustive end places
   for(int n=1;n<=atoi(argv[2]);n++){int bad=0,exc=0;for(int s=0;s<=(n-1)/2;s++){vector<int>r=solve(n,s);bool e=(n%4==1&&n>1&&s==(n-1)/4);
      if(r.empty()){exc++;if(!e)bad++;}else{if(e)bad++; if(r.front()+r.back()!=(n-1)/2)bad++;}}
     for(int s=(n-1)/2+1;s<(n+1)/2;s++)if(!solve(n,s).empty())bad++;
     printf("n=%d excluded=%d mismatch=%d\n",n,exc,bad);} return 0;}
 if(mode=="lemma"){int A=atoi(argv[2]);long tot=0,ok=0,c2=0,fail=0,ex=0;int mx=0;
   for(int a=1;a<=A;a++)for(int b=a+1;b<=2*a;b++)for(int c=b+6;c<=2*a-5;c++){tot++;vector<vector<int>>lab;int cl,u;int r=triple(a,b,c,lab,cl,u);
     if(!r&&cl==0){ok++;if(u==2){c2++; if(b-2*(a/2+b/2+1-(c+1)/2)<=18){vector<int>L[3];int cen; if(rule(a,b,c,1,L,cen)==5)ex++;}}mx=max(mx,a+b+c+1);}else{fail++;if(fail<10)printf("FAIL %d %d %d code %d\n",a,b,c,r);}}
   printf("triples=%ld ok=%ld choice2=%ld (choice1 shown unsolvable at E_b, exhaustive for E_b<=18: %ld) fail=%ld maxnodes=%d\n",tot,ok,c2,ex,fail,mx);return 0;}
 if(mode=="outside"){ // controls: just outside the range
   const char*nm[]={"c=b+5","c=b+4","c=2a-4","c=2a-3","b=a"};
   for(int t=0;t<5;t++){int tot=0,fail=0;for(int a=8;a<=30;a++)for(int b=a;b<=2*a;b++)for(int c=b;c<=2*a+2;c++){
      bool s= t==0?(c==b+5&&b>a&&c<=2*a-5): t==1?(c==b+4&&b>a&&c<=2*a-5): t==2?(c==2*a-4&&b>a&&c>=b+6): t==3?(c==2*a-3&&b>a&&c>=b+6):(b==a&&c>=b+6&&c<=2*a-5);
      if(!s)continue;tot++;vector<vector<int>>lab;int cl,u;if(triple(a,b,c,lab,cl,u))fail++;}
     printf("control %s: %d triples, rule fails on %d\n",nm[t],tot,fail);} return 0;}
 if(mode=="H"){ // every three-leg spider with legs <= M: graceful, centre 0, by search; glued to S(12,13,19)
   int M=atoi(argv[2]);vector<vector<int>>L1;int c1,u;triple(12,13,19,L1,c1,u);int cnt=0,fail=0,glued=0;
   for(int a=1;a<=M;a++)for(int b=a;b<=M;b++)for(int c=b;c<=M;c++){int n=a+b+c+1;int len[3]={a,b,c};vector<vector<int>>H={vector<int>(a+1,0),vector<int>(b+1,0),vector<int>(c+1,0)};
     bool found=false;
     for(int t=0;t<400&&!found;t++){vector<char>us(n,0),d(n,0);us[0]=1;long nodes=0;
       function<bool(int,int)>go=[&](int l,int j)->bool{if(l==3)return true; if(++nodes>200000)return false;
         int prev=j==1?0:H[l][j-1];vector<pair<int,int>>cs;for(int v=1;v<n;v++)if(!us[v]&&!d[abs(v-prev)])cs.push_back({-abs(v-prev)*3+(t?(int)(rng()%(t%7*4+2)):0),v});
         sort(cs.begin(),cs.end());for(auto&x:cs){int v=x.second;us[v]=1;d[abs(v-prev)]=1;H[l][j]=v;if(j<len[l]?go(l,j+1):go(l+1,1))return true;us[v]=0;d[abs(v-prev)]=0;if(nodes>200000)return false;}return false;};
       found=go(0,1);}
     cnt++; if(!found){fail++;printf("no H %d %d %d\n",a,b,c);} else if(glue(L1,c1,H,0))glued++;}
   printf("three-leg H: %d, centre-0 graceful found for all but %d; glued and checked %d\n",cnt,fail,glued);return 0;}
 if(mode=="six"){int N=atoi(argv[2]),A=atoi(argv[3]);vector<array<int,3>>T;for(int a=12;a<=A;a++)for(int b=a+1;b<=2*a;b++)for(int c=b+6;c<=2*a-5;c++)T.push_back({a,b,c});
   int ok=0,fail=0,mx=0,ctl=0;mt19937 g(7);for(int i=0;i<N;i++){auto s=T[g()%T.size()],t=T[g()%T.size()];if(i==0)s=t={12,13,19};
     vector<vector<int>>L1,L2;int c1,c2,u;int r1=triple(s[0],s[1],s[2],L1,c1,u),r2=triple(t[0],t[1],t[2],L2,c2,u);
     if(!r1&&!r2&&glue(L1,c1,L2,c2)){ok++;int n=1;for(int v:s)n+=v;for(int v:t)n+=v;mx=max(mx,n);
       auto B=L2; swap(B[0][1],B[1][1]); if(!glue(L1,c1,B,c2))ctl++;}else fail++;}
   printf("six-leg spiders: ok=%d fail=%d maxnodes=%d; controls (two labels swapped) rejected %d\n",ok,fail,mx,ctl);return 0;}
}
