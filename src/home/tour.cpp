// Tournament, strong form. R = a property of a single line. For each tree T (v largest degree, not the star, on n+1 nodes) is there a leaf y not on v so that EVERY R line of T-y
// has, within r = 0, 1, 2 steps (VAR, J), a line ready for y whose insert is an R line of T ?  Weak form: SOME R line of T-y is itself ready and the insert is an R line.
// usage: tour n var J    (T-y on n nodes)
#include "lib.h"
#include <atomic>
struct Ft{unsigned r;};
// properties, bit by bit
const char*RN[]={"any line","throat","a true pair or single comes off (not on v)","PD line","longest loop at most 3","longest loop at most 4","ready at 2 or more nodes p","ready at 3 or more nodes p","two longest brackets on v","shortest bracket ends in a leaf","both of these","v's brackets are the longest","a leaf comes off alone (not on v)","at least 2 sorted inner gaps","outer bracket 0-N, N not a leaf"};
const int NR=15;
bool graceful(const Adj&a,int n,const vector<int>&off){vector<int>pos(n,-1);int t=0;for(int i=0;i<n;i++)if(find(off.begin(),off.end(),i)==off.end())pos[i]=t++;unsigned s=0;for(int i=0;i<n;i++)if(pos[i]>=0)for(int w:a[i])if(w>i&&pos[w]>=0){int d=pos[w]-pos[i];if(s>>d&1)return false;s|=1u<<d;}return true;}
unsigned feat(U k,int N,const string&nm){int n=N+1;Adj a;adj(k,N,a);unsigned r=1;vector<int>lv;for(int i=1;i<n;i++)if(a[i].size()==1)lv.push_back(i);
 int sg=0;bool th=0;unsigned rd=0;for(int s=1;s<=N;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=at(k,l);if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(mn!=N-K+1)continue;sg++;if(K==N)th=1;int d=N+1-K;for(int q:{s-d,s+d-1})if(q>0&&q<=N&&a[q].size()<a[0].size())rd|=1u<<q;}
 if(th)r|=2;bool sing=0,pr=0;vector<string>cl(n);set<string>all,ok;for(int l:lv){cl[l]=code(a,0,-1,l);all.insert(cl[l]);}for(int l:lv)if(graceful(a,n,{l})){ok.insert(cl[l]);if(a[l][0]!=0)sing=1;}
 for(size_t i=0;i<lv.size();i++)for(size_t j=i+1;j<lv.size();j++){int x=lv[i],y=lv[j];if(graceful(a,n,{x,y})){ok.insert(cl[x]);ok.insert(cl[y]);if(a[x][0]&&a[y][0])pr=1;}}
 if(sing||pr)r|=4;if(ok==all)r|=8;if(sing)r|=1<<12;
 vector<int>pi(n);function<void(int,int)>go=[&](int u,int p){for(int w:a[u])if(w!=p)pi[w]=abs(w-u),go(w,u);};go(0,-1);int lc=0;for(int i=1;i<n;i++){int c=1;for(int y=pi[i];y!=i;y=pi[y])c++;lc=max(lc,c);}if(lc<=3)r|=16;if(lc<=4)r|=32;
 int np=__builtin_popcount(rd);if(np>=2)r|=64;if(np>=3)r|=128;if(at(k,N-1)==0)r|=256;int s1=at(k,1);bool sl=(s1&&a[s1].size()==1)||a[s1+1].size()==1;if(sl)r|=512;if((r&768)==768)r|=1024;bool vl=1;for(size_t i=0;i<a[0].size();i++)if(at(k,N-i)!=0)vl=0;if(vl)r|=2048;if(sg>=2)r|=1<<13;if(a[N].size()>1)r|=1<<14;return r;}
