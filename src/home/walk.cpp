// Large trees (to 62 nodes): walks by plain steps of at most J brackets from given lines of one tree. stdin: code, then the slots of its nodes in preorder (the output of pdfind/beam).
// walk ready J CAP SEED : from every line, growing outwards step by step (at most CAP lines): how many steps until a line is ready for p, for every node class p of degree below deg v?
// walk meet J CAP SEED : lines of the same tree in consecutive rows are taken in pairs; grow both, at most CAP lines each: do the two sets touch?
// walk deg J M SEED : number of steps at each line, M random choices of J brackets, scaled up.
// walk roam J SECONDS SEED : one random walk per given line, a step = the first J brackets drawn at random that can be put back otherwise; which node classes get a ready line, and when?
// walk cross J SECONDS SEED : lines of one tree in pairs; a random walk from each, all lines seen are kept, stop when one walk steps on a line seen by the other.
//   TL=1: only lines (and inserts) with the two longest brackets on v count as ready.
#include <bits/stdc++.h>
#include <omp.h>
#include <atomic>
using namespace std; typedef unsigned char u8;typedef unsigned long long U;
struct L{array<u8,64>i;bool operator==(const L&o)const{return i==o.i;}};struct HL{size_t operator()(const L&x)const{U h=1469598103934665603ULL;for(int q=0;q<64;q+=8){U w;memcpy(&w,&x.i[q],8);h=(h^w)*0x9E3779B97F4A7C15ULL;h^=h>>29;}return h;}};
int N;static inline U mx(U x){x^=x>>31;x*=0x9E3779B97F4A7C15ull;x^=x>>29;x*=0xBF58476D1CE4E5B9ull;return x^(x>>32);}
struct Tr{int d[64],nb[64][24];U h[64];int pa[64],od[64];
 bool set(const L&x){memset(d,0,sizeof d);for(int l=1;l<=N;l++){int a=x.i[l-1],b=a+l;if(d[a]>=24||d[b]>=24)return false;nb[a][d[a]++]=b;nb[b][d[b]++]=a;}int k=0;od[k++]=0;pa[0]=-1;for(int i=0;i<k;i++){int u=od[i];for(int t=0;t<d[u];t++){int w=nb[u][t];if(w==pa[u])continue;if(k>N)return false;pa[w]=u;od[k++]=w;}}if(k!=N+1)return false;for(int i=k-1;i>=0;i--){int u=od[i];U s=1;for(int t=0;t<d[u];t++)if(nb[u][t]!=pa[u])s+=mx(h[nb[u][t]]);h[u]=mx(s*31+7);}return true;}};
U tg;vector<int>td;int D;
// class of node p: hash of the way down from v
U cls(const Tr&t,int p){U s=77;for(int u=p;u>=0;u=t.pa[u])s=mx(s*1000003+t.h[u]);return s;}
template<class F>void place(L&y,const L&x,int*dg,int*R,int j,int k,int*cnt,Tr&T,F&f){if(k==j){if(y==x)return;if(T.set(y)&&T.h[0]==tg)f(y);return;}int l=R[k];
 for(int s=0;s+l<=N;s++){int a=s,b=s+l;if(!s&&dg[0]>=D)continue;if(k==j-1&&dg[a]&&dg[b]&&false)continue; // degree multiset
  auto up=[&](int u,int e){if(u){cnt[dg[u]]--;cnt[dg[u]+e]++;}dg[u]+=e;};up(a,1);up(b,1);bool ok=1;int t=0;for(int q=23;q>0&&ok;q--){t+=cnt[q];if(t>td[q])ok=0;}if(ok){y.i[l-1]=s;place(y,x,dg,R,j,k+1,cnt,T,f);}up(a,-1);up(b,-1);}y.i[l-1]=x.i[l-1];}
