// (2),(3): my own reading of table.txt / direct.txt, closure and whole trees.   ./closureB DIR BRUTE BUILD
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; const string AL="0LPC"; int SZ(char c){return c=='0'?1:c=='L'?2:c=='P'?3:4;}
// Global node order of a word: per letter spine node then what hangs (near, then far / two leaves); caps last: left, right.
struct T{int n;vector<pair<int,int>>e;V spine;int lc,rc;};
T tree(const string&w,bool L,bool R){T t;t.n=0;t.lc=t.rc=-1;for(char c:w){int s=t.n++;if(!t.spine.empty())t.e.push_back({t.spine.back(),s});t.spine.push_back(s);
  if(c!='0'){int a=t.n++;t.e.push_back({s,a});for(int i=0;i<(c=='P'?1:c=='C'?2:0);i++)t.e.push_back({a,t.n++});}}
 if(L){t.lc=t.n++;t.e.push_back({t.spine[0],t.lc});}if(R){t.rc=t.n++;t.e.push_back({t.spine.back(),t.rc});}return t;}
V sides(const T&t){V c(t.n,-1);vector<V>g(t.n);for(auto&p:t.e){g[p.first].push_back(p.second);g[p.second].push_back(p.first);}V q{t.spine[0]};c[q[0]]=0;for(size_t i=0;i<q.size();i++)for(int y:g[q[i]])if(c[y]<0){c[y]=1-c[q[i]];q.push_back(y);}assert((int)q.size()==t.n);return c;}
struct R{string w;int a,b;V p;}; const int S=4,F=5; vector<R> rows; map<string,V> byw; map<string,V> direct;
bool okrow(const R&r){T t=tree(r.w,r.a==S,r.b==F);if((int)r.p.size()!=t.n)return 0;V c=sides(t);int sz[2]={0,0};for(int x:c)sz[x]++;set<pair<int,int>>u;for(int i=0;i<t.n;i++){if(r.p[i]<0||r.p[i]>=sz[c[i]])return 0;u.insert({c[i],r.p[i]});}
 if((int)u.size()!=t.n)return 0;set<int>s;for(auto&e:t.e)s.insert(r.p[e.first]+r.p[e.second]);if((int)s.size()!=t.n-1||(t.n>1&&(*s.begin()!=0||*s.rbegin()!=t.n-2)))return 0;
 if(r.a!=S&&r.p[t.spine[0]]!=r.a)return 0;if(r.b!=F){int z=t.spine.back();if(r.p[z]!=sz[c[z]]-1-r.b)return 0;}return 1;}
void load(string f,bool d){ifstream in(f);string l;int bad=0,n=0;while(getline(in,l)){if(l.empty()||l[0]=='#')continue;istringstream s(l);R r;string a,b;s>>r.w>>a>>b;r.a=a=="S"?S:stoi(a);r.b=b=="F"?F:stoi(b);int x;while(s>>x)r.p.push_back(x);n++;
  { // file order: all spine nodes, then what hangs on each, then the caps -> my order: letter by letter
   V o,&p=r.p;size_t h=r.w.size();for(size_t i=0;i<r.w.size();i++){o.push_back(p.at(i));for(int j=1;j<SZ(r.w[i]);j++)o.push_back(p.at(h++));}while(h<p.size())o.push_back(p[h++]);p=o;}
  if(!okrow(r)){bad++;cout<<"BAD "<<l<<"\n";}
  if(d)direct[r.w]=r.p;else{byw[r.w].push_back(rows.size());rows.push_back(r);}}cout<<f.substr(f.rfind('/')+1)<<": "<<n<<" lines, "<<bad<<" bad\n";}
// Direct test of one word: mask[i] = exits reached after i letters (bit S at 0).
struct Run{vector<int>m;vector<array<int,6>>from;bool served;int last;};
Run run(const string&w){int n=w.size();Run r;r.m.assign(n+1,0);r.from.resize(n+1);r.m[0]=1<<S;for(int i=1;i<=n;i++)for(int l=1;l<=7&&l<=i;l++){auto it=byw.find(w.substr(i-l,l));if(it==byw.end())continue;for(int k:it->second)if(r.m[i-l]>>rows[k].a&1&&!(r.m[i]>>rows[k].b&1)&&(rows[k].b!=F||1)){r.m[i]|=1<<rows[k].b;r.from[i][rows[k].b]=k;}}
 r.last=r.m[n]>>F&1?F:0;r.served=(r.m[n]>>F&1)||(r.m[n]&1);return r;}
