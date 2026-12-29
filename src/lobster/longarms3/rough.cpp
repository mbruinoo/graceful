// rough.cpp: search for "rough labellings" of a skeleton (LONG_ARMS_3.md section 1).
// Skeleton: junctions 0..J-1 joined by J-1 stretches, every junction filled up to 3 with arms. Each stretch is cut into k
// segments, each arm into ka. Blocks = junction points (length 0) and segments, put in an order on a line. Each of the B-1
// boundaries takes one cut edge; an edge fits when its two ends can be mirror images in that boundary. A segment keeps one
// end pinned to the bottom or top of its block; the other may be anywhere in it (away from the rim by the margin).
// usage: rough shape J k ka tries iters seed [len-spread]   shape: path, comb (all arms), bin (balanced), rand
#include "../../../notes/proofs/check_lobster_every_B/lib.h"
struct Sk{int J;vector<pair<int,int>>E;}; 
static mt19937 rng;static double U01(){return (rng()+0.5)/4294967296.0;}
struct Model{int B=0;vector<int>isJ,stretch;vector<double>tot;vector<vector<int>>segs;// per stretch: block ids in order
  struct Ed{int x,xe,y,ye;};vector<Ed>E;};
static Model build(const Sk&s,int k,int ka,double spread){Model m;auto add=[&](int j,int st){m.isJ.push_back(j);m.stretch.push_back(st);return m.B++;};
  for(int j=0;j<s.J;j++)add(1,-1);
  auto chain=[&](int from,int to,int n){int st=m.segs.size();m.segs.push_back({});m.tot.push_back(1+spread*U01());int prev=from,pe=0;for(int i=0;i<n;i++){int b=add(0,st);m.segs[st].push_back(b);m.E.push_back({prev,pe,b,0});prev=b;pe=1;}if(to>=0)m.E.push_back({prev,pe,to,0});};
  vector<int>deg(s.J);for(auto&e:s.E){deg[e.first]++;deg[e.second]++;chain(e.first,e.second,k);}
  for(int j=0;j<s.J;j++)for(int i=deg[j];i<3;i++)chain(j,-1,ka);
  return m;}
struct State{vector<int>ord,lev;/* lev[edge]=boundary index */ vector<double>fr;/*weight per block*/ vector<int>rig,top;};
static double MARGIN=0.08;static vector<double>WT;
static double cost(const Model&m,const State&s,vector<double>&lo,vector<double>&hi,vector<double>*per){
  vector<double>len(m.B,0);for(auto&c:m.segs){double t=0;for(int b:c)t+=s.fr[b];double T=m.tot[m.stretch[c[0]]];for(int b:c)len[b]=T*s.fr[b]/t;}
  vector<int>pos(m.B);double x=0;for(int i=0;i<m.B;i++){int b=s.ord[i];pos[b]=i;lo[b]=x;x+=len[b];hi[b]=x;}
  double C=0;for(size_t e=0;e<m.E.size();e++){auto&ed=m.E[e];int a=ed.x,ae=ed.xe,b=ed.y,be=ed.ye;if(pos[a]>pos[b]){swap(a,b);swap(ae,be);}
    int L=s.lev[e];double l=hi[s.ord[L]];int free_=0;
    auto iv=[&](int c,int end,double&p,double&q){if(m.isJ[c]){p=q=lo[c];return;}if(s.rig[c]==end){p=q=s.top[c]?hi[c]:lo[c];}else{double d=MARGIN*(hi[c]-lo[c]);p=lo[c]+d;q=hi[c]-d;free_++;}};
    double p,q,r,t;iv(a,ae,p,q);iv(b,be,r,t);
    double g=max(0.0,max(l-q,r-l)-min(l-p,t-l));
    if(L<pos[a]||L>=pos[b])g+=0.3+0.02*(L<pos[a]?pos[a]-L:L-pos[b]+1);
    if(!free_&&max(fabs(l-p),fabs(r-l))>1e-9)g+=0.2;
    if(per)(*per)[e]=g;C+=g*(WT.empty()?1:WT[e]);}
  return C;}
