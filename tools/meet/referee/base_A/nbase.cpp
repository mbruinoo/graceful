// Statement N (aprime_24dec.md section 8), base. The LAST step takes every place q, first step free; 0 1^k: exactly the even q.
// tab n0 n1 : all words of n <= 25 nodes from my exact tables, what is missing by search with the first step free.
// walk n0 n1: all words of n nodes, read backwards from the last step. Used: A' (Proved) for a piece or the whole, tables to 25 nodes, N for fewer nodes.
#include "walk.h"
static int MG=getenv("MG")?atoi(getenv("MG")):25; // endings of more than MG nodes are merged
static bool z1(const string&w){return w[0]=='0'&&w.size()>1&&w.find('0',1)==string::npos;} // 0 1^k
static string rv(string s){reverse(s.begin(),s.end());return s;}
// search with only the last step fixed: 1 met, 0 impossible, -1 limit
static int srch(const string&w,int q,int tries){Search s;s.init(w);int L=w.size();for(int t=0;t<tries;t++){s.clear();s.cut=false;s.rnd=t>0;s.left=t<50?1000:t<400?10000:100000;s.rng.seed(t);if(!s.put(L-1,q))return 0;if(s.go()){if(!s.check()||s.pl[L-1]!=q)abort();return 1;}if(!s.cut)return 0;}return -1;}
static bool anyTab(const Pc&x,int r){for(int p=0;p<x.S[0];p++)if((*x.t)[p]>>r&1)return true;return false;}
// x known, its last step on place r, first free
static bool nOK(const Pc&x,int r){if(r<0||r>=x.S[x.last])return false;if(x.n<18)return anyTab(x,r);return !z1(x.w)||r%2==0;}
// r: ending read backwards (first letter = last step of w). x: the rest (nullptr: unknown, at least 18 nodes, not 0 1^k)
static bool cutN(const Pc&r,const Pc*x,int T0,int T1,int q){int R[2]={T0-r.S[0],T1-r.S[1]};int zs=1-r.last,P=R[zs],U=r.S[r.last];if(!x&&R[0]+R[1]<18)return false;
  for(int d=0;d<min(P,U);d++){if(ok(r,q-R[0],d)&&(!x||nOK(*x,P-1-d)))return true;if(ok(r,q,U-1-d)&&(!x||nOK(*x,d)))return true;}return false;}
