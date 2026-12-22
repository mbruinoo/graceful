// trees: whole trees for the three consequences, each tested from the definition (graceful() in ref.h: every label once, tree, all differences).
//  four            every tree of Corollary 2 with four arms of exactly 10 spine nodes, hub with 0, 1, 2 leaves
//  five            every tree of the five-arm statement with arms of 14..17 spine nodes
//  grow            every first step of Corollary 3 from every half-comb on 2 or 3 nodes, arm of 8N and 8N+1 nodes, every node, both kinds of arm
//  six             six EQUAL arms 0202..0 (odd spine, every even node with 2 leaves), hub starting at depth 0: the write-up says the method stops here
//  slot seed seconds   Theorem 1 at every slot of random words of 40..300 letters
//  rnd MODE seed seconds size    random: MODE 4, 5 (as stated), k (the general condition, 2..7 arms), g (grown, several steps)
#include "ref.h"
#include <omp.h>
unordered_map<string,Ring> RT;int RE;map<pair<string,int>,Line> EX;
typedef vector<pair<int,int>> Ed;
struct A2{string w;int n,o,c;shared_ptr<Arm>A;A2(){}A2(const string&w_):w(w_){A=make_shared<Arm>(w);A->extra=&EX;n=A->T.back().n;o=A->T.back().l[0];c=n-o;}
 const Line*line(int s){return A->line(A->T.size()-1,s);}};
struct Hub{V S[2];int n=0;Ed E;}; // two lists, outermost first
long misses=0; // slots off the middle, arm of >=11 nodes, where no line was found: must stay 0
void app(V&a,const V&b,int off){for(int u:b)a.push_back(u+off);}
bool start(Hub&H,A2&a,int s){const Line*L=a.line(s);if(!L){if(a.n>=11&&2*s!=a.o-1&&s>=0&&s<a.o)misses++;return false;}H.S[0].clear();H.S[1].clear();app(H.S[0],L->a[0],0);app(H.S[1],L->a[1],0);H.n=a.n;H.E.clear();wedges(a.w,0,-1,H.E);return true;}
bool hang(Hub&H,int v,int side,int d,A2&a){if(d>a.o-1)return false;const Line*L=a.line(d);if(!L){if(a.n>=11&&2*d!=a.o-1)misses++;return false;}app(H.S[1-side],L->a[0],H.n);app(H.S[side],L->a[1],H.n);wedges(a.w,H.n,v,H.E);H.n+=a.n;return true;}
bool last(Hub&H,int v,int side,int d,A2&a,vector<int>&ord){int m=a.n;const Line*L=nullptr;bool mir=false;if(d<a.o)L=a.line(d);if(!L&&m-1-d>=0&&m-1-d<a.o){L=a.line(m-1-d);mir=true;}if(!L)return false;
 ord.clear();for(int u:H.S[side])ord.push_back(u); int s1=mir?0:1; // block read away from v's side: x1 has d places behind it
 for(int u:L->a[s1])ord.push_back(u+H.n);for(int i=L->a[1-s1].size()-1;i>=0;i--)ord.push_back(L->a[1-s1][i]+H.n);for(int i=H.S[1-side].size()-1;i>=0;i--)ord.push_back(H.S[1-side][i]);wedges(a.w,H.n,v,H.E);H.n+=m;return true;}
bool okd(const A2&a,int d){return d<=a.o-1&&2*d!=a.o-1;} bool okl(const A2&a,int d){return okd(a,d)||(d<=a.n-1&&okd(a,a.n-1-d));}
// hub with first word va (v first), arms B[0..]; t0 runs over 0..T0-1.  Returns number of forbidden t0, builds with first allowed one. -1: bad
int hub(A2&va,vector<A2*>&B,int T0,long&wrong,int&N,bool one=true){int forb=0;bool done=false;int v=va.n-1-(va.w[0]-'0');static thread_local vector<int>ord;static thread_local Hub H;
 for(int t=0;t<T0;t++){bool g=t<va.o&&2*t!=va.o-1;int d=t;for(size_t i=0;g&&i+1<B.size();i++){g=okd(*B[i],d);d+=B[i]->c;}if(g)g=okl(*B.back(),d);if(!g){forb++;continue;}if(done&&one)continue;done=true;
  bool z=start(H,va,va.o-1-t);d=t;if(z&&H.S[0][H.S[0].size()-1-t]!=v)z=false;for(size_t i=0;z&&i+1<B.size();i++){z=hang(H,v,0,d,*B[i]);d+=B[i]->c;}if(z)z=last(H,v,0,d,*B.back(),ord);if(!z||!graceful(ord,H.E))wrong++;N=H.n;}
 return done?forb:-1;}