static bool solve(const Model&m,int iters,State&s){int nE=m.E.size();assert(nE==m.B-1);
  // start: depth first order of the block tree, levels by sorted midpoints
  vector<vector<int>>adj(m.B);for(auto&e:m.E){adj[e.x].push_back(e.y);adj[e.y].push_back(e.x);}
  s.ord.clear();vector<char>seen(m.B);int root=rng()%m.B;function<void(int)>d=[&](int v){seen[v]=1;s.ord.push_back(v);vector<int>a=adj[v];shuffle(a.begin(),a.end(),rng);for(int u:a)if(!seen[u])d(u);};d(root);
  s.fr.assign(m.B,1);s.rig.assign(m.B,1);s.top.assign(m.B,0);for(int b=0;b<m.B;b++){s.rig[b]=rng()%2;s.top[b]=rng()%2;}
  // arm ends have no edge: pin that end
  vector<int>hasEnd1(m.B);for(auto&e:m.E){if(e.xe==1&&!m.isJ[e.x])hasEnd1[e.x]=1;}
  for(int b=0;b<m.B;b++)if(!m.isJ[b]&&!hasEnd1[b])s.rig[b]=1;
  auto relevel=[&](State&z){vector<int>pos(m.B);for(int i=0;i<m.B;i++)pos[z.ord[i]]=i;vector<pair<int,int>>v;for(int e=0;e<nE;e++)v.push_back({pos[m.E[e].x]+pos[m.E[e].y],e});sort(v.begin(),v.end());z.lev.assign(nE,0);for(int i=0;i<nE;i++)z.lev[v[i].second]=i;};
  relevel(s);vector<double>lo(m.B),hi(m.B),per(nE);WT.assign(nE,1);double C=cost(m,s,lo,hi,&per);double T0=0.3;
  for(int it=0;it<iters;it++){if(C<1e-9)return true;
    if(it%1500==1499){double mx=0;for(int e=0;e<nE;e++){if(per[e]>1e-9)WT[e]+=0.3;mx=max(mx,WT[e]);}if(mx>8)for(auto&w:WT)w=1+(w-1)*0.6;C=cost(m,s,lo,hi,&per);}double T=T0*pow(3e-4/T0,(double)it/iters);State z=s;int mv=rng()%100;
    if(mv<8){int i=rng()%m.B,j=rng()%m.B,len=1+rng()%6;if(i+len<=m.B){vector<int>seg(z.ord.begin()+i,z.ord.begin()+i+len);z.ord.erase(z.ord.begin()+i,z.ord.begin()+i+len);if(rng()%3==0)reverse(seg.begin(),seg.end());j%=z.ord.size()+1;z.ord.insert(z.ord.begin()+j,seg.begin(),seg.end());if(rng()%2)relevel(z);}}
    else if(mv<25){int i=rng()%m.B,j=rng()%2?rng()%m.B:min(m.B-1,max(0,i+(int)(rng()%7)-3));int v=z.ord[i];z.ord.erase(z.ord.begin()+i);z.ord.insert(z.ord.begin()+j,v);if(rng()%2)relevel(z);}
    else if(mv<55){ // fix a bad edge: swap its level with another
      int e=rng()%nE;for(int t=0;t<20&&per[e]<1e-9;t++)e=rng()%nE;int f=rng()%nE;if(rng()%2){int want=z.lev[e]+(int)(rng()%5)-2;for(int g=0;g<nE;g++)if(z.lev[g]==want)f=g;}swap(z.lev[e],z.lev[f]);}
    else if(mv<80){int b=rng()%m.B;z.fr[b]=min(6.0,max(0.15,z.fr[b]*exp((U01()-.5)*1.2)));}
    else if(mv<90){int b=rng()%m.B;z.top[b]^=1;}
    else{int b=rng()%m.B;if(hasEnd1[b])z.rig[b]^=1;}
    double D=cost(m,z,lo,hi,0);if(D<C||U01()<exp((C-D)/T)){s=z;C=cost(m,s,lo,hi,&per);}}
  return C<1e-9;}

// ---- realize a rough labelling on a real tree: blocks become lobster words of about len*L nodes; test from the definition
static W balWord(int n){for(;;){W w;while(nodes(w)<n){int r=rng()%10;const char*tk=r<7?"1":r<8?"22":r<9?"00":"33";W z=w+tk;if(z.find("000")!=W::npos)continue;w=z;}
    if(w.size()<12)return w;W md=w.substr(3,w.size()-7);if(md.find_first_not_of("13")!=W::npos&&md.find_first_not_of("20")!=W::npos)return w;}}
