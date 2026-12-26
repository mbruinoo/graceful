// pairs.cpp: exact tables of (place of first spine node, place of last spine node) over all alpha-labellings,
// for every lobster word over 0,1,2,3 with n <= N nodes. Joins first (Kotzig's rule), then a complete search per missing demand.
// usage: pairs N [maxletter=3] [budget=3000000] [outfile] [no000=0: 1 leaves out words with three bare spine nodes in a row]
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "solve.h"
struct Tab{vector<U> w; unordered_map<U,int> id; vector<vector<u32>> s;}; // rows p -> mask q
static Tab T[40];
static int nodesOf(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
static U code(const string&w){U c=1;for(char x:w)c=c*4+(x-'0');return c;}
static string str(U c){string s;while(c>1){s+=char('0'+(c&3));c>>=2;}reverse(s.begin(),s.end());return s;}
static bool no000=false;
static void gen(int n,int mx,string&w,vector<U>&out){if(!n){out.push_back(code(w));return;}for(int l=0;l<=mx&&l+1<=n;l++){if(no000&&!l&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')continue;w+=char('0'+l);gen(n-1-l,mx,w,out);w.pop_back();}}
int main(int c,char**v){int N=atoi(v[1]),mx=c>2?atoi(v[2]):3;U budget=c>3?atoll(v[3]):3000000;FILE*f=c>4?fopen(v[4],"w"):0;no000=c>5&&atoi(v[5]);
 for(int n=1;n<=N;n++){Tab&t=T[n];string e;gen(n,mx,e,t.w);int K=t.w.size();t.id.reserve(K*2);for(int i=0;i<K;i++)t.id[t.w[i]]=i;t.s.resize(K);
  atomic<int> nx(0);atomic<long> dem(0),joined(0),found(0),imp(0),excl(0),open(0),noalpha(0);mutex mu;auto t0=chrono::steady_clock::now();
  auto work=[&](int th){mt19937 rng(th*7919+n);for(;;){int i=nx++;if(i>=K)return;string w=str(t.w[i]),r(w.rbegin(),w.rend());if(r<w)continue;
    Tree g(w);int L=w.size(),sf=0,sl=g.side[g.sp[L-1]];int A=g.sz[sf],B=g.sz[sl];vector<u32> S(A,0);
    if(L==1){for(int p=0;p<A;p++){Demand d;d.add(g.sp[0],p);if(solve(g,d,rng,budget)==1)S[p]|=1u<<p;}}
    else{int m=0;for(int k=1;k<L;k++){m+=w[k-1]-'0'+1;const vector<u32>&X=T[m].s[T[m].id[code(w.substr(0,k))]],&Y=T[n-m].s[T[n-m].id[code(w.substr(k))]];
        Tree gx(w.substr(0,k));int P=gx.sz[(k-1)&1],Gx=gx.sz[sl];for(int p=0;p<(int)X.size();p++)for(u32 a=X[p];a;a&=a-1){int d=P-1-__builtin_ctz(a);if(d<(int)Y.size())S[p]|=Y[d]<<Gx;}}
     auto close=[&]{for(int p=0;p<A;p++)for(int q=0;q<B;q++)if(S[p]>>q&1)S[A-1-p]|=1u<<(B-1-q);if(r==w)for(int p=0;p<A;p++)for(int q=0;q<B;q++)if(S[p]>>q&1)S[q]|=1u<<p;};close();close();
     for(int p=0;p<A;p++)for(int q=0;q<B;q++){if(sf==sl&&p==q)continue;dem++;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);if(S[p]>>q&1){joined++;if(!g.allowed(d)){fprintf(stderr,"CONTRADICTION %s %d %d\n",w.c_str(),p,q);}continue;}
       if(!g.allowed(d)){excl++;continue;}int z=solve(g,d,rng,budget);if(z==1){found++;/*allowed tested above*/S[p]|=1u<<q;close();close();}else if(z==0){imp++;if(f){lock_guard<mutex>l(mu);fprintf(f,"I %d %s %d %d\n",n,w.c_str(),p,q);}}
       else{open++;if(f){lock_guard<mutex>l(mu);fprintf(f,"O %d %s %d %d\n",n,w.c_str(),p,q);}}}
     bool any=0;for(u32 x:S)any|=x!=0;if(!any){noalpha++;if(f){lock_guard<mutex>l(mu);fprintf(f,"N %d %s\n",n,w.c_str());}}}
    // far end and near end sets
    if(f&&L>1){u32 q=0;U pp=0;for(int p=0;p<A;p++){q|=S[p];if(S[p])pp|=1ull<<p;}int l=B-__builtin_popcount(q),l2=A-__builtin_popcountll(pp);if(l||l2){lock_guard<mutex>lk(mu);fprintf(f,"E %d %s A=%d:%llx B=%d:%x\n",n,w.c_str(),A,(U)pp,B,q);}}
    vector<u32> R(B,0);for(int p=0;p<A;p++)for(int q=0;q<B;q++)if(S[p]>>q&1)R[q]|=1u<<p;int j=t.id[code(r)];if(j!=i)t.s[j]=R;t.s[i]=S;}};
  vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work,k);for(auto&x:h)x.join();
  printf("n=%d words=%d demands=%ld joined=%ld excluded=%ld searched_yes=%ld impossible=%ld open=%ld noalpha=%ld  %.1fs\n",n,K,(long)dem,(long)joined,(long)excl,(long)found,(long)imp,(long)open,(long)noalpha,chrono::duration<double>(chrono::steady_clock::now()-t0).count());fflush(stdout);if(f)fflush(f);
  if(getenv("DUMP")){FILE*g=fopen((string(getenv("DUMP"))+to_string(n)).c_str(),"wb");for(int i=0;i<K;i++){int A=t.s[i].size();fwrite(&t.w[i],8,1,g);fwrite(&A,4,1,g);fwrite(t.s[i].data(),4,A,g);}fclose(g);}}
}