static bool direct(const string&w,int q){int A,B;sides(w,A,B);int n=A+B,G=((w.size()-1)&1)?B:A;if(n<18)return false;for(int p:{0,1,A-2,A-1})if(form(p,q,A,G,n)&&allowed(w,p,q))return true;return false;}
static bool full(const string&w,int q){if(direct(w,q))return true;int A,B;string b=rv(w);sides(b,A,B);for(size_t k=1;k<b.size();k++){Pc r=mk(b.substr(0,k)),x=mk(rv(b.substr(k)));if(cutN(r,&x,A,B,q))return true;}return false;}
static vector<string> all(int n){vector<string>W;string w;function<void(int)>g=[&](int r){if(!r){W.push_back(w);return;}int L=w.size();if(r>=2){w+='1';g(r-2);w.pop_back();}if(!(L>1&&w[L-1]=='0'&&w[L-2]=='0')){w+='0';g(r-1);w.pop_back();}};g(n);return W;}
int main(int c,char**v){string m=v[1];int n0=atoi(v[2]),n1=atoi(v[3]);load();ll TD=0,TO=0;
  for(int n=n0;n<=n1;n++){
    if(m=="tab"||m=="list"){auto W=all(n);ll d=0,fromS=0,imp=0,open=0,odd=0,oddmet=0;
      #pragma omp parallel for schedule(dynamic,8) reduction(+:d,fromS,imp,open,odd,oddmet)
      for(size_t i=0;i<W.size();i++){const string&w=W[i];int A,B;sides(w,A,B);int G=((w.size()-1)&1)?B:A;Pc x;if(m=="tab")x=mk(w);
        for(int q=0;q<G;q++){bool ex=z1(w)&&(q&1);bool t=m=="tab"?anyTab(x,q):full(w,q);if(ex){odd++;if(t)oddmet++;continue;}d++;if(t)continue;int r=srch(w,q,2000);if(r==1)fromS++;else{(r?open:imp)++;
          #pragma omp critical
          printf("  %s %s q=%d\n",r?"OPEN":"IMPOSSIBLE",w.c_str(),q);}}}
      printf("%s n=%d words=%zu pairs=%lld (by search %lld) impossible=%lld open=%lld | 0 1^k at odd q: %lld, met %lld\n",m.c_str(),n,W.size(),d,fromS,imp,open,odd,oddmet);TD+=d;TO+=open+imp;continue;}
    // words without a free bare step, one by one
    ll nf=0,se=0,op=0,st=0,lw=0;set<string>NF;for(auto a:EN)for(auto b:EN){int z=strlen(a)+strlen(b);if(n>=z&&(n-z)%2==0)NF.insert(string(a)+string((n-z)/2,'1')+b);}
    vector<pair<string,int>>J;for(auto&w:NF){int A,B;sides(w,A,B);int G=((w.size()-1)&1)?B:A;for(int q=0;q<G;q++)if(!(z1(w)&&q%2)){nf++;if(!full(w,q))J.push_back({w,q});}}
    struct K{int a,q;};vector<K>D;int mm=mu(n);for(int a=(n-1)/3;a<=n-(n-1)/3;a++)for(int q=0;q<a;q++)if(q<mm&&a-1-q<mm)D.push_back({a,q}); // the others: A' for the whole word
    #pragma omp parallel for schedule(dynamic,1) reduction(+:st,lw)
    for(size_t i=0;i<D.size();i++){int T0=D[i].a,T1=n-T0,q=D[i].q;vector<map<string,pair<Pc,bool>>>lay(n+1);
      auto add=[&](const string&w,bool ex){Pc x=mk(w);if(x.S[0]>T0||x.S[1]>T1)return;int r=n-x.n;if(r&&3*min(T0-x.S[0],T1-x.S[1])<r-1)return;string key=w;if(x.n>MG&&x.fr){key="#"+to_string(x.S[0])+","+to_string(x.last)+w.substr(w.size()-2);}auto it=lay[x.n].find(key);if(it==lay[x.n].end())lay[x.n].emplace(key,make_pair(x,ex));else if(it->second.first.w!=w)it->second.second=false;};
      auto left=[&](const string&b,bool ex){string w=rv(b);if(!no000(w)||NF.count(w))return;lw++;if(ex&&full(w,q))return;
        #pragma omp critical
        J.push_back({ex?w:"*"+w,q});};
      add("0",true);add("1",true);
      for(int s=1;s<=n;s++){for(auto&kv:lay[s]){const Pc&x=kv.second.first;bool ex=kv.second.second;st++;if(s==n){left(x.w,ex);continue;}
          if(cutN(x,nullptr,T0,T1,q)){int r=n-s;if(r%2){string y=string(r/2,'1')+"0";string b=x.w+y;int A,B;sides(b,A,B);if(A==T0&&B==T1&&no000(b)){bool o=false;for(size_t k=0;k<y.size()&&!o;k++){Pc x2=mk(x.w+y.substr(0,k)),rest=mk(rv(y.substr(k)));o=cutN(x2,&rest,T0,T1,q);}if(!o)left(b,ex);}}continue;}
          int L=x.w.size();add(x.w+'1',ex);if(!(L>1&&x.w[L-1]=='0'&&x.w[L-2]=='0'))add(x.w+'0',ex);}lay[s].clear();}}
    #pragma omp parallel for schedule(dynamic,1) reduction(+:se,op)
    for(size_t i=0;i<J.size();i++){int r=J[i].first[0]=='*'?-1:srch(J[i].first,J[i].second,2000);if(r==1)se++;else{op++;
      #pragma omp critical
      printf("  %s %s q=%d\n",r?"OPEN":"IMPOSSIBLE",J[i].first.c_str(),J[i].second);}}
    TO+=op;printf("walk n=%d classes walked=%zu states=%lld words out of the walk=%lld; nearly leafed pairs=%lld; by search=%lld open=%lld\n",n,D.size(),st,lw,nf,se,op);fflush(stdout);}
  printf("%s %d..%d done: open or impossible %lld, pairs listed %lld\n",m.c_str(),n0,n1,TO,TD);}
