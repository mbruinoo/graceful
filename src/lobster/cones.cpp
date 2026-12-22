// cones R M B NMAX NODELIM H ALPHABET : e.g. cones 4 7 3 16 200000 0 -1,1        (ALPHABET: values of L; "m" = any L >= 1, a free coordinate; ONLY=p1/p2/.. restricts patterns)
// For every pattern of arms with 1..R letters and every s in H: all lines with a gap under every arc, s in H, t in H, start numbers K,L <= B;
// each line gives a cone (start + clean sets of up to 3 leaves + the free end leaves). Marks the grid 0..M of leaf numbers. Prints every cone that adds something.
// Output:  C pattern s t | start | vectors | line     and a summary on stderr:  uncovered points of the full patterns, counting prefixes.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; thread_local mt19937_64 rg{random_device{}()}; typedef vector<int> V; int FIN=getenv("FIN")?1:0;int CAP=getenv("CAP")?1:0;int LIB=getenv("LIB")?1:0;int BIG=getenv("BIG")?atoi(getenv("BIG")):0;int R,M,B,NM,MAXD=3; long long LIM; V H; vector<int> AL; const int ANY=99; mutex mu; long long stp=0; bool inH(int x){for(int h:H)if(h==x)return true;return false;}
struct Grid{int d;int sz;vector<char>g;V mul;long long left;Grid(){}Grid(int d_):d(d_){sz=1;for(int i=0;i<d;i++){mul.push_back(sz);sz*=M+1;}g.assign(sz,0);left=sz;}
 // returns number of new points
 int mark(const V&b,const vector<V>&G){static thread_local vector<int>st;static thread_local vector<char>vis;for(int i=0;i<d;i++)if(b[i]>M)return 0;vis.assign(sz,0);st.clear();int o=0;for(int i=0;i<d;i++)o+=b[i]*mul[i];st.push_back(o);vis[o]=1;int nw=0;while(st.size()){int x=st.back();st.pop_back();if(!g[x])nw++,g[x]=1;for(auto&v:G){int y=x;bool ok=true;for(int i=0;i<d;i++)if(v[i]){if(x/mul[i]%(M+1)+v[i]>M){ok=false;break;}y+=v[i]*mul[i];}if(ok&&!vis[y]){vis[y]=1;st.push_back(y);}}}left-=nw;return nw;}};
