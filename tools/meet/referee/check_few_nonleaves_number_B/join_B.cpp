// Sections 5.2 to 5.6 as ONE piece, on trees of about a million nodes (the join 5.3 -> 5.4 -> 5.5 -> 5.6).
// Scaled: S = 4096, T = 32S, mu = 80, blocks of 8, three suppliers per window, L = 8, no heavy groups, wider windows.
// Kept: order of steps, both grids, the cut-offs in S and T, one place per component, every end entry a task,
// J even, W > 20JR, shares z and 1-z, windows W/(20J), reverse matching. Copies of a type are spread evenly over the J values.
// Spreading type by type costs a rounding error per type: with pieces of up to 6 nodes (about 610 types) the last bound fails
// (change of depth 108 to 117 > 80); the averaging step of the page has no such term. So pieces have at most 5 nodes here.
// Everything is in DOUBLED units (whole grid = even, half grid = odd). Checks are made on real numbers and lengths.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> vi;
#define CHECK(...) do{ if(!(__VA_ARGS__)){ printf("FAIL line %d: %s\n",__LINE__,#__VA_ARGS__); exit(1);} }while(0)
struct Set{ vector<ll> t; size_t n=0; static const int B=23; Set():t(size_t(1)<<B,LLONG_MIN){}
 size_t h(ll x)const{return (unsigned long long)x*0x9E3779B97F4A7C15ull>>(64-B);}
 bool has(ll x)const{size_t i=h(x);while(t[i]!=LLONG_MIN){if(t[i]==x)return 1;i=(i+1)&(t.size()-1);}return 0;}
 void add(ll x){size_t i=h(x);while(t[i]!=LLONG_MIN){CHECK(t[i]!=x);i=(i+1)&(t.size()-1);}t[i]=x;n++;CHECK(2*n<t.size());}};