template<class F>void subset(const L&x,int*R,int j,F f){Tr T;int dg[64]={0},cnt[32]={0};for(int l=1;l<=N;l++)dg[x.i[l-1]]++,dg[x.i[l-1]+l]++;for(int k=0;k<j;k++)dg[x.i[R[k]-1]]--,dg[x.i[R[k]-1]+R[k]]--;for(int i=1;i<=N;i++)cnt[dg[i]]++;L y=x;place(y,x,dg,R,j,0,cnt,T,f);}
template<class F>void moves(const L&x,int J,F f){int R[4];if(J==2){for(R[0]=2;R[0]<=N;R[0]++)for(R[1]=1;R[1]<R[0];R[1]++)subset(x,R,2,f);}else if(J==3)for(R[0]=3;R[0]<=N;R[0]++)for(R[1]=2;R[1]<R[0];R[1]++)for(R[2]=1;R[2]<R[1];R[2]++)subset(x,R,3,f);else for(R[0]=4;R[0]<=N;R[0]++)for(R[1]=3;R[1]<R[0];R[1]++)for(R[2]=2;R[2]<R[1];R[2]++)for(R[3]=1;R[3]<R[2];R[3]++)subset(x,R,4,f);}
void ready(const L&x,Tr&T,set<U>&out){T.set(x);for(int s=1;s<=N;s++){int K=0,mn=999;for(int l=1;l<=N;l++){int i=x.i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d-1})if(q>0&&q<=N&&T.d[q]<D)out.insert(cls(T,q));}}
int main(int c,char**v){string md=v[1];int J=atoi(v[2]);size_t CAP=atol(v[3]);int seed=atoi(v[4]);string s;vector<pair<string,L>>I;while(getline(cin,s)){istringstream is(s);string cd;is>>cd;vector<int>sl;string w;while(is>>w)if(isdigit(w[0])&&w.back()!='s')sl.push_back(atoi(w.c_str()));int n=count(cd.begin(),cd.end(),'(');if((int)sl.size()<n)continue;L x;x.i.fill(255);vector<int>st;int t=0;for(char ch:cd)if(ch=='('){if(st.size()){int a=sl[st.back()],b=sl[t];x.i[abs(a-b)-1]=min(a,b);}st.push_back(t++);}else st.pop_back();I.push_back({cd,x});}
 auto setup=[&](const string&cd,const L&x,Tr&T){N=count(cd.begin(),cd.end(),'(')-1;assert(T.set(x));tg=T.h[0];D=T.d[0];td.assign(33,0);for(int q=23;q>0;q--){td[q]=td[q+1];for(int i=1;i<=N;i++)td[q]+=T.d[i]==q;}};
 auto grow=[&](vector<L>&fr,unordered_set<L,HL>&S){vector<L>nx;
   #pragma omp parallel for schedule(dynamic,1)
   for(size_t i=0;i<fr.size();i++){bool go;
     #pragma omp critical
     go=S.size()<CAP;if(!go)continue;vector<L>o;moves(fr[i],J,[&](const L&y){o.push_back(y);});
     #pragma omp critical
     for(auto&y:o)if(S.insert(y).second)nx.push_back(y);}
   fr=nx;};
 if(md=="ready")for(auto&e:I){Tr T;setup(e.first,e.second,T);set<U>all,got;for(int p=1;p<=N;p++)if(T.d[p]<D)all.insert(cls(T,p));unordered_set<L,HL>S{e.second};vector<L>fr{e.second};map<int,int>h;for(int st=0;;st++){vector<set<U>>o(fr.size());
     #pragma omp parallel for
     for(size_t i=0;i<fr.size();i++){Tr Q;ready(fr[i],Q,o[i]);}size_t b=got.size();for(auto&x:o)for(U u:x)if(all.count(u))got.insert(u);h[st]=got.size()-b;if(got.size()==all.size()||fr.empty()||S.size()>=CAP)break;grow(fr,S);}
   printf("%s n=%d classes %zu ready after steps",e.first.c_str(),N+1,all.size());for(auto&q:h)printf(" %d:%d",q.first,q.second);printf(" | open %zu, lines seen %zu%s",all.size()-got.size(),S.size(),fr.empty()&&got.size()<all.size()?" (closed: exact NO)":"");puts("");fflush(stdout);}
 if(md=="meet")for(size_t g=0;g+1<I.size();g+=2){if(I[g].first!=I[g+1].first){g--;continue;}Tr T;setup(I[g].first,I[g].second,T);unordered_set<L,HL>A{I[g].second},B{I[g+1].second};vector<L>fa{I[g].second},fb{I[g+1].second};int st=0;bool hit=0;while(!hit&&(fa.size()||fb.size())&&(A.size()<CAP||B.size()<CAP)){bool a=fb.empty()||B.size()>=CAP||(fa.size()&&A.size()<CAP&&A.size()<=B.size());if(a){if(fa.empty()||A.size()>=CAP)break;grow(fa,A);for(auto&x:fa)if(B.count(x)){hit=1;break;}}else{grow(fb,B);for(auto&x:fb)if(A.count(x)){hit=1;break;}}st++;}
   printf("%s n=%d %s after %d steps in all, lines %zu + %zu\n",I[g].first.c_str(),N+1,hit?"MEET":(A.size()<CAP&&fa.empty())||(B.size()<CAP&&fb.empty())?"NEVER (one side closed)":"not met at the cap",st,A.size(),B.size());fflush(stdout);}
 if(md=="roam"){for(auto&e:I){Tr T0;setup(e.first,e.second,T0);bool TLo=getenv("TL");set<U>all;for(int p=1;p<=N;p++)if(T0.d[p]<D)all.insert(cls(T0,p));
   #pragma omp parallel
   {mt19937 r(seed*7919+omp_get_thread_num());L x=e.second;Tr T;map<U,int>got;int st=0;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    auto look=[&]{T.set(x);bool tx=!x.i[N-1]&&!x.i[N-2];if(TLo&&!tx)return;for(int s=1;s<=N;s++){int K=0,mn=999;for(int l=1;l<=N;l++){int i=x.i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(mn!=N-K+1)continue;int d=N+1-K;if(TLo&&d>=N)continue;/* crossing brackets grow by one; 0-N and 0-(N-1) stay the two longest when both cross s */if(TLo&&s>N-1)continue;for(int q:{s-d,s+d-1})if(q>0&&q<=N&&T.d[q]<D){U c=cls(T,q);if(all.count(c)&&!got.count(c))got[c]=st;}}};
    look();double lim=CAP;long tr=0;while(got.size()<all.size()&&el()<lim){int R[5];for(int k=0;k<J;){int l=1+r()%N;bool b=0;for(int q=0;q<k;q++)b|=R[q]==l;if(!b)R[k++]=l;}vector<L>o;tr++;subset(x,R,J,[&](const L&y){o.push_back(y);});if(o.size()){x=o[r()%o.size()];st++;look();}}
    #pragma omp critical
    {vector<int>v;for(auto&g:got)v.push_back(g.second);sort(v.begin(),v.end());printf("%s n=%d J=%d walk %d: classes %zu, served %zu, steps walked %d, step at which half / all were served %d / %d, %.0f s, choices per step %.0f\n",e.first.c_str(),N+1,J,omp_get_thread_num(),all.size(),got.size(),st,v.size()*2>=all.size()?v[(all.size()+1)/2-1]:-1,got.size()==all.size()?v.back():-1,el(),st?(double)tr/st:0.);fflush(stdout);}}}}
 if(md=="cross"){vector<string>out(I.size());for(size_t g=0;g+1<I.size();g+=2){if(I[g].first!=I[g+1].first){g--;continue;}Tr T0;setup(I[g].first,I[g].second,T0);unordered_map<L,int,HL>V[2];atomic<bool>hit{false};long st[2]={0,0};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};V[0][I[g].second]=0;V[1][I[g+1].second]=0;
   #pragma omp parallel
   {int w=omp_get_thread_num()%2;mt19937 r(seed*7919+omp_get_thread_num());L x=I[g+w].second;while(!hit&&el()<(double)CAP){int R[5];for(int k=0;k<J;){int l=1+r()%N;bool b=0;for(int q=0;q<k;q++)b|=R[q]==l;if(!b)R[k++]=l;}vector<L>o;subset(x,R,J,[&](const L&y){o.push_back(y);});if(o.empty())continue;x=o[r()%o.size()];
     #pragma omp critical
     {st[w]++;V[w].emplace(x,0);if(V[1-w].count(x))hit=1;}}}
   printf("%s n=%d J=%d %s, %.1f s, steps %ld + %ld, different lines seen %zu + %zu\n",I[g].first.c_str(),N+1,J,hit?"MET":"not met",el(),st[0],st[1],V[0].size(),V[1].size());fflush(stdout);}}
 if(md=="deg")for(auto&e:I){Tr T;setup(e.first,e.second,T);long tot=0;
   #pragma omp parallel for schedule(dynamic,8) reduction(+:tot)
   for(size_t m=0;m<CAP;m++){mt19937 r(seed*1000003+m);int R[4];for(int k=0;k<J;){int l=1+r()%N;bool b=0;for(int q=0;q<k;q++)b|=R[q]==l;if(!b)R[k++]=l;}L x=e.second;subset(x,R,J,[&](const L&y){int d=0;for(int l=0;l<N;l++)d+=y.i[l]!=x.i[l];if(d==J)tot++;});}
   double C=1;for(int k=0;k<J;k++)C=C*(N-k)/(k+1);printf("%s n=%d J=%d steps moving exactly J brackets, about %.1f (%ld seen)\n",e.first.c_str(),N+1,J,tot*C/CAP,tot);fflush(stdout);}
}