struct Pat{V p;V ck,cl;int d=0;map<int,Grid>g;set<string>seen;vector<string>out;};
bool within(const vector<V>&G,V r,size_t i){bool z=true;for(int x:r){if(x<0)return false;if(x)z=false;}if(z)return true;if(i==G.size())return false;while(1){if(within(G,r,i+1))return true;for(size_t j=0;j<r.size();j++)if((r[j]-=G[i][j])<0)return false;}}
struct Hole{int z=0;V p,x;atomic<int>got{0};int s;};
struct E{Hole*hl=nullptr;Pat*P;int k,m=0,na=0,nb=0,x1,xk;int par[64],sd[64],tp[64],gr[64],at[64],pos[2][64];long long nodes=0;V K,L;
 void init(){memset(at,0,sizeof at);int px=-1;for(int i=0;i<k;i++){int x=m++;tp[x]=0;gr[x]=i;par[x]=px;sd[x]=i%2;if(!i)x1=x;xk=x;px=x;for(int j=0;j<K[i];j++){tp[m]=2;par[m]=x;sd[m]=1-i%2;gr[m]=i;m++;}
   if(L[i]>=0){int y=m++;tp[y]=1;gr[y]=i;par[y]=x;sd[y]=1-i%2;for(int j=0;j<L[i];j++){tp[m]=3;par[m]=y;sd[m]=i%2;gr[m]=i;m++;}}}for(int i=0;i<m;i++)(sd[i]?nb:na)++;memset(pos,-1,sizeof pos);}
 int co(int y){return tp[y]==2?P->ck[gr[y]]:P->cl[gr[y]];}
 void leaf(){int s=na-at[x1],t=at[xk]-1;int zz=0;if(CAP){if(s||na<2)return;int z=pos[0][na-1];if(tp[z]>1)return;zz=1+2*gr[z]+tp[z];if(hl&&hl->z&&zz!=hl->z)return;}V lv;for(int y=1;y<m;y++)if(tp[y]>=2&&co(y)>=0){if(sd[y]==0&&at[y]>at[x1])continue;if(!FIN&&sd[y]==sd[xk]&&at[y]<at[xk])continue;lv.push_back(y);}
   // for each arc: mask of candidate leaves under it, mask of candidate leaf arcs shorter
   int q=lv.size();vector<unsigned long long>U(m),S(m);for(int v=1;v<m;v++){int u=par[v],len=at[u]+at[v]-1;for(int i=0;i<q;i++){int y=lv[i];int o=sd[u]==sd[y]?u:v;if(at[y]<at[o])U[v]|=1ull<<i;if(at[y]+at[par[y]]-1<len)S[v]|=1ull<<i;}}
   set<V>vs;auto chk=[&](unsigned long long D){for(int v=1;v<m;v++)if(__builtin_popcountll(U[v]&D)!=__builtin_popcountll(S[v]&D))return;V w(P->d,0);for(int i=0;i<q;i++)if(D>>i&1)w[co(lv[i])]++;vs.insert(w);};
   for(int i=0;i<q;i++){chk(1ull<<i);for(int j=i+1;j<q;j++){chk(1ull<<i|1ull<<j);if(MAXD>2)for(int l=j+1;l<q;l++)chk(1ull<<i|1ull<<j|1ull<<l);}}
   if(!s){V w(P->d,0);w[P->ck[0]]=1;vs.insert(w);}if(!t){V w(P->d,0);w[P->ck[k-1]]=1;vs.insert(w);}
   V b(P->d,0);for(int i=0;i<k;i++){b[P->ck[i]]=K[i];if(P->cl[i]>=0)b[P->cl[i]]=L[i]-1;}
   lock_guard<mutex>lk(mu);string key=to_string(s)+"|"+to_string(zz)+"/"+to_string(t)+"|";for(int x:b)key+=to_string(x)+",";vector<V>G;for(auto&w:vs){key+="|";for(int x:w)key+=to_string(x)+",";G.push_back(w);}if(!P->seen.insert(key).second)return;
   if(hl){V r(P->d);for(int i=0;i<P->d;i++){r[i]=hl->x[i]-b[i];if(r[i]<0){return;}}vector<V>G2;for(auto&w:G)if(accumulate(w.begin(),w.end(),0)>0)G2.push_back(w);bool grow=true;if(BIG)for(int i=0;i<P->d;i++)if(hl->x[i]>=BIG){bool z=false;for(auto&w:G2){bool pure=w[i]>0;for(int j=0;j<P->d;j++)if(j!=i&&w[j]&&hl->x[j]<BIG)pure=false;z|=pure;}grow&=z;}if(!grow||!within(G2,r,0)){P->seen.erase(key);return;}hl->got++;}
   else{int gk=LIB?s*100+t+10000*zz:s;auto it=P->g.find(gk);if(it==P->g.end())it=P->g.emplace(gk,Grid(P->d)).first;if(!it->second.mark(b,G))return;}
   string o="C ";for(int z:P->p)o+=(z==ANY?string("m"):to_string(z))+",";o.back()=' ';o+=to_string(s)+" "+(FIN?string("-1"):to_string(t))+" |";for(int i=0;i<k;i++)o+=" "+to_string(K[i])+" "+to_string(L[i]);o+=" |";for(auto&w:G){o+=" ";for(int x:w)o+=to_string(x)+",";o.pop_back();}o+=" |";static const char*N[]={"x","y","k","l"};for(int i=na;i;i--)o+=string(" ")+N[tp[pos[0][i]]]+to_string(gr[pos[0][i]]+1);o+=" /";for(int i=1;i<=nb;i++)o+=string(" ")+N[tp[pos[1][i]]]+to_string(gr[pos[1][i]]+1);P->out.push_back(o);}
 bool fl(int v){return tp[v]<2||!(tp[v-1]==tp[v]&&par[v-1]==par[v]&&!at[v-1]);}
 bool fits(int v,int d){if(CAP&&sd[v]==0&&d==na-1&&tp[v]>1)return false;if(CAP&&v==x1&&d!=na)return false;if(v==x1&&!inH(na-d))return false;if(!FIN&&v==xk&&!inH(d-1))return false;return true;}
 void put(int v,int d){pos[sd[v]][d]=v;at[v]=d;}void rem(int v){pos[sd[v]][at[v]]=-1;at[v]=0;}
 void gor(int len){if(++nodes>LIM)return;if(!len){leaf();return;}array<int,4>c[700];int q=0;for(int p=max(1,len+1-nb);p<=min(na,len);p++){int d=len+1-p,u=pos[0][p],v=pos[1][d];
   if(u>=0&&v>=0){if(par[u]==v||par[v]==u)c[q++]={-1,0,0,0};}
   else if(u>=0||v>=0){int z=u>=0?u:v,S=u>=0?1:0,e=u>=0?d:p;for(int w=0;w<m;w++)if(!at[w]&&sd[w]==S&&(par[w]==z||par[z]==w)&&fl(w)&&fits(w,e))c[q++]={w,e,-1,0};}
   else for(int w=1;w<m;w++)if(!at[w]&&!at[par[w]]&&fl(w)&&q<690){int a=sd[w]?par[w]:w,b=sd[w]?w:par[w];if(fits(a,p)&&fits(b,d))c[q++]={a,p,b,d};}}
  shuffle(c,c+q,rg);for(int i=0;i<q&&nodes<=LIM;i++){auto&x=c[i];if(x[0]<0)gor(len-1);else{put(x[0],x[1]);if(x[2]>=0)put(x[2],x[3]);gor(len-1);rem(x[0]);if(x[2]>=0)rem(x[2]);}}}
 void go(int len){if(++nodes>LIM)return;if(!len){leaf();return;}for(int p=max(1,len+1-nb);p<=min(na,len);p++){int q=len+1-p,u=pos[0][p],v=pos[1][q];
   if(u>=0&&v>=0){if(par[u]==v||par[v]==u)go(len-1);}
   else if(u>=0||v>=0){int z=u>=0?u:v,S=u>=0?1:0,d=u>=0?q:p;for(int w=0;w<m;w++)if(!at[w]&&sd[w]==S&&(par[w]==z||par[z]==w)&&fl(w)&&fits(w,d)){put(w,d);go(len-1);rem(w);}}
   else for(int w=1;w<m;w++)if(!at[w]&&!at[par[w]]&&fl(w)){int a=sd[w]?par[w]:w,b=sd[w]?w:par[w];if(fits(a,p)&&fits(b,q)){put(a,p);put(b,q);go(len-1);rem(a);rem(b);}}}}};
