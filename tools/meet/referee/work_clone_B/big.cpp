// Referee clone_B: the clone lemma on random large lines. big SEED LINES DOTS
#define main famB_main
#include "famB.cpp"
#undef main
int main(int c,char**v){mt19937 rng(atoi(v[1]));int NL=atoi(v[2]),MX=atoi(v[3]);map<string,long long>C;int mxk=0;
 for(int it=0;it<NL;it++){ // random graceful tree line on 8..11 dots by random depth first search, buildable or not
  int n0=8+rng()%4;Ln l;while(1){V u(n0);iota(u.begin(),u.end(),0);function<int(int)>f=[&](int x){return u[x]==x?x:f(u[x]);};l.clear();bool ok=1;for(int d=n0-1;d&&ok;d--){V a;for(int s=0;s+d<n0;s++)if(f(s)!=f(s+d))a.push_back(s);if(a.empty()){ok=0;break;}int s=a[rng()%a.size()];u[f(s)]=f(s+d);l.push_back({s,s+d});}if(ok)break;}
  int N=20+rng()%(MX-19);C[build(l)?"start buildable":"start not buildable"]++;
  while((int)l.size()+1<N){int m=l.size()+1;vector<pair<int,int>>mv; // sorted gaps
   for(int g=0;g<=m;g++){int k=0,mn=m;for(auto&e:l)if(e.first<g&&g<=e.second)k++,mn=min(mn,e.second-e.first);if(k&&mn!=m-k)continue;int d=m-k;if(g-d>=0)mv.push_back({g,g-d});if(g+d-1<m)mv.push_back({g,g+d-1});}
   auto x=mv[rng()%mv.size()];Ln r;for(auto&e:l)r.push_back({e.first+(e.first>=x.first),e.second+(e.second>=x.first)});int w=x.second+(x.second>=x.first);r.push_back({min(w,x.first),max(w,x.first)});if(!graceful(r)){puts("GEN");return 1;}l=r;}
  T t=mk(l);V lv;for(int s=0;s<t.n;s++)if(t.a[s].size()==1)lv.push_back(s);shuffle(lv.begin(),lv.end(),rng);stable_sort(lv.begin(),lv.end(),[&](int a,int b){return t.len[a]<t.len[b];});
  vector<V>cl;long long bud=30000;function<void(size_t,V&)>go=[&](size_t i,V&D){if(cl.size()>=400||bud--<0)return;if(D.size()&&clean(l,t,D))cl.push_back(D);V o;for(size_t j=i;j<lv.size();j++)o.push_back(j);shuffle(o.begin(),o.end(),rng);
    for(int j:o){D.push_back(lv[j]);bool ok=1;for(auto&e:l){int d=e.second-e.first;if(d>t.len[lv[j]])continue;int cc=0,r=0;for(int p:D){cc+=e.first<p&&p<e.second;r+=t.len[p]<d;}if(cc>r){ok=0;break;}}if(ok)go(j+1,D);D.pop_back();}};V D;go(0,D);
  C["lines"]++;C["clean sets"]+=cl.size();if(cl.empty())continue;
  for(int z=0;z<60;z++){V D=cl[rng()%cl.size()],mp;mxk=max(mxk,(int)D.size());Ln L=clone(l,t,D,mp);T u=mk(L);C["clones"]++;C["clones |D| = "+string(D.size()<3?to_string(D.size()):">=3")]++;if(!graceful(L)||!graceful(del(l,D)))C["BAD ab"]++;
   V im;for(int s:mp)im.push_back(s);V cp;for(int s=0;s<u.n;s++)if(find(im.begin(),im.end(),s)==im.end())cp.push_back(s);if(!clean(L,u,cp)||key(del(L,cp))!=key(l))C["BAD copies"]++;
   for(auto&E:cl){V F;for(int s:E)F.push_back(mp[s]);C["D,E pairs"]++;if(!clean(L,u,F))C["BAD c"]++;}}}
 for(auto&p:C)printf("%s: %lld\n",p.first.c_str(),p.second);printf("largest D %d\n",mxk);}