mt19937_64 rg;int rn(int a){return rg()%a;}
string arm(int k,bool F,double p,int mx){string w;for(int i=0;i<k;i++)w+=char('0'+(((i%2)^(F?1:0))&&(rg()%1000<p*1000)?1+rn(mx):0));return w;}
int leaves(const string&w){int l=0;for(char c:w)l+=c-'0';return l;}
int main(int c,char**v){string m=v[1];mkrings(12,2);
 {Arm t;t.push('0');for(auto s:{4,7}){Exact X("0000000102020",s);X.run();EX[{"0000000102020",s}]=X.sol;}}
 long trees=0,wrong=0,nob=0;map<int,long>fh;int N=0,mn=1e9,mxn=0;
 if(m=="four"||m=="five"){vector<string>W;auto gen=[&](int k,int least){function<void(string)>g=[&](string w){if((int)w.size()==k){if(leaves(w)>=least)W.push_back(w);return;}for(int a=0;a<=(w.size()%2?2:0);a++)g(w+char('0'+a));};g("");};
  int K;if(m=="four")K=4,gen(10,6);else{K=5;for(int k=14;k<=17;k++)gen(k,k/2+7);}
  int n=W.size();printf("%d arms\n",n);
  #pragma omp parallel for schedule(dynamic,1) collapse(2) reduction(+:trees,wrong,nob)
  for(int hv=0;hv<3;hv++)for(int a=0;a<n;a++){static thread_local vector<A2>A;if(A.empty())for(auto&w:W)A.push_back(A2(w));A2 va(string(1,'0'+hv)+W[a]);vector<A2*>B(K-1);map<int,long>f;int mi=1e9,ma=0; // W is in order of c, so B is sorted
   function<void(int,int)>g=[&](int i,int from){if(i==K-1){int N;int z=hub(va,B,K+2,wrong,N);trees++;if(z<0)nob++;else mi=min(mi,N),ma=max(ma,N);f[z]++;return;}for(int b=from;b<n;b++){B[i]=&A[b];g(i+1,b);}};g(0,a);
   #pragma omp critical
   {for(auto&x:f)fh[x.first]+=x.second;mn=min(mn,mi);mxn=max(mxn,ma);}}
 }else if(m=="grow"){vector<pair<string,bool>>st;words(3,2,[&](const string&w,int t){if(nn(w)>=2)st.push_back({w,t});});sort(st.begin(),st.end());st.erase(unique(st.begin(),st.end(),[](auto&a,auto&b){return a.first==b.first;}),st.end());
  map<int,vector<string>>by;set<string>one;words(25,2,[&](const string&w,int){int n=nn(w);if(n%8<2&&n>=16)by[n].push_back(w);});for(auto&x:by){sort(x.second.begin(),x.second.end());x.second.erase(unique(x.second.begin(),x.second.end()),x.second.end());printf("arms of %d nodes: %zu\n",x.first,x.second.size());}
  for(auto&x:by)if(x.first/8<=3){int N0=x.first/8;
   #pragma omp parallel for schedule(dynamic,64) reduction(+:trees,wrong,nob)
   for(size_t i=0;i<x.second.size();i++){A2 a(x.second[i]);for(auto&s:st)if(nn(s.first)==N0){A2 b(s.first);for(int sl=0;sl<b.o;sl++){Hub H0;if(!start(H0,b,sl))continue;for(int sd=0;sd<2;sd++)for(size_t q=0;q<H0.S[sd].size();q++){Hub H=H0;int d=H.S[sd].size()-1-q;trees++;if(!hang(H,H0.S[sd][q],sd,d,a)){nob++;continue;}vector<int>o(H.S[0].begin(),H.S[0].end());o.insert(o.end(),H.S[1].rbegin(),H.S[1].rend());if(!graceful(o,H.E))wrong++;}}}}
   mn=min(mn,x.first+N0);mxn=max(mxn,x.first+N0);}
 }else if(m=="six"){for(int K=5;K<=7;K++)for(int k=7;k<=61;k+=2){string w;for(int i=0;i<k;i++)w+=i%2?'2':'0';A2 a(w);for(int hv=0;hv<3;hv++){A2 va(string(1,'0'+hv)+w);vector<A2*>B(K-1,&a);int N=0;int z=hub(va,B,va.o,wrong,N);trees++;fh[z<0?-K:K]++;if(z<0)nob++;else{mn=min(mn,N);mxn=max(mxn,N);}}}puts("(key K: built, -K: no hub depth allowed)");
 }else if(m=="slot"){mt19937_64 R(atoi(v[2]));auto t0=chrono::steady_clock::now();while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<atof(v[3])){int k=40+R()%261,F=R()%2,p=R()%101,mx=1+R()%2;string w;for(int i=0;i<k;i++)w+=char('0'+((i%2!=F)&&(int)(R()%100)<p?1+R()%mx:0));A2 a(w);Hub H;trees++;for(int s=0;s<a.o;s++){if(2*s==a.o-1&&!a.line(s)){nob++;continue;}if(!start(H,a,s)){continue;}vector<int>o(H.S[0].begin(),H.S[0].end());o.insert(o.end(),H.S[1].rbegin(),H.S[1].rend());fh[0]++;if(o[s]!=a.n-1-(w[0]-'0')||!graceful(o,H.E))wrong++;}mn=min(mn,a.n);mxn=max(mxn,a.n);}puts("(trees = words; not built = middle slots missed; key 0 = lines tested)");
 }else{ // random
  string M=v[2];double T=atof(v[4]);int Z=atoi(v[5]);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int sd=atoi(v[3]);
  #pragma omp parallel reduction(+:trees,wrong,nob)
  {
  #pragma omp critical
   ;
   mt19937_64 R(sd*1000+omp_get_thread_num());
   auto rn=[&](int a){return int(R()%a);};auto mk=[&](int k,bool F,int p,int mx){string w;for(int i=0;i<k;i++)w+=char('0'+((((i%2)!=0)!=F)&&rn(100)<p?1+rn(mx):0));return w;};
   while(el()<T){if(M=="g"){A2 b(mk(2+rn(4),rn(2),rn(101),2));Hub H;if(!start(H,b,rn(b.o)))continue;vector<int>o;for(int j=0;j<3;j++){int sd=rn(2);if(H.S[sd].empty())sd^=1;int q=rn(H.S[sd].size());int need=8*H.n;if(need>Z)break;bool F=rn(2);int p=rn(3)?rn(101):0;string w=mk(need/3+2,F,p,1+rn(2));while(nn(w)<need)w=w+mk(2,((w.size()%2)!=0)!=F,p,2);A2 a(w);int d=H.S[sd].size()-1-q;if(!hang(H,H.S[sd][q],sd,d,a)){nob++;break;}}
     o.assign(H.S[0].begin(),H.S[0].end());o.insert(o.end(),H.S[1].rbegin(),H.S[1].rend());trees++;if(!graceful(o,H.E))wrong++;
     #pragma omp critical
     mn=min(mn,H.n),mxn=max(mxn,H.n);continue;}
    int K=M=="k"?2+rn(6):atoi(M.c_str());vector<A2>A;
    if(M=="k"){long sum=0;int c1=K+1+rn(rn(3)?6:60);A.push_back(A2(mk(2*c1+rn(2),false,rn(101),1+rn(2))));bool big=false;for(int j=2;j<=K;j++){long need=K+2+sum;string w=mk(max(11,(int)(need/(j==K?4:2))),false,rn(3)?100:rn(101),2);while(true){A2 a(w);if(a.n>=11&&(j<K?a.o:a.n)>=need){sum+=a.c;A.push_back(a);break;}w+=mk(2,w.size()%2,60,2);}if(A.back().n>Z){big=true;break;}}if(big)continue;}
    else{int eq=rn(3)==0;for(int j=0;j<K;j++){if(eq&&j){A.push_back(A2(A[0].w));continue;}while(1){int k=(M=="4"?10:14)+rn(Z);string w=mk(k,false,M=="4"?5+rn(96):90+rn(11),M=="4"?1+rn(2):2);for(size_t i=1;i<w.size();i+=2)if(M=="5"&&w[i]=='1'&&rn(4))w[i]='2';if(leaves(w)>=(M=="4"?6:(int)w.size()/2+7)){A.push_back(A2(w));break;}}}sort(A.begin()+1,A.end(),[](const A2&a,const A2&b){return a.c<b.c;});}
    A2 va(string(1,'0'+rn(3))+A[0].w);vector<A2*>B;for(size_t i=1;i<A.size();i++)B.push_back(&A[i]);int N;int z=hub(va,B,K+2,wrong,N,false);trees++;if(z<0)nob++;
    #pragma omp critical
    {fh[z]++;if(z>=0)mn=min(mn,N),mxn=max(mxn,N);}}}
 }
 printf("%s %s: trees %ld, not built %ld, wrong %ld, slots promised but missed %ld, nodes %d..%d; forbidden hub depths per tree:",m.c_str(),c>2?v[2]:"",trees,nob,wrong,misses,mn,mxn);for(auto&x:fh)printf(" %d:%ld",x.first,x.second);puts("");}
