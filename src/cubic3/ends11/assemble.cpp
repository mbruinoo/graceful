// ./assemble ALPHA WORDS MINLET MAXLET SEED : build a whole labelling of random long words from blocks (tool 1),
// cuts (tool 2) and small direct pieces, then test it on the whole tree from the definition.  Uses no walk tables.
#include "block.h"
typedef vector<vector<int>> Lab;                 // numbers, letter by letter (spine node first)
static long nblock=0,ncut=0,ndir=0;
static bool chop(const string&w,const vector<int>&f,Lab&L){int o=0;L.clear();for(char c:w){int m=WT[lid(c)];L.emplace_back(f.begin()+o,f.begin()+o+m);o+=m;}return true;}
static bool direct(const string&w,int p,int q,Lab&out){static map<tuple<string,int,int>,pair<bool,Lab>>memo;auto k=make_tuple(w,p,q);auto it=memo.find(k);if(it!=memo.end()){out=it->second.second;return it->second.first;}
  Tree t(w,false);bool ok=false;Lab L;if(w.size()>=1){int A=t.N[t.col[t.first]],B=t.N[t.col[t.last]];if(p<A&&q<B&&!(t.col[t.first]==t.col[t.last]&&p==q&&t.first!=t.last)){Search s(t);for(int r=0;r<60&&!ok;r++){int z=s.run(p,B-1-q,20000,1,r);if(z==1){ok=true;chop(w,s.f,L);}if(z==0)break;}}}
  memo[k]={ok,L};out=L;return ok;}
// middle w with ends on (a,b): blocks of 1..3 letter pairs down to a small middle
static bool walk(const string&w,int a,int b,Lab&out){static map<tuple<string,int,int>,pair<bool,Lab>>memo;auto k=make_tuple(w,a,b);auto it=memo.find(k);if(it!=memo.end()){out=it->second.second;return it->second.first;}
  int n=w.size();bool ok=false;Lab res;
  if(n<=7&&direct(w,a,b,res)){ok=true;ndir++;}
  for(int L=1;L<=3&&!ok&&2*L<n;L++){string x=w.substr(0,L),y=w.substr(n-L),m=w.substr(L,n-2*L);int pi=(n-1)&1;Block B(x,y,pi);
    for(int c=0;c<=5&&!ok;c++)for(int d=0;d<=5&&!ok;d++){if(min(c,d)==0&&max(c,d)<5)continue;if(pi==0&&c==d&&m.size()>1)continue;
      for(int side=0;side<2&&!ok;side++){vector<int>f;if(B.solve(a,b,c+(side==0),d+(side==1),3000,3,&f)!=1)continue;Lab in;if(!walk(m,c,d,in))continue;
        Tree mt(m,false);int o=0;for(int i=0;i<(int)m.size();i++)for(auto&z:in[i]){z+=B.t.N[mt.col[o]^(L&1)];o++;}
        Lab bl;chop(x+y,f,bl);res.assign(bl.begin(),bl.begin()+L);res.insert(res.end(),in.begin(),in.end());res.insert(res.end(),bl.begin()+L,bl.end());ok=true;nblock++;}}}
  memo[k]={ok,res};out=res;return ok;}
// ends (p,q) with min(p,q)<=4, any q
static bool build(const string&w,int p,int q,Lab&out){
  if(p>q){string r(w.rbegin(),w.rend());Lab L;if(!build(r,q,p,L))return false;reverse(L.begin(),L.end());out=L;return true;}
  Tree t(w,false);if(t.n<22)return direct(w,p,q,out);
  int pi=(w.size()-1)&1;
  if(q<=9&&!(p==4&&q==8&&pi==0))return walk(w,p,q,out);
  for(int m=1;m<=4&&m<(int)w.size();m++){string x=w.substr(0,m),y=w.substr(m);Tree tx(x,false);int g=tx.N[pi];if(g>q)continue;int Q=q-g;
    for(int d=0;d<=9;d++){bool same=(m&1)==pi;if(same&&d==Q)continue;if(min(d,Q)==0&&max(d,Q)<5)continue;if(min(d,Q)>4)continue;if(d>4&&Q>9)continue;
      int top=tx.N[tx.col[tx.last]];if(d>=top||p>=tx.N[tx.col[tx.first]])continue;Lab a,b;if(!direct(x,p,top-1-d,a))continue;if(!build(y,d,Q,b))continue;
      Tree ty(y,false);int o=0;for(auto&v:b)for(auto&z:v){z+=tx.N[ty.col[o]^(m&1)];o++;}out=a;out.insert(out.end(),b.begin(),b.end());ncut++;return true;}}
  return direct(w,p,q,out);}