bool good(const string&w,const V&lab){T t=tree(w,1,1);if((int)lab.size()!=t.n)return 0;vector<char>u(t.n,0),d(t.n,0);for(int x:lab){if(x<0||x>=t.n||u[x])return 0;u[x]=1;}int lo=-1,hi=t.n;for(auto&e:t.e){int a=lab[e.first],b=lab[e.second];if(a>b)swap(a,b);if(d[b-a]||a==b)return 0;d[b-a]=1;lo=max(lo,a);hi=min(hi,b);}return lo<hi&&(int)t.e.size()==t.n-1;}
V build(const string&w){Run r=run(w);T g=tree(w,1,1);if(!r.served){auto it=direct.find(w);string z=w;bool rev=0;if(it==direct.end()){reverse(z.begin(),z.end());it=direct.find(z);rev=1;}if(it==direct.end())return{};
  T t=tree(z,1,1);V c=sides(t);int k=0;for(int x:c)k+=x==0;V lab(t.n);for(int i=0;i<t.n;i++)lab[i]=c[i]?k+it->second[i]:k-1-it->second[i];if(!rev)return lab;
  V start(z.size()),out(t.n);int q=0;for(size_t i=0;i<z.size();i++){start[i]=q;q+=SZ(z[i]);}q=0;for(size_t i=0;i<w.size();i++){int s=start[z.size()-1-i];for(int j=0;j<SZ(w[i]);j++)out[q++]=lab[s+j];}out[q]=lab[t.rc];out[q+1]=lab[t.lc];return out;}
 V ch;int i=w.size(),x=r.last;while(i>0){int k=r.from[i][x];ch.push_back(k);i-=rows[k].w.size();x=rows[k].a;}reverse(ch.begin(),ch.end());
 V lab(g.n,-1);int off=0,I=0,ex=-1;bool exlow=0;
 for(int k:ch){R&q=rows[k];T t=tree(q.w,q.a==S,q.b==F);V c=sides(t);int D=0;for(int y:c)D+=y;V id(t.n);int core=0;for(char h:q.w)core+=SZ(h);for(int j=0;j<core;j++)id[j]=off+j;if(t.lc>=0)id[t.lc]=g.lc;if(t.rc>=0)id[t.rc]=g.rc;
  if(I&&!exlow)for(int&y:lab)if(y>=0)y=I-1-y; if(I)assert(lab[ex]==q.a);
  for(int&y:lab)if(y>=0)y+=D;for(int j=0;j<t.n;j++)lab[id[j]]=c[j]?D-1-q.p[j]:D+I+q.p[j];
  off+=core;I+=t.n;ex=off-SZ(q.w.back());exlow=c[t.spine.back()]==1;}
 if(r.last!=F){int v=exlow?lab[ex]:I-1-lab[ex];assert(v==0);if(!exlow)for(int&y:lab)if(y>=0)y=I-1-y;lab[g.rc]=I;}return lab;}
