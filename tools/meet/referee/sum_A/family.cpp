// Words 1^a 0 1^b (a,b >= 0): exact pairs (first on p, last on q). Small words by complete search, larger ones by joining
// smaller ones at any depth (both ways up). Then: is (p=1, q=a+1), and every q >= lambda, reached? Rebuild and test labellings.
#include "word.h"
typedef bitset<128> B;struct W{string w;int n,S[2],T;vector<B> m;};
map<string,W> M;static const int BASE=20;
static bool get(const string&w,int p,int q){return M[w].m[p][q];}
// labelling: place of each spine node and of its leaf (-1 if none)
typedef vector<pair<int,int>> Lab;
static bool build(const string&w,int p,int q,Lab&o){W&x=M[w];if(!x.m[p][q])return false;int L=w.size();
  if(L==1){o={{0,w[0]=='1'?0:-1}};return true;}
  if(x.n<=BASE){Search s;s.init(w);if(s.solve(L,p,q,1e9)!=1)abort();o.assign(L,{0,-1});int id=L;for(int i=0;i<L;i++){o[i].first=s.pl[i];if(w[i]=='1')o[i].second=s.pl[id++];}return true;}
  for(int turn=0;turn<2;turn++){int P=turn?x.S[0]-1-p:p,Q=turn?x.T-1-q:q;
    for(int c=0;c<L-1;c++){W&a=M[w.substr(0,c+1)],&b=M[w.substr(c+1)];int ls=(L-1)&1,e=Q-a.S[ls];if(P>=a.S[0]||e<0||e>=b.T)continue;
      for(int d=0;d<min(a.T,b.S[0]);d++)if(a.m[P][a.T-1-d]&&b.m[d][e]){Lab l,r;build(a.w,P,a.T-1-d,l);build(b.w,d,e,r);o=l;
        for(int i=0;i<(int)r.size();i++){int s=(c+1+i)&1;o.push_back({r[i].first+a.S[s],r[i].second<0?-1:r[i].second+a.S[1-s]});}
        if(turn)for(int i=0;i<L;i++){int s=i&1;o[i].first=x.S[s]-1-o[i].first;if(o[i].second>=0)o[i].second=x.S[1-s]-1-o[i].second;}return true;}}}
  abort();}
static bool good(const string&w,const Lab&o){int A,Bb;sides(w,A,Bb);int S[2]={A,Bb},n=A+Bb;set<int>u;set<pair<int,int>>P;for(int i=0;i<(int)w.size();i++){int s=i&1;if(o[i].first<0||o[i].first>=S[s]||!P.insert({s,o[i].first}).second)return false;if(i)u.insert(o[i].first+o[i-1].first);
   if(w[i]=='1'){if(o[i].second<0||o[i].second>=S[1-s]||!P.insert({1-s,o[i].second}).second)return false;u.insert(o[i].first+o[i].second);}}
   return (int)P.size()==n&&(int)u.size()==n-1&&*u.begin()==0&&*u.rbegin()==n-2;}
int main(int c,char**v){int N=atoi(v[1]);vector<vector<string>> by(N+1);
  for(int a=0;a<=N/2;a++){if(a&&2*a<=N)by[2*a].push_back(string(a,'1'));for(int b=0;2*(a+b)+1<=N;b++)by[2*(a+b)+1].push_back(string(a,'1')+"0"+string(b,'1'));}
  for(int m=0;m+2<=N;m++)if(2*m+2<=N)by[2*m+2].push_back("00"+string(m,'1'));
  for(auto&k:by)for(auto&w:k)M[w].w=w;
  for(int n=1;n<=N;n++){
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t i=0;i<by[n].size();i++){const string&w=by[n][i];W&x=M.find(w)->second;x.n=n;sides(w,x.S[0],x.S[1]);int L=w.size();x.T=x.S[(L-1)&1];x.m.assign(x.S[0],B());
      if(n<=BASE){if(n==1){x.m[0][0]=1;continue;}Search s;s.init(w);for(int p=0;p<x.S[0];p++)for(int q=0;q<x.T;q++)if(L>1?s.solve(L,p,q,1e9)==1:(p==q&&(p==0||p==x.T-1)))x.m[p][q]=1;continue;}
      for(int cc=0;cc<L-1;cc++){W&a=M.find(w.substr(0,cc+1))->second,&b=M.find(w.substr(cc+1))->second;int g=a.S[(L-1)&1];
        for(int p=0;p<a.S[0];p++)for(int d=0;d<min(a.T,b.S[0]);d++)if(a.m[p][a.T-1-d])x.m[p]|=b.m[d]<<g;}
      auto m=x.m;for(int p=0;p<x.S[0];p++)for(int q=0;q<x.T;q++)if(m[p][q])x.m[x.S[0]-1-p][x.T-1-q]=1;}}
  ll tot=0,miss=0,exm=0,sp=0,spm=0,built=0,bad=0;string f;
  for(int n=83;n<=N;n++)for(auto&w:by[n]){W&x=M[w];int L=w.size();for(int p=0;p<2;p++)for(int q=lam(n);q<x.T;q++){bool al=allowed(w,p,q),g=get(w,p,q);if(!al){if(g)exm++;continue;}tot++;if(!g){miss++;f=w+" "+to_string(p)+" "+to_string(q);}}
    size_t a=w.find('0');if(a!=string::npos&&a>0&&a+1<w.size()){int b=L-1-a,q=a+1;if(b%2==0&&q>=lam(n)&&q<x.T){sp++;if(!get(w,1,q))spm++;else{Lab o;build(w,1,q,o);built++;if(!good(w,o)||o[0].first!=1||o[L-1].first!=q)bad++;}}}}
  printf("words 1^a 0 1^b and 1^k, 83 to %d nodes: allowed demands %lld, not reached %lld (%s), excluded but reached %lld\n",N,tot,miss,f.c_str(),exm);
  printf("special demand p=1 q=a+1, b even: %lld, not reached %lld, built %lld, wrong %lld\n",sp,spm,built,bad);
  // threshold lambda-1 for the families used in the repair, 24 nodes on
  {ll t=0,ms=0;auto ask=[&](const string&w,int pm){W&x=M[w];for(int p=0;p<=pm;p++)for(int q=lam(x.n)-1;q<x.T;q++)if(allowed(w,p,q)){t++;if(!get(w,p,q)){ms++;printf("  missing %s %d %d\n",w.c_str(),p,q);}}};
   for(int k=12;2*k+3<=N;k++){string o(k,'1');ask(o,2);ask("0"+o,1);if(k>10)ask("00"+o,1);ask("10"+o,1);ask(o+"01",2);}
   ask("00"+string(11,'1'),1);ask("10"+string(11,'1'),1);ask(string(11,'1')+"01",2);
   printf("lambda-1 for 1^k, 0 1^k, 0 0 1^k, 1 0 1^k, 1^k 0 1 (24 to %d nodes): %lld demands, missing %lld\n",N,t,ms);}
  if(c>2){string w=v[2];Lab o;int p=atoi(v[3]),q=atoi(v[4]);build(w,p,q,o);printf("%s p=%d q=%d ok=%d:",w.c_str(),p,q,good(w,o));for(auto&t:o)printf(" %d%s",t.first,t.second<0?"":("/"+to_string(t.second)).c_str());puts("");}}
