// build.cpp: LONG_ARMS_7.md. Reads a rough labelling written by make.py, builds a tree of three random mixed stretches with
// n nodes in all, cut where the rough labelling says, labels the pieces, stacks them and tests the whole labelling from
// the definition (made from realize() of ../longarms3/rough.cpp by gen.py).  usage: build cert n seed
#define main rough_main
#include "../longarms3/rough.cpp"
#undef main

static bool realize(const Model&m,const State&s,int L,string&why,int&total,const vector<W>&given,int ab,int ae,double g,int flipAll){
  vector<double>len(m.B,0);for(auto&c:m.segs){double t=0;for(int b:c)t+=s.fr[b];for(int b:c)len[b]=m.tot[m.stretch[c[0]]]*s.fr[b]/t;}
  vector<W>w(m.B);vector<int>first(m.B),n(m.B);
  // one tree: nodes numbered block by block
  vector<int>col0;vector<T>t(m.B);for(int b=0;b<m.B;b++){w[b]=given[b];t[b]=T(w[b]);n[b]=t[b].n;}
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
  int askedColour=col[off[ab]+node(ab,ae)];{int k=0;for(int v=0;v<N;v++)k+=col[v]==askedColour;
    int place_=(int)llround(g*(k-1));pl[ab][ae]=place_-below[ab][askedColour];if(pl[ab][ae]<0||pl[ab][ae]>=size[ab][askedColour]){why="asked place outside its block";return false;}}
  auto segOK=[&](int b){if(m.isJ[b])return true;int p=pl[b][0],q=pl[b][1];auto a=sides(w[b]);int la=(w[b].size()-1)&1;
    if(p>=0&&q>=0)return inD(w[b],p,q)&&!excludedPair(w[b],p,q);return true;};
  auto range=[&](int b,int end,vector<int>&out){int c=colr(b,end),sz=size[b][c];out.clear();if(m.isJ[b]){out={0};return;}
    if(s.rig[b]==end)for(int r=0;r<5&&r<sz;r++)out.push_back(s.top[b]?sz-1-r:r);};
  // order edges so that each new edge touches what is already chosen
  vector<int>eo;{vector<char>vb(m.B),ve(m.E.size());vector<int>q{0};vb[0]=1;for(size_t h=0;h<q.size();h++)for(auto&pr:inc[q[h]]){int e=pr.first;if(ve[e])continue;ve[e]=1;eo.push_back(e);int o=m.E[e].x==q[h]?m.E[e].y:m.E[e].x;if(!vb[o]){vb[o]=1;q.push_back(o);}}}
  long steps=0;function<bool(size_t)>go=[&](size_t i)->bool{if(i==eo.size())return true;if(++steps>20000)return false;auto&ed=m.E[eo[i]];int a=ed.x,ae=ed.xe,b=ed.y,be=ed.ye;
    int target=cum[s.lev[eo[i]]]-1-below[a][colr(a,ae)]-below[b][colr(b,be)];
    // make (a,ae) the pinned one
    vector<int>ra,rb;range(a,ae,ra);range(b,be,rb);if(ra.empty()){swap(a,b);swap(ae,be);swap(ra,rb);}
    int sb=size[b][colr(b,be)];if(ra.empty()&&pl[a][ae]>=0)ra={pl[a][ae]};if(ra.empty()){int l=max(0,target-sb+1),h=min(size[a][colr(a,ae)]-1,target);if(l>h)return false;for(int f:{50,35,65,20,80,7,93}){int p=l+(h-l)*f/100;ra.push_back(p);}}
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
  for(auto&e:E){int q=place[e.first]+place[e.second];if(q<0||q>N-2||sm[q]){why="edge sum repeated";return false;}sm[q]=1;}
  {int x=off[ab]+node(ab,ae);int c=col[x];int want=(int)llround(g*(k[c]-1));if(place[x]!=want){why="far end not on the asked place";return false;}
   if(flipAll){for(int v=0;v<N;v++)place[v]=k[col[v]]-1-place[v];vector<char>s2(N);for(auto&e:E){int q=place[e.first]+place[e.second];if(q<0||q>N-2||s2[q]){why="flip";return false;}s2[q]=1;}}
   printf("  far end of s on place %d of %d\n",place[x],k[c]);}
  return true;}

static W mixedWord(int n){for(;;){W w;int stuck=0;while(nodes(w)<n&&stuck<50){int r=rng()%10;const char*tk=r<7?"1":r<8?"22":r<9?"00":"33";W z=w+tk;if(z.find("000")!=W::npos){stuck++;continue;}if(nodes(z)>n)z=w+(n-nodes(w)>=2?"1":"0");if(z.find("000")!=W::npos){stuck++;continue;}w=z;stuck=0;}if(nodes(w)==n)return w;}}
int main(int c,char**v){
  Model m;State st;string line;ifstream f(v[1]);long n=atol(v[2]);rng.seed(atoi(v[3]));
  struct R{int id,j,pin,top;double len;string str;};vector<R>bs;vector<array<int,5>>es;int ab=0,ae=0,fl=0;double g=0;
  while(getline(f,line)){istringstream q(line);char t;q>>t;if(t=='B'){R r;q>>r.id>>r.j>>r.len>>r.pin>>r.top>>r.str;bs.push_back(r);}else if(t=='E'){array<int,5>e;for(int&x:e)q>>x;es.push_back(e);}else if(t=='A')q>>ab>>ae>>g>>fl;}
  m.B=bs.size();m.isJ.assign(m.B,0);m.stretch.assign(m.B,-1);st.fr.assign(m.B,1);st.rig.assign(m.B,0);st.top.assign(m.B,0);
  vector<W>w(m.B);map<string,vector<int>>parts;map<string,double>tot;
  for(auto&r:bs){st.ord.push_back(r.id);m.isJ[r.id]=r.j;if(r.j)w[r.id]="0";else{parts[r.str].push_back(r.id);tot[r.str]+=r.len;m.stretch[r.id]=m.segs.size();m.segs.push_back({r.id});m.tot.push_back(r.len);st.rig[r.id]=r.pin;st.top[r.id]=r.top;}}
  // three stretches with n-1 nodes in all (plus the junction), cut near len*(n-1)
  long left=n-1;int done=0;for(auto&pr:parts){long ns=++done==3?left:llround(tot[pr.first]*(n-1));left-=ns;
    auto&bl=pr.second;long first=0;
    if(bl.size()==1)w[bl[0]]=mixedWord(ns);else{double l0=0,l1=0;for(auto&r:bs){if(r.id==bl[0])l0=r.len;if(r.id==bl[1])l1=r.len;}first=llround(ns*l0/(l0+l1));w[bl[0]]=mixedWord(first);w[bl[1]]=mixedWord(ns-first);}}
  for(auto&e:es){m.E.push_back({e[0],e[1],e[2],e[3]});st.lev.push_back(e[4]);}
  long E=0;for(int b=0;b<m.B;b++){auto s=sides(w[b]);E+=labs(s[0]-s[1]);}
  string why;int totn=0;
  if(realize(m,st,0,why,totn,w,ab,ae,g,fl)){printf("  EXACT alpha-labelling checked: %d nodes, colour imbalance of the pieces %ld\n",totn,E);return 0;}
  printf("  not realized (%d nodes, imbalance %ld): %s\n",totn,E,why.c_str());return 2;}