int main(int c,char**v){int n=atoi(v[1]);Dist D{n-1,atoi(v[2])};int J=atoi(v[3]),N=n-1;Fam F=fam(n),F1=fam(n+1);
 vector<unordered_map<U,unsigned>>W(F1.G.size());
 #pragma omp parallel for schedule(dynamic,4)
 for(size_t g=0;g<F1.G.size();g++)for(U k:F1.G[g])W[g][k]=feat(k,N+1,F1.nm[g]);
 int T1=F1.G.size();vector<array<atomic<unsigned>,4>>good(T1);for(auto&x:good)for(auto&y:x)y=0;vector<unsigned>has(T1,0);for(int g=0;g<T1;g++)for(auto&e:W[g])has[g]|=e.second;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t g=0;g<F.G.size();g++){auto&A=F.G[g];int m=A.size();vector<unsigned>f(m);vector<vector<int>>M(m);for(int i=0;i<m;i++)f[i]=feat(A[i],N,F.nm[g]),M[i]=D.ms(A[i]);
  map<string,vector<unsigned>>P; // for each p-class: bit R set if the line is ready at p and an insert is an R line
  map<string,int>tid;Adj a;
  for(int t=0;t<m;t++){U k=A[t];adj(k,N,a);for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=at(k,l);if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<=0||q>N+1)continue;int p=q-(q>s);if(a[p].size()>=a[0].size())continue;U r=0;for(int l=1;l<=N;l++){int i=at(k,l),j=i+l,b=i+(i>=s),e=j+(j>=s);r|=(U)b<<(4*(e-b-1));}r|=(U)min(s,q)<<(4*(d-1));
     string pc=code(a,0,-1,p);auto&z=P[pc];if(z.empty()){z.assign(m,0);auto b=a;b.push_back({p});b[p].push_back(n);tid[pc]=F1.id.at(code(b,0,-1));}z[t]|=W[tid[pc]].at(r);}}}
  vector<vector<int>>nb;vector<char>hn(m,0);nb.resize(m);auto nbr=[&](int x)->vector<int>&{if(!hn[x]){hn[x]=1;for(int y=0;y<m;y++)if(y!=x&&D.d(A[x],M[x],A[y],M[y])<=J)nb[x].push_back(y);}return nb[x];};
  if(m<20001)for(int x=0;x<m;x++)nbr(x);
  for(auto&e:P){auto&z=e.second;int t=tid[e.first];unsigned wk=0,ex=0,al[3]={~0u,~0u,~0u};vector<unsigned>z1=z;for(int x=0;x<m;x++)for(int y:nbr(x))z1[x]|=z[y];vector<unsigned>z2=z1;for(int x=0;x<m;x++)for(int y:nbr(x))z2[x]|=z1[y];
    for(int x=0;x<m;x++){wk|=f[x]&z[x];ex|=f[x];al[0]&=~f[x]|z[x];al[1]&=~f[x]|z1[x];al[2]&=~f[x]|z2[x];}good[t][3]|=wk;for(int r=0;r<3;r++)good[t][r]|=al[r]&ex;}}
 int nt=0;vector<array<int,5>>B(NR,{0,0,0,0,0});vector<string>e(NR),e2(NR);for(int g=0;g<T1;g++){if(F1.nm[g].find("((",1)==string::npos)continue;nt++;for(int R=0;R<NR;R++){if(!(has[g]>>R&1)){B[R][0]++;}for(int q=0;q<4;q++)if(!(good[g][q]>>R&1)){B[R][q+1]++;if(q==2&&e[R].empty())e[R]=F1.nm[g];}}}
 printf("T on %d nodes: %d trees (not the star); steps var=%d J=%d. Number of trees where it FAILS:\n %-46s no R line | weak: | strong within 0, 1, 2 steps | first failure at 2\n",n+1,nt,D.var,J,"R");for(int R=0;R<NR;R++)printf(" %-46s %5d | %5d | %5d %5d %5d | %s\n",RN[R],B[R][0],B[R][4],B[R][1],B[R][2],B[R][3],e[R].c_str());}