bool family(const string&w){if(w.size()%2==0)return 0;for(size_t i=0;i<w.size();i++)if(w[i]!=(i%2?'P':'0'))return 0;return (w.size()/2)%2==1;}
int main(int c,char**v){string D=v[1];load(D+"/table.txt",0);load(D+"/direct.txt",1);int BR=atoi(v[2]),BU=atoi(v[3]);
 // closure: state = last <=6 letters and exit masks at the last <=7 cuts, NOTHING dropped
 typedef pair<string,V> St;map<St,int>id;vector<St>q;vector<array<int,4>>to;vector<char>serv;vector<int>par,pl;
 auto get=[&](St s,bool sv,int p,int l){auto it=id.find(s);if(it!=id.end()){assert(serv[it->second]==sv);return it->second;}int k=q.size();id[s]=k;q.push_back(s);serv.push_back(sv);par.push_back(p);pl.push_back(l);return k;};
 get({"",{1<<S}},1,-1,-1); // F and 0 are kept in the mask, so served is a function of the state
 for(size_t i=0;i<q.size();i++){array<int,4>a;for(int l=0;l<4;l++){St s=q[i];s.first+=AL[l];int L=s.first.size(),m=0;for(int j=1;j<=L&&j<=7;j++){auto it=byw.find(s.first.substr(L-j));if(it!=byw.end())for(int k:it->second)if(s.second[s.second.size()-j]>>rows[k].a&1)m|=1<<rows[k].b;}
   s.second.push_back(m);if(s.first.size()>6){s.first.erase(0,1);s.second.erase(s.second.begin());}a[l]=get(s,(m>>F&1)||(m&1),i,l);}to.push_back(a);}
 int n=q.size();printf("closure: %d raw states\n",n);
 {vector<int>cl(n);int cnt=2;for(int i=0;i<n;i++)cl[i]=serv[i];for(;;){map<array<int,5>,int>M;vector<int>nc(n);for(int i=0;i<n;i++){array<int,5>k{cl[i],cl[to[i][0]],cl[to[i][1]],cl[to[i][2]],cl[to[i][3]]};nc[i]=M.emplace(k,M.size()).first->second;}int z=M.size();cl=nc;if(z==cnt)break;cnt=z;}printf("smallest automaton: %d states\n",cnt);}
 vector<V>bk(n);for(int i=0;i<n;i++)for(int l=0;l<4;l++)bk[to[i][l]].push_back(i);vector<char>live(n,0);V st;for(int i=0;i<n;i++)if(!serv[i])live[i]=1,st.push_back(i);while(!st.empty()){int x=st.back();st.pop_back();for(int y:bk[x])if(!live[y])live[y]=1,st.push_back(y);}
 int nl=0;for(char x:live)nl+=x;printf("live: %d\n",nl);
 // cycles among live states: peel states with no live successor, then those with no live predecessor
 vector<char>on(live);bool ch=1;while(ch){ch=0;for(int i=0;i<n;i++)if(on[i]){bool o=0,p=0;for(int l=0;l<4;l++)o|=on[to[i][l]];for(int y:bk[i])p|=on[y];if(!o||!p)on[i]=0,ch=1;}}
 for(int i=0;i<n;i++)if(on[i]){string w;for(int x=i;par[x]>=0;x=par[x])w+=AL[pl[x]];reverse(w.begin(),w.end());printf("  on/between cycles: first word %s, unserved %d, live next:",w.c_str(),!serv[i]);for(int l=0;l<4;l++)if(live[to[i][l]])printf(" %c%s",AL[l],on[to[i][l]]?"(cycle)":"(LEAVES)");puts("");}
 // all unserved words to 60 letters by walking the live states
 vector<pair<int,string>>cur{{0,""}};V dummy;set<string>uns;int fam=0;for(int L=1;L<=60;L++){vector<pair<int,string>>nx;for(auto&p:cur)for(int l=0;l<4;l++){int y=to[p.first][l];if(live[y]){nx.push_back({y,p.second+AL[l]});if(!serv[y]){string&w=nx.back().second;if(family(w))fam++;else uns.insert(w);}}}cur=nx;}
 printf("unserved to 60 letters: %d family words, %zu others:\n",fam,uns.size());for(auto&w:uns){string z(w.rbegin(),w.rend());printf(" %s%s",w.c_str(),direct.count(w)?"+":direct.count(z)?"+r":"-");}printf("\nwalks still live after 60 letters: %zu, all inside the cycle: %d\n",cur.size(),(int)all_of(cur.begin(),cur.end(),[&](auto&p){return on[p.first];}));
 // brute: every word to BR letters, position by position, against the automaton
 long long tot=0,un=0;for(int L=1;L<=BR;L++)for(long long x=0;x<(1LL<<2*L);x++){string w;int s=0;for(int j=0;j<L;j++){int l=x>>2*j&3;w+=AL[l];s=to[s][l];}bool a=run(w).served;tot++;un+=!a;if(a!=(bool)serv[s]||(!a&&!family(w)&&!uns.count(w))){cout<<"MISMATCH "<<w<<"\n";}}
 printf("brute: %lld words to %d letters, %lld unserved, all as listed unless MISMATCH above\n",tot,BR,un);
 long long b=0,none=0,bad=0;set<string>nb;auto test=[&](const string&w){V l=build(w);if(l.empty()){none++;if(!family(w))nb.insert(w);return;}b++;if(!good(w,l)){bad++;if(bad<9)cout<<"BADTREE "<<w<<"\n";}};
 for(int L=1;L<=BU;L++)for(long long x=0;x<(1LL<<2*L);x++){string w;for(int j=0;j<L;j++)w+=AL[x>>2*j&3];test(w);}
 printf("built all to %d letters: %lld built, %lld bad, %lld not built; not built and not family:",BU,b,bad,none);for(auto&w:nb)printf(" %s",w.c_str());puts("");
 mt19937 g(20261226);b=none=bad=0;nb.clear();int mx=0,mn=1e9;vector<string>U(uns.begin(),uns.end());auto sz=[&](const string&w){int s=2;for(char h:w)s+=SZ(h);return s;};
 int kinds[6]={0};for(int t=0;t<2000;t++){int k=t%6,N=k==5?2000:30+g()%1971;string w;auto rep=[&](string p){while(sz(w)+sz(p)-2<=N)w+=p;};
  if(k==0){int m=1+g()%15;string a;for(int j=0;j<4;j++)if(m>>j&1)a+=AL[j];for(;;){char h=a[g()%a.size()];if(sz(w)+SZ(h)>N)break;w+=h;}}
  if(k==1){string p;int m=1+g()%9;while(m--)p+=AL[g()%4];rep(p);}
  if(k==2){rep("0P");w+="0";w[g()%w.size()]=AL[g()%4];}           // family with one letter changed
  if(k==3){string e=U[g()%U.size()],f=U[g()%U.size()];N-=70;w=e;rep(g()%2?"0P":string(1,AL[g()%4]));w+=f;}// left-over words at both ends
  if(k==4){while(sz(w)<N-60)w+=U[g()%U.size()];}                       // only left-over words
  if(k==5){int j=g()%200;for(int i=0;i<j;i++)w+="0P";w+=AL[g()%4];while(sz(w)+5<=N)w+=(g()%8?"0P":string(1,AL[g()%4]));}
  if(w.empty())w="0";if(sz(w)>2000){puts("too large");continue;}mx=max(mx,sz(w));mn=min(mn,sz(w));kinds[k]++;test(w);}
 printf("2000 long words, %d to %d nodes: %lld built, %lld bad, %lld not built (family), others not built:",mn,mx,b,bad,none);for(auto&w:nb)printf(" %s",w.c_str());printf("\nper kind:");for(int k:kinds)printf(" %d",k);puts("");}