mt19937_64 rng; ll rnd(ll a,ll b){return a+(ll)(rng()%(unsigned long long)(b-a+1));}
const ll S=4096,T=32*S,a0=11*S/8,R=3*T/2-2*a0,mu=80,J=200000,W=20*J*R+20*J,P=150*W,b0=P-a0,Q0=b0-a0;
int main(int argc,char**argv){
 int fam=atoi(argv[1]); rng.seed(atoi(argv[2])); int H=atoi(argv[3]);
 // ---- a smaller tree: hubs, and small pendant trees; every leaf is a site
 vi par(1,-1); vector<char> site(1,1);
 auto node=[&](int p,bool s){par.push_back(p);site.push_back(s);return (int)par.size()-1;};
 int nh=fam==0?1:fam==1?12:fam==2?40:25; vi hubs(1,0);
 for(int i=1;i<nh;i++){int p=fam==1?hubs.back():hubs[rnd(0,hubs.size()-1)]; if(fam==3) p=node(p,rnd(0,1)); hubs.push_back(node(p,rnd(0,1)));}
 while((int)par.size()<H){ int p=hubs[rnd(0,nh-1)]; int z=fam==0?1:rnd(1,fam==3?5:4); int first=par.size();
   for(int i=0;i<z;i++) node(i==0?p:(fam==2?(int)par.size()-1:(int)rnd(first,par.size()-1)),0);
   vi deg(z,0); for(int i=1;i<z;i++) deg[par[first+i]-first]++; for(int i=0;i<z;i++) site[first+i]=deg[i]==0||rnd(0,3)>0; }
 int h=par.size(); vector<vi> g(h); vi col(h,0); for(int i=1;i<h;i++){g[i].push_back(par[i]);g[par[i]].push_back(i);col[i]=!col[par[i]];}
 ll c1=0,k=0; for(int i=0;i<h;i++) if(site[i]){k++;c1+=col[i];} int A=2*c1>=k; int vstar=rnd(1,h-1); site[vstar]=1;
 auto good=[&](int v){return site[v]&&col[v]==A&&v!=vstar;};
 int u=-1,w=-1,x=-1; for(int v=0;v<h&&u<0;v++) if(col[v]!=A){vi a; for(int y:g[v]) if(good(y)) a.push_back(y); if(a.size()>1){u=a[0];w=v;x=a[1];}} CHECK(u>=0);
 // ---- numbers (doubled), closed set
 vector<ll> num(h,-1); vector<char> clo(h,0); vi cnt(h,0); Set numb,len; ll closedn=0; int maxnb=0;
 map<ll,pair<int,ll>> prov; // deficit -> (site, leaf number)
 set<ll> leafnum;
 auto put=[&](int v,ll x2){ CHECK(!clo[v]); numb.add(x2); num[v]=x2; clo[v]=1; closedn++; for(int y:g[v]){cnt[y]++; if(clo[y]) len.add(llabs(num[y]-x2));} };
 auto extra=[&](int v){ vi nb; for(int y:g[v]) if(clo[y]) nb.push_back(y); maxnb=max(maxnb,(int)nb.size());
   for(int tr=0;tr<200000;tr++){ ll d=col[v]==A?rnd(140*T/100+1,141*T/100):12*rnd((35*T/100+12)/12,(35*T/100+4800)/12); ll X=2*(P-d); bool o=!numb.has(X);
     for(size_t i=0;o&&i<nb.size();i++){ o=!len.has(llabs(num[nb[i]]-X)); for(size_t j=0;o&&j<i;j++) o=num[nb[i]]+num[nb[j]]!=2*X; }
     if(o){put(v,X);return;} } CHECK(!"no room for an extra node"); };
 auto close=[&](vi seeds){ vi st; for(int v:seeds) for(int y:g[v]) st.push_back(y); while(st.size()){int v=st.back();st.pop_back(); if(!clo[v]&&cnt[v]>=2){extra(v);for(int y:g[v])st.push_back(y);}} };
 put(u,0);put(w,2*P);put(x,2);
 // ---- fixed places
 struct Pl{int hi;ll p;}; vector<Pl> low,high; vector<pair<int,ll>> sup; high.push_back({1,1});
 map<ll,array<vector<ll>,2>> win;
 for(ll s=S;s<=T;s*=2){ auto&a=win[s]; while(a[0].size()<3){ll p=rnd((150*s)/1000+1,160*s/1000-1); p+=(15-p%12)%12; if(p<160*s/1000&&!count(a[0].begin(),a[0].end(),p))a[0].push_back(p);}
   while(a[1].size()<3){ll p=rnd(96*s/1000+1,100*s/1000-1); if(!count(a[1].begin(),a[1].end(),p))a[1].push_back(p);}
   for(int e:{0,1}) sort(a[e].rbegin(),a[e].rend()); for(ll p:a[0])low.push_back({0,p}); for(ll p:a[1])high.push_back({1,p}); }
 for(ll i=-mu;i<=mu;i++){low.push_back({0,a0+i});high.push_back({1,a0-i});}
 int m0=low.size()+high.size();
 // ---- step 2: components of at most L nodes
 const int L=8; { vi sz(h,1); vi rem; for(int v=h-1;v>=0;v--){ if(sz[v]>L){rem.push_back(v);sz[v]=0;} if(v)sz[par[v]]+=sz[v]; } for(int v:rem) if(!clo[v]){extra(v);close({v});} }
 // ---- step 3
 vector<char> seen(h,0); vector<vi> comp; auto comps=[&](){ comp.clear(); fill(seen.begin(),seen.end(),0); for(int v=0;v<h;v++) if(!clo[v]&&!seen[v]&&(v==0||clo[par[v]])){ vi c(1,v);seen[v]=1; for(size_t i=0;i<c.size();i++) for(int y:g[c[i]]) if(!clo[y]&&!seen[y]){seen[y]=1;c.push_back(y);} comp.push_back(c);} };
 comps(); shuffle(comp.begin(),comp.end(),rng); vi A1; vector<pair<ll,int>> A2; int got=0;
 for(auto&c:comp){ if(got==m0)break; vi o; for(int v:c) if(good(v)) o.push_back(v); if(o.empty())continue; int y=o[rnd(0,o.size()-1)]; got++; CHECK(cnt[y]<=1);
   int z=-1; for(int t:g[y]) if(clo[t]) z=t; if(z<0||z==w) A1.push_back(y); else A2.push_back({P-num[z]/2,y}); } CHECK(got==m0);
 map<pair<int,ll>,int> at; at[{0,0}]=u; vi ys; auto give=[&](int y,Pl p){ put(y,p.hi?2*(P-p.p):2*p.p); at[{p.hi,p.p}]=y; ys.push_back(y); };
 vector<Pl> all(low); all.insert(all.end(),high.begin(),high.end()); shuffle(all.begin(),all.end(),rng); for(int y:A1){give(y,all.back());all.pop_back();}
 sort(A2.begin(),A2.end()); vector<Pl> lo,hi; for(auto&p:all)(p.hi?hi:lo).push_back(p); sort(lo.begin(),lo.end(),[](Pl a,Pl b){return a.p>b.p;}); sort(hi.begin(),hi.end(),[](Pl a,Pl b){return a.p<b.p;});
 for(auto&q:A2){ auto&v=hi.empty()||(lo.size()&&rnd(0,1))?lo:hi; give(q.second,v.back()); v.pop_back(); }
 ll before=closedn; close(ys); int nA2=A2.size(); ll stepc=closedn-before;
 // ---- provisional leaves (5.2): deficit -> supplier
 auto leaf=[&](ll def2,int hi,ll p){ int y=at.at({hi,p}); ll q=def2-2*p; ll X=hi?q:2*P-q; CHECK(!numb.has(X)); CHECK(leafnum.insert(X).second); CHECK(llabs(X-num[y])==2*P-def2); prov[def2]={y,X}; };
 for(ll d=1;d<32;d++) if(d!=2) leaf(d,0,0);
 for(ll s=16;s<=T;s*=2) for(int gr=0;gr<2;gr++) for(int half=0;half<2;half++){ vector<ll> js; for(ll d=2*s+gr;d<4*s&&d<=3*T;d+=2) if((d<3*s)==(half==0)) js.push_back(d);
   for(size_t i=0;i<js.size();i++) if(s<S) leaf(js[i],half,half?1:0); else leaf(js[i],half,win[s][half][i*3/js.size()]); }
 ll cancelled=0; for(int v=1;v<h;v++) if(clo[v]&&clo[par[v]]){ ll d=2*P-llabs(num[v]-num[par[v]]); auto it=prov.find(d); if(it!=prov.end()){prov.erase(it);cancelled++;} }
 // ---- lists: in/out, side L/H, depth (doubled)
 Set E[2][2]; auto inp=[&](ll X){ X<P?E[0][0].add(X-2*a0):E[0][1].add(2*b0-X); }; auto outp=[&](ll l){ CHECK(l>0); l<P?E[1][0].add(l):E[1][1].add(2*Q0-l); };
 for(int v=0;v<h;v++) if(clo[v]){inp(num[v]); if(v&&clo[par[v]]) outp(llabs(num[v]-num[par[v]]));}
 vi spent(h,0); for(auto&q:prov){inp(q.second.second);outp(2*P-q.first);spent[q.second.first]+=q.first&1?3:1;}
 for(ll d=-4*a0;d<=2*R;d++) CHECK(E[1][1].has(d)); // every long length once
 // ---- 5.4 tasks
 struct Task{int kind;ll j;}; vector<Task> tk; // 0: input L_j, 1: input H_j, 2: output L_j
 for(int kd=0;kd<3;kd++) for(int gr=0;gr<2;gr++) for(ll d=(kd==2?1:-2*a0);d<=2*R;d++) if((d&1)==gr&&!(kd<2?E[0][kd]:E[1][0]).has(d)) tk.push_back({kd,d});
 for(size_t i=0;i<tk.size();){size_t j=i;while(j<tk.size()&&tk[j].kind==tk[i].kind&&((tk[j].j^tk[i].j)&1)==0)j++;shuffle(tk.begin()+i,tk.begin()+j,rng);i=j;}
 comps(); map<string,vi> byshape,bytype; auto sig=[&](vi&c,vi*task){ map<int,int> id; string s; for(size_t i=0;i<c.size();i++){int v=c[i];id[v]=i; int nb=0;for(int y:g[v]) if(clo[y]) nb=num[y]<P?1:2; int pp=0; for(int y:g[v]) if(!clo[y]&&id.count(y)) pp=id[y]+1;
     s+=char('a'+pp);s+=char('0'+nb);s+=char('0'+site[v]); if(task){int t=(*task)[v];s+=t<0?'-':char('0'+2*tk[t].kind+(tk[t].j&1));}} return s;};
 vi task(h,-1); int mxc=0; for(size_t i=0;i<comp.size();i++){byshape[sig(comp[i],0)].push_back(i);mxc=max(mxc,(int)comp[i].size()); for(int v:comp[i]) CHECK(cnt[v]<=1);} CHECK(mxc<=L);
 size_t nt=0; for(auto&q:byshape) for(int c:q.second) for(int v:comp[c]) if(site[v]&&nt<tk.size()) task[v]=nt++; CHECK(nt==tk.size());
 for(size_t i=0;i<comp.size();i++) bytype[sig(comp[i],&task)].push_back(i);
 // ---- 5.5 placing
 ll dem[2][2]={{0,0},{0,0}}; const ll ww=W/(20*J); long long tries=0,placed=0;
 for(auto&q:bytype){ auto&cs=q.second; shuffle(cs.begin(),cs.end(),rng); double off=(rng()%1000000)/1e6; for(size_t r=0;r<cs.size();r++){ ll i=min<ll>(J-1,(ll)((r+off)/cs.size()*J)); 
   for(int v:comp[cs[r]]){ ll base=col[v]==col[comp[cs[r]][0]]?(2*i+1)*(W/(2*J)):W-(2*i+1)*(W/(2*J));
    for(;;){ tries++; ll t=base+rnd(-ww,ww); ll X=2*(b0-t); vector<pair<int,ll>> in,out; auto I=[&](ll X){X<P?in.push_back({0,X-2*a0}):in.push_back({1,2*b0-X});}; auto O=[&](ll l){l<P?out.push_back({0,l}):out.push_back({1,2*Q0-l});};
     I(X); for(int y:g[v]) if(num[y]>=0) O(llabs(X-num[y])); ll Lf=-1; int tt=task[v];
     if(tt>=0){ ll j=tk[tt].j; if(tk[tt].kind<2){ Lf=tk[tt].kind?2*b0-j:2*a0+j; O(llabs(X-Lf)); } else { Lf=X-j; I(Lf);} }
     bool o=1; for(auto&e:in) o&=!E[0][e.first].has(e.second); for(auto&e:out) o&=!E[1][e.first].has(e.second);
     for(size_t a=0;a<out.size();a++)for(size_t b=0;b<a;b++)o&=out[a]!=out[b]; if(in.size()>1)o&=in[0]!=in[1]; if(!o)continue;
     for(auto&e:in){CHECK(e.second>2*R&&e.second<2*W);E[0][e.first].add(e.second);dem[0][e.second&1]++;} for(auto&e:out){CHECK(e.second>2*R&&e.second<2*W);E[1][e.first].add(e.second);dem[1][e.second&1]++;}
     if(tt>=0){ if(tk[tt].kind<2) inp(Lf); else outp(llabs(Lf-X)); spent[v]+=tk[tt].j&1?3:1; } num[v]=X; placed++; break; } } } }
 CHECK(dem[0][0]==dem[1][0]&&dem[0][1]==dem[1][1]); CHECK(closedn+placed==h);
 for(int e=0;e<2;e++) for(ll d=(e?1:-2*a0);d<=2*R;d++){CHECK(E[e][0].has(d));CHECK(E[e][1].has(d));} // the ends are full
 // ---- 5.6 reverse matching, blocks of 8, equal stretches skipped
 const int BL=8; ll worst=0,blocks=0; for(int gr=0;gr<2;gr++){ vector<ll> ev; for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(ll y:E[a][b].t) if(y!=LLONG_MIN&&y>2*R&&(y&1)==gr) ev.push_back(y); sort(ev.begin(),ev.end());
   struct C{ll d;int s;} c[2]; ll st=2*R+1; if((st&1)!=gr)st++; c[0]=c[1]={st,0}; size_t pe=0; ll end=4*W; if((end&1)!=gr) end++;
   auto norm=[&](int e){while(E[e][c[e].s].has(c[e].d)){ if(c[e].s)c[e].s=0,c[e].d+=2; else c[e].s=1; }}; auto step=[&](int e){ if(c[e].s)c[e].s=0,c[e].d+=2; else c[e].s=1; };
   for(;;){ norm(0);norm(1); if(c[0].d>=end||c[1].d>=end){CHECK(c[0].d==end&&c[1].d==end);break;}
     C b[2][BL]; int n[2]={0,0}; for(int e=0;e<2;e++) while(n[e]<BL){norm(e);if(c[e].d>=end)break;b[e][n[e]++]=c[e];step(e);} CHECK(n[0]==n[1]);
     map<pair<int,ll>,int> use; for(int i=0;i<n[0];i++){ C a=b[0][i],o=b[1][n[0]-1-i]; ll X=a.s?2*b0-a.d:2*a0+a.d, l=o.s?2*Q0-o.d:o.d; bool sw=a.s!=o.s; ll of=(a.s==0?a.d-o.d:o.d-a.d)/2; worst=max(worst,llabs(of)); CHECK(llabs(of)<=mu); CHECK(llabs(X-(sw?2*(b0+of):2*(a0+of)))==l); CHECK(++use[{sw,of}]<=2); }
     blocks++; ll m=max(c[0].d,c[1].d),lo=min(b[0][0].d,b[1][0].d); while(pe<ev.size()&&ev[pe]<lo)pe++; ll nx=pe<ev.size()?ev[pe]:end; ll sk=(min(nx,end)-m-4*BL)/BL; if(sk>0){blocks+=sk;c[0].d+=sk*BL;c[1].d+=sk*BL;} } }
 int ms=*max_element(spent.begin(),spent.end());
 printf("family %d seed %s: h %d, sites %lld, closed %lld (by step 3: %lld), places %d (%d beside an extra node), cancelled leaves %lld, tasks %zu, types %zu, largest component %d, demands %lld+%lld, tries per node %.3f, largest change of depth %lld of %lld. All checks hold.\n",fam,argv[2],h,k,closedn,stepc,m0,nA2,cancelled,tk.size(),bytype.size(),mxc,dem[0][0],dem[0][1],(double)tries/placed,worst,mu);
}