int main(int c,char**v){R=atoi(v[1]);M=atoi(v[2]);B=atoi(v[3]);NM=atoi(v[4]);LIM=atoll(v[5]);{istringstream i(v[6]);string z;while(getline(i,z,','))H.push_back(stoi(z));}{istringstream i(v[7]);string z;while(getline(i,z,','))AL.push_back(z=="m"?ANY:stoi(z));}
 if(getenv("MAXD"))MAXD=atoi(getenv("MAXD"));double PT=getenv("PT")?atof(getenv("PT")):1e9;double TL=getenv("TL")?atof(getenv("TL")):50;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<Pat*>P;map<V,Pat*>IX;for(int r=1;r<=R;r++){V w(r,0);while(1){Pat*q=new Pat;for(int z:w)q->p.push_back(AL[z]);for(int z:w)q->ck.push_back(q->d++),q->cl.push_back(AL[z]==ANY?q->d++:-1);P.push_back(q);IX[q->p]=q;int i=r-1;while(i>=0&&++w[i]==(int)AL.size())w[i--]=0;if(i<0)break;}}
 if(getenv("HOLES")){ // file of  s pattern x1 x2 ... : for each, random lines until a cone holds the point
   vector<Hole*>Q;ifstream f(getenv("HOLES"));string l;while(getline(f,l)){istringstream i(l);Hole*h=new Hole;string p;i>>h->s>>p;istringstream j(p);string z;while(getline(j,z,','))h->p.push_back(z=="m"?ANY:stoi(z));string w;while(i>>w){if(w[0]=='Z')h->z=stoi(w.substr(1));else h->x.push_back(stoi(w));}Q.push_back(h);}
   double PH=getenv("PH")?atof(getenv("PH")):2;int WANT=getenv("WANT")?atoi(getenv("WANT")):2;int N2=getenv("N2")?atoi(getenv("N2")):30;atomic<size_t>nx{0};
   auto jb=[&]{for(size_t i;(i=nx++)<Q.size();){Hole*h=Q[i];double te=el()+PH;while(el()<te&&h->got<WANT){int r=min((int)h->p.size(),2+(int)(rg()%(R-1)));Pat*q=IX[V(h->p.begin(),h->p.begin()+r)];V b(q->d);for(int i=0;i<q->d;i++){int x=h->x[i],c=rg()%6;b[i]=c<2?x:c==2?max(0,x-(int)(rg()%4)):c==3?min(x,(int)(rg()%4)):c==4?min(x,x%2+2*(int)(rg()%2)):rg()%(x+1);}
      if(h->s==0&&rg()%3)b[0]=rg()%(min(1,b[0])+1);if(inH(0)&&rg()%3){int e=q->ck[r-1];b[e]=rg()%(min(2,b[e])+1);}
      E e;e.hl=h;e.P=q;e.k=r;int n=0;for(int j=0;j<r;j++){e.K.push_back(b[q->ck[j]]),e.L.push_back(q->p[j]==ANY?1+b[q->cl[j]]:q->p[j]);n+=1+e.K[j]+(e.L[j]>=0?1+e.L[j]:0);}if(n>N2)continue;e.init();if(e.m==1)continue;for(int z=0;z<4;z++){e.nodes=0;e.gor(e.m-1);memset(e.at,0,sizeof e.at);memset(e.pos,-1,sizeof e.pos);}}}};
   vector<thread>T;for(int i=0;i<4;i++)T.emplace_back(jb);for(auto&t:T)t.join();for(auto q:P)for(auto&o:q->out)puts(o.c_str());int g=0;for(auto h:Q)g+=h->got>0;fprintf(stderr,"holes %zu filled %d\n",Q.size(),g);return 0;}
 set<string>only;if(getenv("ONLY")){istringstream i(getenv("ONLY"));string z;while(getline(i,z,'/'))only.insert(z);}
 // short patterns first; a point already served by a prefix is marked as done, a start s with nothing left is dropped
 bool late=false;atomic<long long>todo{0};for(int r=1;r<=R;r++){vector<Pat*>Q;for(auto q:P)if((int)q->p.size()==r&&(!FIN||r==R)){string z;for(int a:q->p)z+=(z.size()?",":"")+(a==ANY?string("m"):to_string(a));if(only.empty()||only.count(z))Q.push_back(q);}atomic<size_t>nx{0};
 auto job=[&]{for(size_t i;(i=nx++)<Q.size();){Pat*q=Q[i];int k=r;V act;if(LIB)act=H;else for(int s:H){auto&F=q->g.emplace(s,Grid(q->d)).first->second;if(r>1&&!FIN){Pat*z=IX[V(q->p.begin(),q->p.end()-1)];auto&Z=z->g.find(s)->second;for(int x=0;x<F.sz;x++){int o=x%Z.sz;if(Z.g[o]&&!F.g[x])F.g[x]=1,F.left--;}}if(F.left)act.push_back(s);}
   if(act.empty())continue;vector<pair<int,V>>W;int nc=q->d;V b(nc,0);while(1){int n=0;for(int j=0;j<k;j++)n+=1+b[q->ck[j]]+(q->p[j]==ANY?2+b[q->cl[j]]:q->p[j]>=0?1+q->p[j]:0);if(n<=NM)W.push_back({n,b});int j=nc-1;while(j>=0&&++b[j]>B)b[j--]=0;if(j<0)break;}
   sort(W.begin(),W.end());double t1=el();for(auto&w:W){bool any=LIB;if(!LIB)for(int s:act)if(q->g[s].left)any=true;if(!any)break;if(el()>TL||el()-t1>PT){late=true;break;}E e;e.P=q;e.k=k;for(int j=0;j<k;j++)e.K.push_back(w.second[q->ck[j]]),e.L.push_back(q->p[j]==ANY?1+w.second[q->cl[j]]:q->p[j]);e.init();
     if(e.m==1){if(inH(0)){e.put(0,1);e.leaf();}}else e.go(e.m-1);if(e.nodes>LIM){stp++;}}
   }};vector<thread>T;for(int i=0;i<4;i++)T.emplace_back(job);for(auto&t:T)t.join();}
 // hole-directed random search
 double RT=getenv("RT")?atof(getenv("RT")):0;int N2=getenv("N2")?atoi(getenv("N2")):28;long long L2=getenv("L2")?atoll(getenv("L2")):3000;double t2=el();
 while(el()-t2<RT){struct Ho{Pat*q;int s;V x;};vector<Ho>ho;for(int r=FIN?R:2;r<=R;r++)for(auto q:P)if((int)q->p.size()==r)for(int s:H){auto&F=q->g[s];auto&Z=IX[V(q->p.begin(),q->p.end()-1)]->g[s];if(!FIN&&!Z.left){F.left=0;fill(F.g.begin(),F.g.end(),1);continue;}for(int x=0;x<F.sz;x++)if(!FIN&&Z.g[x%Z.sz]&&!F.g[x])F.g[x]=1,F.left--;
     if(r==R&&F.left)for(int x=0;x<F.sz;x++)if(!F.g[x]){V e;for(int i=0;i<q->d;i++)e.push_back(x/F.mul[i]%(M+1));ho.push_back({q,s,e});}}
   if(ho.empty())break;double te=el()+min(2.0,RT-(el()-t2));LIM=L2;auto jb=[&]{while(el()<te){auto&h=ho[rg()%ho.size()];int r=FIN?R:2+rg()%(R-1);Pat*q=IX[V(h.q->p.begin(),h.q->p.begin()+r)];V b(q->d);int n=0;for(int i=0;i<q->d;i++){int x=h.x[i];int c=rg()%4;b[i]=c<2?x:c==2?max(0,x-(int)(rg()%4)):rg()%(x+1);}
      if(H.size()==1&&H[0]==0){if(rg()%3)b[q->ck[0]]=rg()%(min(1,b[q->ck[0]])+1);if(rg()%3)b[q->ck[r-1]]=rg()%(min(2,b[q->ck[r-1]])+1);}
      E e;e.P=q;e.k=r;for(int j=0;j<r;j++)e.K.push_back(b[q->ck[j]]),e.L.push_back(q->p[j]==ANY?1+b[q->cl[j]]:q->p[j]);for(int j=0;j<r;j++)n+=1+e.K[j]+(e.L[j]>=0?1+e.L[j]:0);if(n>N2)continue;e.init();for(int z=0;z<5;z++){e.nodes=0;e.gor(e.m-1);memset(e.at,0,sizeof e.at);memset(e.pos,-1,sizeof e.pos);}}};
   vector<thread>T;for(int i=0;i<4;i++)T.emplace_back(jb);for(auto&t:T)t.join();if(getenv("VERB"))fprintf(stderr,"%.0f holes %zu\n",el(),ho.size());}
 for(auto q:P)for(auto&o:q->out)puts(o.c_str());
 if(LIB){fprintf(stderr,"stopped %lld %s time %.0f\n",stp,late?"LATE":"",el());return 0;}
 long long bad=0,badp=0,tot=0;fprintf(stderr,"stopped %lld %s time %.0f\n",stp,late?"LATE":"",el());
 for(auto q:P)if((int)q->p.size()==R)for(int s:H){Grid&F=q->g.find(s)->second;
   long long u=0;V ex;int bs=1e9;for(int x=0;x<F.sz;x++)if(!F.g[x]){u++;int sm=0;V e;for(int i=0;i<q->d;i++){e.push_back(x/F.mul[i]%(M+1));sm+=e.back();}if(sm<bs)bs=sm,ex=e;}tot++;if(u){badp++;bad+=u;string o;for(int z:q->p)o+=(z==ANY?string("m"):to_string(z))+",";if(badp<=(getenv("SHOW")?atoi(getenv("SHOW")):12)){fprintf(stderr,"  s=%d [%s] uncovered %lld of %d, least",s,o.c_str(),u,F.sz);for(int z:ex)fprintf(stderr," %d",z);fputs("\n",stderr);if(getenv("ALLU")){int c=0;for(int x=0;x<F.sz&&c<60;x++)if(!F.g[x]){c++;fputs("(",stderr);for(int i=0;i<q->d;i++)fprintf(stderr,"%d",x/F.mul[i]%(M+1));fputs(")",stderr);}fputs("\n",stderr);}}}}
 fprintf(stderr,"SUMMARY R%d H%s alphabet %s: start/pattern pairs %lld, open %lld, uncovered points %lld\n",R,v[6],v[7],tot,badp,bad);}
