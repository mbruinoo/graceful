// Referee clone_B: the clone lemma from the bare definitions. Usage: cloneB NMAX NBUILD
// Lists every graceful tree line bracket by bracket (longest first, union-find). For every line, every set D of leaves of ANY size:
// clean by definition; (a) (b) (c) (d) by recomputing everything on the new line. Buildability by peeling to one edge, classes T N B A.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<pair<int,int>> Ln;   // brackets (left,right)
int NM,NB; map<string,long long> C; map<string,string> first_; 
string str(const Ln&L){string s;for(auto&e:L)s+=to_string(e.first)+"-"+to_string(e.second)+" ";return s;}
void bad(string k,const Ln&L,string x=""){C[k]++; if(!first_.count(k))first_[k]=str(L)+" | "+x;}
bool graceful(const Ln&L){int n=L.size()+1;unsigned m=0;for(auto&e:L){int d=e.second-e.first;if(d<1||d>=n||(m>>d&1))return 0;m|=1u<<d;}return 1;}
int over(const pair<int,int>&e,unsigned D){int c=0;for(int s=e.first+1;s<e.second;s++)c+=D>>s&1;return c;}
struct Info{int n;vector<int>deg,par,len;};
Info info(const Ln&L){Info I;I.n=L.size()+1;I.deg.assign(I.n,0);I.par.assign(I.n,-1);I.len.assign(I.n,0);for(auto&e:L){I.deg[e.first]++;I.deg[e.second]++;}
 for(auto&e:L){if(I.deg[e.first]==1)I.par[e.first]=e.second,I.len[e.first]=e.second-e.first;if(I.deg[e.second]==1)I.par[e.second]=e.first,I.len[e.second]=e.second-e.first;}return I;}
bool clean(const Ln&L,const Info&I,unsigned D){for(auto&e:L){int r=0,d=e.second-e.first;for(int s=0;s<I.n;s++)if(D>>s&1&&I.len[s]<d)r++;if(over(e,D)!=r)return 0;}return 1;}
Ln del(const Ln&L,unsigned D){auto up=[&](int s){return s-__builtin_popcount(D&((1u<<s)-1));};Ln R;for(auto&e:L)if(!(D>>e.first&1)&&!(D>>e.second&1))R.push_back({up(e.first),up(e.second)});return R;}
// clone: copies immediately beside, away from the parent. returns new line, map old->new, copies mask; wrong=order swapped where two copies share a gap
Ln clone(const Ln&L,const Info&I,unsigned D,vector<int>&mp,unsigned&cp,bool wrong,bool&shared){
 vector<pair<int,int>> seq; shared=false; // (slot, 0 old / 1 copy)
 for(int g=0;g<=I.n;g++){ bool r=g>0&&(D>>(g-1)&1)&&I.par[g-1]<g-1, l=g<I.n&&(D>>g&1)&&I.par[g]>g; // copies in gap g
  if(r&&l)shared=true; if(wrong&&r&&l){seq.push_back({g,1});seq.push_back({g-1,1});} else{ if(r)seq.push_back({g-1,1}); if(l)seq.push_back({g,1});}
  if(g<I.n)seq.push_back({g,0});}
 mp.assign(I.n,0);vector<int>cc(I.n,-1);cp=0;for(int i=0;i<(int)seq.size();i++){if(seq[i].second)cc[seq[i].first]=i,cp|=1u<<i;else mp[seq[i].first]=i;}
 Ln R;for(auto&e:L)R.push_back({mp[e.first],mp[e.second]});for(int s=0;s<I.n;s++)if(cc[s]>=0){int a=cc[s],b=mp[I.par[s]];R.push_back({min(a,b),max(a,b)});}return R;}
u64 key(const Ln&L){u64 k=L.size();vector<int>p(17,0);for(auto&e:L)p[e.second-e.first]=e.first;for(int d=1;d<=(int)L.size();d++)k=k*16+p[d];return k;} // <=15 dots
unordered_map<u64,char> memo[4];
bool graceS(const Ln&L){return graceful(L);}
// halfway types. L = final line on m+2 dots; second leaf q removed gives H on m+1 dots; first leaf p (slot in H)
bool oneband(const Ln&H,int&Dd,int&M){int n=H.size()+1;vector<int>c(n+1,0);for(auto&e:H){int d=e.second-e.first;if(d>n-1)return 0;c[d]++;}int a=0,b=0;for(int d=1;d<n;d++){if(c[d]==0)a++,M=d;if(c[d]==2)b++,Dd=d;if(c[d]>2)return 0;}return a==1&&b==1;}
bool build(const Ln&L,int cl){ if(L.size()==1)return true; u64 k=key(L);auto it=memo[cl].find(k);if(it!=memo[cl].end())return it->second;
 Info I=info(L);bool ok=false;vector<int>lv;for(int s=1;s<I.n;s++)if(I.deg[s]==1)lv.push_back(s);  // v on slot 0 stays (README 27)
 for(int s:lv){Ln R=del(L,1u<<s);if(graceful(R)&&build(R,cl)){ok=true;break;}}
 if(!ok&&cl>0&&I.n>=4)for(size_t i=0;i<lv.size()&&!ok;i++)for(size_t j=0;j<lv.size()&&!ok;j++)if(i!=j&&(cl!=3||i<j)){int p=lv[i],q=lv[j];Ln R=del(L,1u<<p|1u<<q);if(!graceful(R))continue;
   if(cl<3){Ln H=del(L,1u<<q);int D,M;if(!oneband(H,D,M))continue; if(cl==1){int ps=p-(p>q);if(M!=D+1)continue;Info J=info(H);if(J.len[ps]!=D)continue; bool s=true;for(auto&e:H){int d=e.second-e.first;bool own=e.first==ps||e.second==ps;if(!own&&(over(e,1u<<ps)==1)!=(d>D))s=false;}if(!s)continue;}}
   if(build(R,cl))ok=true;}
 memo[cl][k]=ok;return ok;}