static bool check(const string&w,const Tree&t,int p,int q){Lab L;if(!build(w,p,q,L))return false;vector<int>f;for(auto&x:L)f.insert(f.end(),x.begin(),x.end());return (int)f.size()==t.n&&valid(t,f)&&f[0]==p&&f[t.n-WT[lid(w.back())]]==q;}
// ./assemble ALPHA all NLO NHI PARTS PART : every word with NLO..NHI nodes, every p<=4 and every q>=10
int basemode(char**v){string al=v[1];int lo=atoi(v[3]),hi=atoi(v[4]),P=atoi(v[5]),K=atoi(v[6]);
  vector<string>W;function<void(string,int)>go=[&](string w,int n){if(n>=lo)W.push_back(w);for(char ch:al){int m=n+WT[lid(ch)];if(m<=hi)go(w+ch,m);}};go("",0);
  long good=0,bad=0,words=0;time_t t0=time(0);
  bool only48=string(v[2])=="all48";for(size_t i=K;i<W.size();i+=P){const string&w=W[i];Tree t(w,false);words++;int A=t.N[t.col[t.first]],B=t.N[t.col[t.last]];
    if(only48){if(((w.size()-1)&1)==0&&A>4&&B>8){if(check(w,t,4,8))good++;else{bad++;printf("MISS %s p=4 q=8 n=%d\n",w.c_str(),t.n);}}continue;}
    for(int p=0;p<5&&p<A;p++)for(int q=10;q<B;q++){if(check(w,t,p,q))good++;else{bad++;printf("MISS %s p=%d q=%d n=%d\n",w.c_str(),p,q,t.n);fflush(stdout);}}}
  printf("base %s nodes %d..%d part %d/%d: %zu words in all, %ld here, %ld built and checked, %ld missed, %lds\n",al.c_str(),lo,hi,K,P,W.size(),words,good,bad,(long)(time(0)-t0));return 0;}
int main(int c,char**v){string al=v[1];if(string(v[2]).substr(0,3)=="all")return basemode(v);int W=atoi(v[2]),lo=atoi(v[3]),hi=atoi(v[4]);mt19937 r(atoi(v[5]));long good=0,bad=0,maxn=0,totn=0,big=0;time_t t0=time(0);
  for(int it=0;it<W;it++){int m=lo+r()%(hi-lo+1);string w;for(int i=0;i<m;i++)w+=al[r()%al.size()];Tree t(w,false);if(t.n<22){it--;continue;}
    int A=t.N[t.col[t.first]],B=t.N[t.col[t.last]];int p,q;do{p=r()%5;q=(it%3==0)?r()%10:(it%3==1)?r()%B:B-1-r()%5;if(p>=A||q>=B)continue;break;}while(1);
    if(r()&1){if(p<B&&q<A)swap(p,q);}
    if((min(p,q)==0&&max(p,q)<5)||(t.col[t.first]==t.col[t.last]&&p==q)){it--;continue;}
    Lab L;bool ok=build(w,p,q,L);if(ok){vector<int>f;for(auto&x:L)f.insert(f.end(),x.begin(),x.end());int lo_i=t.n-WT[lid(w.back())];ok=(int)f.size()==t.n&&valid(t,f)&&f[0]==p&&f[lo_i]==q;}
    if(ok){good++;maxn=max<long>(maxn,t.n);totn+=t.n;if(q>9&&p>9)big++;}else{bad++;printf("BAD %s p=%d q=%d n=%d\n",w.c_str(),p,q,t.n);fflush(stdout);if(bad>10)break;}}
  printf("assemble %s seed %s: %ld right, %ld wrong; mean %ld nodes, largest %ld; blocks %ld cuts %ld direct %ld; %lds\n",al.c_str(),v[5],good,bad,good?totn/good:0,maxn,nblock,ncut,ndir,(long)(time(0)-t0));}
