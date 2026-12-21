// Referee clone_B: base lines, their clones, and all lines of small family trees, from the bare definitions.
// famB bases FILE3 FILE X BD : check base lines, clone them to all a,b <= X, buildability by peeling up to BD dots, coverage
// famB enum KIND j L leaves...   KIND star (any number of stars on c) | hook (a b)   : all graceful lines with v on 0, counts of mark strings
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef vector<pair<int,int>> Ln; typedef unsigned long long u64;
bool graceful(const Ln&L){int n=L.size()+1;V c(n,0);for(auto&e:L){int d=e.second-e.first;if(d<1||d>=n||c[d]++)return 0;}return 1;}
struct T{int n;vector<V>a;V par,len;};
T mk(const Ln&L){T t;t.n=L.size()+1;t.a.resize(t.n);t.par.assign(t.n,-1);t.len.assign(t.n,0);for(auto&e:L){t.a[e.first].push_back(e.second);t.a[e.second].push_back(e.first);}for(int s=0;s<t.n;s++)if(t.a[s].size()==1)t.par[s]=t.a[s][0],t.len[s]=abs(s-t.par[s]);return t;}
bool clean(const Ln&L,const T&t,const V&D){for(auto&e:L){int c=0,r=0;for(int p:D){c+=e.first<p&&p<e.second;r+=t.len[p]<e.second-e.first;}if(c!=r)return 0;}return 1;}
Ln del(const Ln&L,const V&D){auto up=[&](int s){int k=0;for(int p:D)k+=p<s;return s-k;};auto in=[&](int s){return find(D.begin(),D.end(),s)!=D.end();};Ln R;for(auto&e:L)if(!in(e.first)&&!in(e.second))R.push_back({up(e.first),up(e.second)});return R;}
unordered_map<string,char>memo;string key(const Ln&L){string k(L.size()+1,0);for(auto&e:L)k[e.second-e.first]=e.first;return k;}
bool build(const Ln&L){if(L.size()==1)return 1;string k=key(L);auto it=memo.find(k);if(it!=memo.end())return it->second;T t=mk(L);V lv;for(int s=t.n-1;s>0;s--)if(t.a[s].size()==1)lv.push_back(s);bool ok=0;
 for(int s:lv){Ln R=del(L,{s});if(graceful(R)&&build(R)){ok=1;break;}}
 for(size_t i=0;i<lv.size()&&!ok&&t.n>3;i++)for(size_t j=0;j<i&&!ok;j++){Ln R=del(L,{lv[i],lv[j]});if(graceful(R)&&build(R))ok=1;}return memo[k]=ok;}
// shape with root 0: spares, stem length, hubs
string canon(const T&t,int x,int p){vector<string>c;for(int y:t.a[x])if(y!=p)c.push_back(canon(t,y,x));sort(c.begin(),c.end());string s="(";for(auto&z:c)s+=z;return s+")";}
string star(int k){string s="(";while(k--)s+="()";return s+")";}
string srt(vector<string>c){sort(c.begin(),c.end());string s="(";for(auto&z:c)s+=z;return s+")";}
string want(string K,int j,int L,const V&q){vector<string>c;if(K=="hook")c={star(q[0]),srt({string("()"),star(q[1])})};else for(int x:q)c.push_back(star(x));string s=srt(c);for(int i=1;i<L;i++)s="("+s+")";vector<string>r(j,"()");r.push_back(s);return srt(r);}
int nl(const T&t,int h){int k=0;for(int y:t.a[h])k+=y&&t.a[y].size()==1;return k;}
V hubs(const T&t,string K,const V&q){int c=-1,p=0;for(int y:t.a[0])if(t.a[y].size()>1)c=y;while(t.a[c].size()==2){int n=t.a[c][0]==p?t.a[c][1]:t.a[c][0];p=c;c=n;}V h;for(int y:t.a[c])if(y!=p)h.push_back(y);
 if(K=="hook"){int A=-1,d=-1;for(int y:h){bool st=true;for(int z:t.a[y])if(z!=c&&t.a[z].size()>1)st=false;if(st)A=y;else d=y;}int B=-1;for(int z:t.a[d])if(z!=c&&t.a[z].size()>1)B=z;return{A,B,d};}
 sort(h.begin(),h.end());do{bool ok=true;for(size_t i=0;i<h.size();i++)ok&=nl(t,h[i])==q[i];if(ok)return h;}while(next_permutation(h.begin(),h.end()));return{};}
// mark of hub h; sets returned
char mark(const Ln&L,const T&t,int h,bool nb,V&D){V me,all;for(int s=1;s<t.n;s++)if(t.a[s].size()==1){all.push_back(s);if(t.par[s]==h)me.push_back(s);}
 auto ok=[&](V E){if(!clean(L,t,E)||(nb&&!build(del(L,E))))return false;D=E;return true;};
 for(int y:me)if(ok({y}))return 's';for(int y:me)for(int z:me)if(y<z&&ok({y,z}))return 'p';for(int y:me)for(int z:all)if(t.par[z]!=h&&ok({y,z}))return 'c';return '-';}