const char*CN="TNBA";
void test(const Ln&L){int n=L.size()+1;Info I=info(L);C["lines"]++;C["lines n="+to_string(n)]++;unsigned lm=0;for(int s=0;s<n;s++)if(I.deg[s]==1)lm|=1u<<s;
 vector<unsigned>cl;for(unsigned D=lm;D;D=(D-1)&lm)if(n>2&&clean(L,I,D))cl.push_back(D);
 bool bl[4]={0,0,0,0}; if(n<=NB)for(int c=0;c<4;c++)bl[c]=build(L,c);
 // T4-peelable pairs that are not clean, split by reason
 for(int p=1;p<n;p++)for(int q=1;q<p;q++)if(n>3&&(lm>>p&1)&&(lm>>q&1)){unsigned D=1u<<p|1u<<q;if(!graceful(del(L,D)))continue;C["pairs whose rest is graceful"]++;if(clean(L,I,D)){C["  clean"]++;continue;}int a=min(I.len[p],I.len[q]),b=max(I.len[p],I.len[q]);bool w02=false;for(auto&e:L){int d=e.second-e.first;if(d>a&&d<b&&over(e,D)!=1)w02=true;}
   if(w02)C["  not clean, word has 02"]++;else bad("  not clean, word all 1 (own brackets)",L,to_string(q)+","+to_string(p)); }
 for(unsigned D:cl){int k=__builtin_popcount(D);C["clean sets"]++;C["clean sets size "+to_string(k)]++;if(k<=4&&!(D&1))C["clean sets size<=4, slot 0 not in D"]++;
  Ln R=del(L,D);if(!graceful(R)&&R.size())bad("BAD (a) not graceful",L);
  {vector<pair<int,int>>o;Ln old;for(auto&e:L)if(!(D>>e.first&1)&&!(D>>e.second&1))old.push_back(e);for(size_t i=0;i<R.size();i++)o.push_back({old[i].second-old[i].first,R[i].second-R[i].first});sort(o.begin(),o.end());for(size_t i=1;i<o.size();i++)if(o[i].second<=o[i-1].second)bad("BAD (a) order",L);}
  vector<int>mp;unsigned cp;bool sh;Ln P=clone(L,I,D,mp,cp,false,sh);Info J=info(P);
  if(!graceful(P)){bad("BAD (b)",L,to_string(D));continue;}
  if(D&1)C["v in D"]++;else if(mp[0]!=0)bad("BAD v moved",L);
  if(sh){C["two copies in one gap"]++;first_.emplace("two copies in one gap",str(L)+"| D mask "+to_string(D));vector<int>m2;unsigned c2;bool s2;if(!graceful(clone(L,I,D,m2,c2,true,s2)))C["  wrong order: not graceful"]++;}
  if(!clean(P,J,cp))bad("BAD (c) copies",L);
  if(key(del(P,cp))!=key(L))bad("BAD L'-D'",L);
  for(unsigned E:cl){unsigned F=0;for(int s=0;s<n;s++)if(E>>s&1)F|=1u<<mp[s];C["pairs D,E"]++;if(!clean(P,J,F))bad("BAD (c)",L);
   if(n<=NB&&!(D&1)&&!(E&1)&&n+k<=15){Ln RE=del(L,E),PE=del(P,F);if(RE.size()<1)continue;for(int c=0;c<4;c++)if(build(RE,c)){string t=string(1,CN[c])+" |D|"+(k==1?"=1":k==2?"=2":">2");C["(d) rest kept? class "+t+" cases"]++;if(!build(PE,c))bad("(d) REST LOST class "+t,L,"D "+to_string(D)+" E "+to_string(E));}}}
  // a new set that was not clean before? (converse, not claimed)
  if(n<=NB&&!(D&1)&&n+k<=15)for(int c=0;c<4;c++)if(bl[c]){string t=string(1,CN[c])+" |D|"+(k==1?"=1":k==2?"=2":">2");C["(d) line kept? class "+t+" cases"]++;if(!build(P,c))bad("(d) LINE LOST class "+t,L,"D mask "+to_string(D));}
 }}
int uf[20];int fnd(int x){return uf[x]==x?x:fnd(uf[x]);}
void rec(int n,int d,Ln&L){if(!d){test(L);return;}for(int a=0;a+d<n;a++){int x=fnd(a),y=fnd(a+d);if(x==y)continue;int sv[20];memcpy(sv,uf,sizeof uf);uf[x]=y;L.push_back({a,a+d});rec(n,d-1,L);L.pop_back();memcpy(uf,sv,sizeof uf);}}
int main(int c,char**v){NM=atoi(v[1]);NB=atoi(v[2]);for(int n=3;n<=NM;n++){for(int i=0;i<20;i++)uf[i]=i;Ln L;rec(n,n-1,L);}
 for(auto&p:C)printf("%-55s %lld\n",p.first.c_str(),p.second);puts("first cases:");for(auto&p:first_)printf("%s: %s\n",p.first.c_str(),p.second.c_str());}