static long badPiece;
static bool realize(const Model&m,const State&s,int L,string&why,int&total){
  vector<double>len(m.B,0);for(auto&c:m.segs){double t=0;for(int b:c)t+=s.fr[b];for(int b:c)len[b]=m.tot[m.stretch[c[0]]]*s.fr[b]/t;}
  vector<W>w(m.B);vector<int>first(m.B),n(m.B);
  // one tree: nodes numbered block by block
  vector<int>col0;vector<T>t(m.B);for(int b=0;b<m.B;b++){if(m.isJ[b]){w[b]="0";}else{int want=(int)(len[b]*L);if(want<34){why="block too short";return false;}w[b]=balWord(want);}t[b]=T(w[b]);n[b]=t[b].n;}
  vector<int>off(m.B);int N=0;for(int b=0;b<m.B;b++){off[b]=N;N+=n[b];}total=N;
  vector<pair<int,int>>E;for(int b=0;b<m.B;b++)for(auto&e:t[b].E)E.push_back({off[b]+e.first,off[b]+e.second});
  auto node=[&](int b,int end){return end==0?t[b].sp[0]:t[b].sp.back();};
  for(auto&e:m.E)E.push_back({off[e.x]+node(e.x,e.xe),off[e.y]+node(e.y,e.ye)});
  vector<vector<int>>adj(N);for(auto&e:E){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
  vector<int>col(N,-1);col[0]=0;vector<int>st{0};int seen=1;while(!st.empty()){int v=st.back();st.pop_back();for(int u:adj[v])if(col[u]<0){col[u]=col[v]^1;seen++;st.push_back(u);}}
  if(seen!=N||(int)E.size()!=N-1){why="not a tree";return false;}for(int v=0;v<N;v++)if(adj[v].size()>3){why="degree";return false;}
  // colour of block side 0; places below each block
  vector<int>flip(m.B);for(int b=0;b<m.B;b++)flip[b]=col[off[b]+t[b].sp[0]];
  vector<array<int,2>>below(m.B),size(m.B);vector<int>cum(m.B);{int c[2]={0,0};for(int i=0;i<m.B;i++){int b=s.ord[i];below[b]={c[0],c[1]};size[b]={0,0};for(int k=0;k<2;k++)size[b][k^flip[b]]=t[b].sz[k];c[0]+=size[b][0];c[1]+=size[b][1];cum[i]=c[0]+c[1];}}
  auto colr=[&](int b,int end){return col[off[b]+node(b,end)];};
  // places of the two end spine nodes of each block, chosen edge by edge
  vector<array<int,2>>pl(m.B,{-1,-1});vector<vector<pair<int,int>>>inc(m.B);for(int e=0;e<(int)m.E.size();e++){inc[m.E[e].x].push_back({e,0});inc[m.E[e].y].push_back({e,1});}
  auto segOK=[&](int b){if(m.isJ[b])return true;int p=pl[b][0],q=pl[b][1];auto a=sides(w[b]);int la=(w[b].size()-1)&1;
    if(p>=0&&q>=0)return inD(w[b],p,q)&&!excludedPair(w[b],p,q);return true;};
  auto range=[&](int b,int end,vector<int>&out){int c=colr(b,end),sz=size[b][c];out.clear();if(m.isJ[b]){out={0};return;}
    if(s.rig[b]==end)for(int r=0;r<5&&r<sz;r++)out.push_back(s.top[b]?sz-1-r:r);};
  // order edges so that each new edge touches what is already chosen
  vector<int>eo;{vector<char>vb(m.B),ve(m.E.size());vector<int>q{0};vb[0]=1;for(size_t h=0;h<q.size();h++)for(auto&pr:inc[q[h]]){int e=pr.first;if(ve[e])continue;ve[e]=1;eo.push_back(e);int o=m.E[e].x==q[h]?m.E[e].y:m.E[e].x;if(!vb[o]){vb[o]=1;q.push_back(o);}}}
  long steps=0;function<bool(size_t)>go=[&](size_t i)->bool{if(i==eo.size())return true;if(++steps>2000000)return false;auto&ed=m.E[eo[i]];int a=ed.x,ae=ed.xe,b=ed.y,be=ed.ye;
    int target=cum[s.lev[eo[i]]]-1-below[a][colr(a,ae)]-below[b][colr(b,be)];
    // make (a,ae) the pinned one
    vector<int>ra,rb;range(a,ae,ra);range(b,be,rb);if(ra.empty()){swap(a,b);swap(ae,be);swap(ra,rb);}
    int sb=size[b][colr(b,be)];if(ra.empty()){int l=max(0,target-sb+1),h=min(size[a][colr(a,ae)]-1,target);if(l>h)return false;for(int f:{50,35,65,20,80,7,93}){int p=l+(h-l)*f/100;ra.push_back(p);}}
    for(int p:ra){int q=target-p;if(q<0||q>=sb)continue;if(!rb.empty()&&find(rb.begin(),rb.end(),q)==rb.end())continue;pl[a][ae]=p;pl[b][be]=q;if(segOK(a)&&segOK(b)&&go(i+1))return true;pl[a][ae]=-1;pl[b][be]=-1;}
    return false;};
  if(getenv("DBG")){for(int e=0;e<(int)m.E.size();e++){auto&ed=m.E[e];int a=ed.x,ae=ed.xe,b=ed.y,be=ed.ye;int target=cum[s.lev[e]]-1-below[a][colr(a,ae)]-below[b][colr(b,be)];vector<int>ra,rb;range(a,ae,ra);range(b,be,rb);int sa=size[a][colr(a,ae)],sb=size[b][colr(b,be)];
      bool ok=false;if(!ra.empty())for(int p:ra){int q=target-p;if(q>=0&&q<sb&&(rb.empty()||count(rb.begin(),rb.end(),q)))ok=true;}if(ra.empty())for(int p:rb){int q=target-p;if(q>=0&&q<sa)ok=true;}
      if(!ok)printf("edge %d blocks %d(pos %d,j%d,rig%d) %d(pos %d,j%d,rig%d) lev %d target %d ra %d[%d] rb %d[%d] sizes %d %d\n",e,a,(int)(find(s.ord.begin(),s.ord.end(),a)-s.ord.begin()),m.isJ[a],ra.empty()?-1:ae,b,(int)(find(s.ord.begin(),s.ord.end(),b)-s.ord.begin()),m.isJ[b],rb.empty()?-1:be,s.lev[e],target,(int)ra.size(),ra.empty()?-1:ra[0],(int)rb.size(),rb.empty()?-1:rb[0],sa,sb);}}
  if(!go(0)){why="no places for the cut edges";return false;}
  // label every block, then stack
  vector<int>place(N,-1);for(int b=0;b<m.B;b++){vector<int>lab_;if(m.isJ[b]){lab_={0};}else{int p=pl[b][0],q=pl[b][1];auto a=sides(w[b]);int la=(w[b].size()-1)&1,S[2]={a[0],a[la]};
        vector<int>tryv;if(p>=0&&q>=0)tryv={-1};else for(int d:{5,1,2,3,6,7,0,4})tryv.push_back(d);bool ok=false;
        for(int d:tryv){int pp=p,qq=q;if(d>=0){if(p<0)pp=S[0]-1-d;if(q<0)qq=S[1]-1-d;}if(!inD(w[b],pp,qq)||excludedPair(w[b],pp,qq))continue;for(int r=0;r<30&&!ok;r++){labCalls=0;ok=label(w[b],pp,qq,lab_);}if(ok)break;}
        if(!ok){why="piece not labelled";badPiece++;return false;}}
    for(int v=0;v<n[b];v++){int c=col[off[b]+v];place[off[b]+v]=lab_[v]+below[b][c];}}
  // the definition: each colour gets 0..size-1 once, edge sums 0..N-2 once
  int k[2]={0,0};for(int v=0;v<N;v++)k[col[v]]++;vector<char>a0(k[0]),a1(k[1]),sm(N);for(int v=0;v<N;v++){auto&u=col[v]?a1:a0;if(place[v]<0||place[v]>=(int)u.size()||u[place[v]]){why="places not a bijection";return false;}u[place[v]]=1;}
  for(auto&e:E){int q=place[e.first]+place[e.second];if(q<0||q>N-2||sm[q]){why="edge sum repeated";return false;}sm[q]=1;}return true;}
static Sk shape(const string&n,int J){Sk s{J,{}};if(n=="path")for(int i=1;i<J;i++)s.E.push_back({i-1,i});
  else if(n=="bin")for(int i=1;i<J;i++)s.E.push_back({(i-1)/2,i});
  else if(n=="tri"){int h=J==4?1:J==10?2:3;s.J=1;function<void(int,int)>g=[&](int p,int d){int v=s.J++;s.E.push_back({p,v});if(d<h){g(v,d+1);g(v,d+1);}};for(int i=0;i<3;i++)g(0,1);}
  else{vector<int>d(J);for(int i=1;i<J;i++){int p;do p=rng()%i;while(d[p]>=3);d[p]++;d[i]++;s.E.push_back({p,i});}}return s;}
int main(int c,char**v){string n=v[1];int J=atoi(v[2]),k=atoi(v[3]),ka=atoi(v[4]),tries=atoi(v[5]),iters=atoi(v[6]),seed=atoi(v[7]);double spread=c>8?atof(v[8]):0;
  if(c>9)MARGIN=atof(v[9]);rng.seed(seed);
  Sk s=shape(n,J);Model m=build(s,k,ka,spread);
  if(getenv("LOAD")){ // check a saved certificate: no search; build a real tree from it and test it
    State st;st.fr.assign(m.B,1);st.rig.assign(m.B,1);st.top.assign(m.B,0);st.lev.assign(m.E.size(),-1);vector<double>sum(m.segs.size(),0);
    ifstream f(getenv("LOAD"));string line;size_t ne=0;while(getline(f,line)){istringstream q(line);char t_;q>>t_;if(t_=='B'){int b,j,sg,pin,top;double ln;q>>b>>j>>sg>>ln>>pin>>top;st.ord.push_back(b);if(!j){st.fr[b]=ln;st.rig[b]=pin;st.top[b]=top;sum[sg]+=ln;}}
      else if(t_=='E'){int x,xe,y,ye,lv;q>>x>>xe>>y>>ye>>lv;assert(x==m.E[ne].x&&y==m.E[ne].y&&xe==m.E[ne].xe&&ye==m.E[ne].ye);st.lev[ne++]=lv;}}
    assert((int)st.ord.size()==m.B&&ne==m.E.size());for(size_t i=0;i<sum.size();i++)m.tot[i]=sum[i];
    {vector<int>a=st.lev;sort(a.begin(),a.end());for(size_t i=0;i<a.size();i++)assert(a[i]==(int)i);}
    string why;int tot=0;for(int L:{1500,3000,6000,12000}){if(realize(m,st,L,why,tot)){printf("  %s J=%d seed=%d L=%d: EXACT alpha-labelling checked (%d nodes)\n",n.c_str(),J,seed,L,tot);return 0;}}
    printf("  %s J=%d seed=%d: NOT realized: %s\n",n.c_str(),J,seed,why.c_str());return 2;}
  for(int t=0;t<tries;t++){State st;if(solve(m,iters,st)){printf("%s J=%d k=%d ka=%d spread=%g seed=%d: FOUND at try %d (blocks %d)\n",n.c_str(),J,k,ka,spread,seed,t+1,m.B);fflush(stdout);
      if(getenv("CERT")){FILE*f=fopen(getenv("CERT"),"w");fprintf(f,"# shape %s J=%d k=%d seed=%d spread=%g\n# blocks from bottom to top: block junction(1/0) stretch length-weight pinned-end top(1)/bottom(0)\n",n.c_str(),J,k,seed,spread);
        vector<double>len(m.B,0);for(auto&c:m.segs){double s_=0;for(int b:c)s_+=st.fr[b];for(int b:c)len[b]=m.tot[m.stretch[c[0]]]*st.fr[b]/s_;}
        for(int b:st.ord)fprintf(f,"B %d %d %d %.6f %d %d\n",b,m.isJ[b],m.stretch[b],len[b],m.isJ[b]?-1:st.rig[b],m.isJ[b]?0:st.top[b]);
        fprintf(f,"# cut edges: block end block end boundary (boundary i = above the i-th block from the bottom, from 0)\n");for(size_t e=0;e<m.E.size();e++)fprintf(f,"E %d %d %d %d %d\n",m.E[e].x,m.E[e].xe,m.E[e].y,m.E[e].ye,st.lev[e]);fclose(f);}
      string why;int tot=0;for(int L:{1500,3000,6000,12000}){bool ok=realize(m,st,L,why,tot);printf("  %s J=%d seed=%d L=%d: %s (%d nodes) %s\n",n.c_str(),J,seed,L,ok?"EXACT alpha-labelling checked":"not realized:",tot,ok?"":why.c_str());fflush(stdout);if(ok)return 0;}return 2;}}
  printf("%s J=%d k=%d ka=%d spread=%g seed=%d: none in %d tries (blocks %d)\n",n.c_str(),J,k,ka,spread,seed,tries,m.B);return 1;}
