// Growth inside a block.  B rooted at w, w on slot t of the block (t = depth, must not change). All graceful lines of B with w on t, joined by j-steps
// (at most j brackets change place, same rooted tree, w on t).  A leaf goes in at node p: one new slot g > t, sorted-gap rule inside the block.
// usage: growth m TMAX : for each t: cases (B,w,t,p), cases where no line is ready for p, mean share of lines that reach a ready line by j-steps, j=0..4,
// and the cases where some line is ready but for j=3 (4) not every line reaches one.
#include "lines.h"
int main(int c,char**v){int n=atoi(v[1]),TM=atoi(v[2]);struct Lin{array<signed char,14>p;vector<u64>rd;};struct G{vector<Lin>L;string s;set<u64>cls;map<u64,string>cn;};
 vector<map<pair<u64,int>,G>>M(omp_get_max_threads());
 all_lines(n,false,[&](const int*p,int th){T t;t.clear(n);for(int l=1;l<n;l++)t.add(p[l],p[l]+l);
  // leaf inserts: new slot g (0..n): brackets with p<g<=p+l pass over it. sorted: exactly the k longest pass; parent at distance d=n-k from the new slot
  vector<pair<int,int>>ins;for(int g=0;g<=n;g++){int k=0,mn=99;for(int l=1;l<n;l++)if(p[l]<g&&g<=p[l]+l)k++,mn=min(mn,l);if(k&&mn!=n-k)continue;int d=n-k;for(int e:{g-d,g+d}){if(e<0||e>n||e==g)continue;ins.push_back({e<g?e:e-1,g});}}
  for(int w=0;w<=min(TM,n-1);w++){u64 S[24];int par[24];function<u64(int,int)>dn=[&](int u,int q)->u64{par[u]=q;u64 s=1;for(int i=0;i<t.dg[u];i++)if(t.nb[u][i]!=q)s+=mx(dn(t.nb[u][i],u));S[u]=s;return mx(s);};u64 h=dn(w,-1);
   auto mk=[&](int x){u64 o=mx(S[x]),q=mx(S[x]^0x5555);for(int u=par[x];u>=0;u=par[u]){u64 s=S[u]-mx(o)+mx(q);o=mx(S[u]);q=mx(s);}return q;};
   G&g=M[th][{h,w}];if(g.s.empty())g.s=t.name(w,-1);Lin L;L.p.fill(0);for(int l=1;l<n;l++)L.p[l]=p[l];for(int x=0;x<n;x++){u64 q=mk(x);if(g.cls.insert(q).second)g.cn[q]=t.name(w,-1,x);}
   for(auto&e:ins)if(e.second>w)L.rd.push_back(mk(e.first));g.L.push_back(L);}});
 map<pair<u64,int>,G>A;for(auto&m:M)for(auto&e:m){G&g=A[e.first];g.s=e.second.s;g.cls.insert(e.second.cls.begin(),e.second.cls.end());g.cn.insert(e.second.cn.begin(),e.second.cn.end());g.L.insert(g.L.end(),e.second.L.begin(),e.second.L.end());}
 vector<G*>V;vector<int>tt;for(auto&e:A)V.push_back(&e.second),tt.push_back(e.first.second);struct R{long cs=0,none=0,part3=0,part4=0,one[5]={};double sh[5]={};vector<string>ex;};vector<R>Q(TM+1);
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<V.size();i++){G&g=*V[i];int k=g.L.size();vector<vector<int>>cp(5,vector<int>(k));for(int j=0;j<5;j++){iota(cp[j].begin(),cp[j].end(),0);}
  vector<array<int,2>>ed[5];function<int(vector<int>&,int)>fd=[&](vector<int>&u,int x){while(u[x]!=x)x=u[x]=u[u[x]];return x;};
  for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){int d=0;for(int l=1;l<n;l++)d+=g.L[a].p[l]!=g.L[b].p[l];for(int j=max(d,1);j<5;j++)cp[j][fd(cp[j],a)]=fd(cp[j],b);}
  R r;for(u64 q:g.cls){r.cs++;vector<char>rd(k);int any=0;for(int a=0;a<k;a++)rd[a]=find(g.L[a].rd.begin(),g.L[a].rd.end(),q)!=g.L[a].rd.end(),any+=rd[a];if(!any){r.none++;if(r.ex.size()<3)r.ex.push_back(g.cn[q]);continue;}
   for(int j=0;j<5;j++){set<int>ok;for(int a=0;a<k;a++)if(rd[a])ok.insert(fd(cp[j],a));int c=0;for(int a=0;a<k;a++)c+=ok.count(fd(cp[j],a));r.sh[j]+=double(c)/k;if(j==3)r.part3+=c<k;if(j==4)r.part4+=c<k;}}
  #pragma omp critical
  {R&z=Q[tt[i]];z.cs+=r.cs;z.none+=r.none;z.part3+=r.part3;z.part4+=r.part4;for(int j=0;j<5;j++)z.sh[j]+=r.sh[j];for(auto&s:r.ex)if(z.ex.size()<4)z.ex.push_back(s);}}
 for(int t=0;t<=TM;t++){R&z=Q[t];if(!z.cs)continue;double d=z.cs-z.none;printf("m %d t %d | cases %ld none ready %ld | share of lines that reach a ready one j=0..4: %.3f %.3f %.3f %.3f %.3f | not all lines, j=3: %ld j=4: %ld | none:",n,t,z.cs,z.none,z.sh[0]/d,z.sh[1]/d,z.sh[2]/d,z.sh[3]/d,z.sh[4]/d,z.part3,z.part4);for(auto&s:z.ex)printf(" %s",s.c_str());puts("");}}