Ln clone(const Ln&L,const T&t,const V&D,V&mp){vector<pair<int,int>>q;for(int g=0;g<=t.n;g++){auto in=[&](int s){return find(D.begin(),D.end(),s)!=D.end();};if(g&&in(g-1)&&t.par[g-1]<g-1)q.push_back({g-1,1});if(g<t.n&&in(g)&&t.par[g]>g)q.push_back({g,1});if(g<t.n)q.push_back({g,0});}
 mp.assign(t.n,0);map<int,int>cp;for(size_t i=0;i<q.size();i++)if(q[i].second)cp[q[i].first]=i;else mp[q[i].first]=i;Ln R;for(auto&e:L)R.push_back({mp[e.first],mp[e.second]});for(auto&z:cp){int a=z.second,b=mp[t.par[z.first]];R.push_back({min(a,b),max(a,b)});}return R;}
Ln rd(string s){Ln L;replace(s.begin(),s.end(),'-',' ');stringstream i(s);int a,b;while(i>>a>>b)L.push_back({min(a,b),max(a,b)});return L;}
string str(const Ln&L){string s;Ln M=L;sort(M.begin(),M.end());for(auto&e:M)s+=to_string(e.first)+"-"+to_string(e.second)+" ";return s;}
int main(int c,char**v){string mode=v[1];mt19937 rng(7);
 if(mode=="bases"){int X=atoi(v[4]),BD=atoi(v[5]);long long nl2=0,bld=0,badn=0;map<pair<string,int>,set<pair<int,int>>>cov;map<pair<string,int>,int>cnt;string s;ifstream f(v[3]);
  while(getline(f,s)){vector<string>w;stringstream i(s);string z;while(getline(i,z,'\t'))w.push_back(z);string K=w[0];int L=stoi(w[1]),j=stoi(w[2]),a=stoi(w[3]),b=stoi(w[4]);Ln l=rd(w[6]);T t=mk(l);bool nb=L<=4;V q={a,b};
   bool ok=graceful(l)&&canon(t,0,-1)==want(K,j,L,q)&&(!nb||build(l));V h=hubs(t,K,q);string m;vector<V>DD(h.size());for(size_t i=0;i<h.size();i++)m+=mark(l,t,h[i],nb,DD[i]);
   if(m!=w[5]&&a==b&&K=="star"){swap(h[0],h[1]);swap(DD[0],DD[1]);swap(m[0],m[1]);}
   bool bl=build(l);printf("%s L=%d (%d,%d) %s mine %s dots %d %s buildable %d\n",K.c_str(),L,a,b,w[5].c_str(),m.c_str(),t.n,ok&&m==w[5]?"ok":"BAD",bl);cnt[{K,L}]++;
   int sa=m[0]=='s'?1:m[0]=='p'?2:0,sb=m[1]=='s'?1:m[1]=='p'?2:0;
   for(int A=a;A<=X;A+=sa?sa:9999)for(int B=b;B<=X;B+=sb?sb:9999){cov[{K,L}].insert({A,B});if(K=="star")cov[{K,L}].insert({B,A});
     // clone in random order
     int na=sa?(A-a)/sa:0,nb2=sb?(B-b)/sb:0,ns=rng()%3;Ln x=l;V hh=h;vector<V>D=DD;int spares=j;
     while(na+nb2+ns){int r=rng()%(na+nb2+ns);if(r>=na+nb2){x.push_back({0,(int)x.size()+1});spares++;ns--;continue;}int w2=r<na?0:1;(w2?nb2:na)--;V mp;T tx=mk(x);x=clone(x,tx,D[w2],mp);for(int&u:hh)u=mp[u];for(V&d:D)for(int&u:d)u=mp[u];}
     T tx=mk(x);nl2++;bool good=graceful(x)&&canon(tx,0,-1)==want(K,spares,L,{A,B});for(size_t i=0;i<D.size();i++){bool one=false;for(int u:D[i])one|=tx.par[u]==hh[i];good&=one&&clean(x,tx,D[i])&&graceful(del(x,D[i]));}
     if(nb&&tx.n<=BD){bld++;good&=build(x);for(V&d:D)good&=build(del(x,d));if(memo.size()>3000000)memo.clear();}
     if(!good){badn++;printf("BAD clone %d %d: %s\n",A,B,str(x).c_str());}}}
  printf("cloned descendants checked: %lld (buildability, line and every rest, on %lld), bad %lld\n",nl2,bld,badn);
  for(auto&p:cov){printf("%s L=%d: %d lines; a,b <= %d not covered:",p.first.first.c_str(),p.first.second,cnt[p.first],X);int k=0;for(int a=1;a<=X;a++)for(int b=1;b<=X;b++)if(!p.second.count({a,b})&&(p.first.first=="hook"||a<=b)&&k++<14)printf(" (%d,%d)",a,b);printf(" total %d\n",k);}
  ifstream g(v[2]);while(getline(g,s)){string k=s.substr(0,s.find('\t'));Ln l=rd(s.substr(s.find('\t')+1));V q;stringstream i(k);string z;while(getline(i,z,','))q.push_back(stoi(z));T t=mk(l);V h=hubs(t,"star",q);string m;V D;for(int u:h)m+=mark(l,t,u,false,D);printf("three %s %s %s buildable %d\n",k.c_str(),graceful(l)&&canon(t,0,-1)==want("star",1,1,q)?"ok":"BAD",m.c_str(),build(l));}
 } else { string K=v[2];int j=atoi(v[3]),L=atoi(v[4]);V q;for(int i=5;i<c;i++)q.push_back(atoi(v[i]));bool show=getenv("SHOW");
  // internal dots: 0=v, 1..L stem (L = c), then hubs; parent, own leaves
  V par={-1},lf={j};for(int i=1;i<=L;i++)par.push_back(i-1),lf.push_back(0);if(K=="hook"){par.push_back(L);lf.push_back(q[0]);par.push_back(L);lf.push_back(1);par.push_back(L+2);lf.push_back(q[1]);}else for(int x:q)par.push_back(L),lf.push_back(x);
  int I=par.size(),n=I;for(int x:lf)n+=x;V pos(I,-1),us(n,0),ud(n,0);pos[0]=0;us[0]=1;Ln l;set<string>seen;map<string,long long>cg,cb;long long nlines=0,nb=0,srv=0,srvb=0,xs=0,xsb=0,tri=0;map<string,string>ex;
  auto leafdone=[&](){string k=key(l);if(!seen.insert(k).second)return;nlines++;T t=mk(l);V h=hubs(t,K,q);string m,m2;V D;bool bl=build(l);nb+=bl;for(int u:h)m+=mark(l,t,u,false,D);cg[m]++;ex.emplace(m,str(l));if(bl){for(int u:h)m2+=mark(l,t,u,true,D);cb[m2]++;ex.emplace("b"+m2,str(l));}
    // T4 service: a leaf of the hub is out with one other leaf or alone, rest graceful / buildable
    V lv;for(int s=1;s<t.n;s++)if(t.a[s].size()==1)lv.push_back(s);string g4,b4;for(int u:h){bool g=0,b=0;for(int y:lv)if(t.par[y]==u){Ln R=del(l,{y});if(graceful(R)){g=1;b|=build(R);}for(int z:lv)if(z!=y){R=del(l,{y,z});if(graceful(R)){g=1;b|=build(R);}}}g4+=g?'1':'0';b4+=b?'1':'0';}
    cg["T4 "+g4]++;if(bl)cb["T4 "+b4]++;ex.emplace("T4b "+b4+(bl?"":" x"),str(l));
    if(K=="hook"&&(m[0]=='s'||m[0]=='p')){V o;for(int y:lv)if(t.par[y]!=h[0])o.push_back(y);bool B=0,d=0;for(unsigned M=1;M<(1u<<o.size());M++)if(__builtin_popcount(M)<=3){V E;bool hb=0,hd=0;for(size_t i=0;i<o.size();i++)if(M>>i&1){E.push_back(o[i]);hb|=t.par[o[i]]==h[1];hd|=t.par[o[i]]==h[2];}if(clean(l,t,E))B|=hb,d|=hd;}if(B&&d)tri++;}
    if(show)printf("%s %s %s\n",m.c_str(),bl?"B":"-",str(l).c_str());};
  function<void(int)>leaf=[&](int d){while(d>0&&ud[d])d--;if(!d){leafdone();return;}for(int h=0;h<I;h++)if(lf[h])for(int s:{pos[h]-d,pos[h]+d})if(s>=0&&s<n&&!us[s]){us[s]=ud[d]=1;lf[h]--;l.push_back({min(s,pos[h]),max(s,pos[h])});leaf(d-1);l.pop_back();us[s]=ud[d]=0;lf[h]++;}};
  function<void(int)>in=[&](int i){if(i==I){leaf(n-1);return;}for(int s=1;s<n;s++){int d=abs(s-pos[par[i]]);if(us[s]||ud[d])continue;us[s]=ud[d]=1;pos[i]=s;l.push_back({min(s,pos[par[i]]),max(s,pos[par[i]])});in(i+1);l.pop_back();us[s]=ud[d]=0;}};in(1);
  printf("%s j=%d L=%d",K.c_str(),j,L);for(int x:q)printf(" %d",x);printf(" dots %d: lines %lld buildable %lld\n  graceful marks:",n,nlines,nb);for(auto&p:cg)printf(" %s:%lld",p.first.c_str(),p.second);printf("\n  buildable marks:");for(auto&p:cb)printf(" %s:%lld",p.first.c_str(),p.second);if(K=="hook")printf("\n  A own and B,d by clean sets <=3 outside A: %lld",tri);puts("");
  if(getenv("EX"))for(auto&p:ex)printf("   ex %s: %s\n",p.first.c_str(),p.second.c_str());
 }}
