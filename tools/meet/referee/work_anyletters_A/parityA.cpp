// parity part of the step.  (1) which words of 19..25 nodes have an excluded pair at all (shape); (2) every bound rest M of m1..m2 nodes, every x, y a tool can
// have taken off so that the rest's pair is excluded: is there another tool whose rest is not excluded?   usage: parityA BLOCKS m1 m2 [shape]
#include "ra.h"
static Trie R; struct K3{int x,y,sg;}; typedef array<u8,280> Bl; static unordered_map<u64,Bl> B; static u64 key(int x,int y,int s){ return ((u64)x<<33)|((u64)y<<1)|s; }
static vector<array<short,5>> cutd; // from the own tables: cutd[x][p] = mask of d in 0..5, x has a labelling with ends (p, P-1-d)
static void cutinit(int){}
static void cutall(const char*fn){ FILE*f=fopen(fn,"rb"); vector<array<u32,20>> t(R.ch.size()); if(!f||fread(t.data(),sizeof(t[0]),t.size(),f)!=t.size()) exit(1); fclose(f); for(size_t x=1;x<t.size();x++){ int P=R.cnt(x,R.lastside(x)); for(int p=0;p<5;p++){ cutd[x][p]=0; for(int d=0;d<6&&d<P;d++) if(t[x][p]>>(P-1-d)&1) cutd[x][p]|=1<<d; } } }
static bool cls(const vector<int>&w){ for(size_t i=2;i<w.size();i++) if(!w[i]&&!w[i-1]&&!w[i-2]) return false; return true; }
static int nodes(const vector<int>&w){ int n=0; for(int l:w) n+=l+1; return n; }
static bool anyex(const Tree&T,bool Tonly){ bool same=T.side[T.spine[0]]==T.side[T.spine.back()]; int A=T.cnt[0],C=T.cnt[T.side[T.spine.back()]]; for(int p=0;p<A;p++) for(int q=0;q<C;q++) if(!(same&&p==q)&&(!Tonly||inT(p,q))&&excluded(T,p,q)) return true; return false; }
int main(int c,char**v){ setvbuf(stdout,0,_IOLBF,0); bool NB=getenv("NOBIG"); int m1=atoi(v[2]),m2=atoi(v[3]); R.build(25); cutd.resize(R.ch.size()); cutall(getenv("TAB"));
  { Trie S15; S15.build(15); FILE*f=fopen(v[1],"rb"); K3 k; Bl a; while(f&&fread(&k,sizeof k,1,f)==1){ if(fread(a.data(),280,1,f)!=1) return 1; B[key(conv(S15,R,k.x),conv(S15,R,k.y),k.sg)]=a; } }
  auto uniform=[&](vector<int> w){ int m=w.size(); for(int a=0;a<=3;a++) for(int b=0;b<=3;b++){ if(m-a-b<2) continue; bool one=true,alt=true; for(int i=a;i<m-b;i++){ if(w[i]!=1) one=false; if(w[i]==1||(i>a&&w[i]==w[i-1])) alt=false; } if(one||alt) return true; } return false; };
  if(c>4){ for(int n=15;n<=min(25,atoi(v[4]));n++){ atomic<long> bd{0},odd{0}; par(R.by[n].size(),[&](size_t i,int){ auto w=R.word(R.by[n][i]); Tree T; T.addword(w,0); if(anyex(T,false)){ bd++; if(!uniform(w)) odd++; } }); printf("shape n=%d words %zu bound %ld of another shape %ld\n",n,R.by[n].size(),(long)bd,(long)odd); } }
  typedef vector<int> W; struct BL{W x,y; int sg,p,q;}; vector<BL> bigl; atomic<long> wl{0}; if(getenv("BIGL")){ ifstream f(getenv("BIGL")); string a,b; int g,p,q; while(f>>a>>b>>g>>p>>q){ BL t; for(char h:a) t.x.push_back(h-'0'); for(char h:b) t.y.push_back(h-'0'); t.sg=g; t.p=p; t.q=q; bigl.push_back(t);} }
  set<vector<int>> Ms; vector<vector<int>> ends{{}}; for(size_t i=0;i<ends.size();i++) if(ends[i].size()<3) for(int l=0;l<3;l++){ auto e=ends[i]; e.push_back(l); ends.push_back(e); }
  for(auto&a:ends) for(auto&e:ends) for(int ty=0;ty<3;ty++) for(int L=2;L<40;L++){ auto w=a; for(int i=0;i<L;i++) w.push_back(ty==2?1:((i+ty)&1)*2); w.insert(w.end(),e.begin(),e.end()); int n=nodes(w); if(n>m2) break; if(n>=m1&&cls(w)){ Tree T; T.addword(w,0); if(anyex(T,true)) Ms.insert(w); } }
  vector<vector<int>> M(Ms.begin(),Ms.end()); printf("bound rests %d..%d nodes: %zu\n",m1,m2,M.size());
  struct BI{int x,y,sg; const Bl*b;}; vector<BI> bl; for(auto&k:B) bl.push_back({(int)(k.first>>33),(int)((k.first>>1)&0xffffffff),(int)(k.first&1),&k.second});
  atomic<long> asked{0},excl{0},small{0},big{0},fail{0},wc{0},wb{0}; mutex mu; map<string,int> bigs; vector<string> fl;
  par(M.size(),[&](size_t z,int){ auto&m=M[z]; int mn=nodes(m); Tree TM; TM.addword(m,0); int ml=m.size(); bool msame=(ml-1)%2==0; int mA=TM.cnt[0],mC=TM.cnt[(ml-1)&1];
    set<array<int,3>> done;
    auto test=[&](const vector<int>&w,int p,int q){ int n=nodes(w); if(n<(q<=4?35:38)){ small++; return; } Tree T; T.addword(w,0); asked++; if(excluded(T,p,q)){ excl++; return; } int len=w.size(),sg=(len-1)&1; 
      auto rest=[&](int i,int j,int P,int Q){ // letters i..len-1-j
          vector<int> r(w.begin()+i,w.end()-j); Tree Y; Y.addword(r,0); int s2=(r.size()-1)&1; if(P>=Y.cnt[0]||Q>=Y.cnt[s2]||P<0||Q<0||(s2==0&&P==Q)||!inT(P,Q)) return false; return !excluded(Y,P,Q); };
      vector<int> xs{0},ys{0}; for(int i=0;i<len;i++){ int u=R.ch[xs.back()][w[i]]; if(u<0||R.sz[u]>19) break; xs.push_back(u);} for(int i=len-1;i>=0;i--){ int u=R.ch[ys.back()][w[i]]; if(u<0||R.sz[u]>18) break; ys.push_back(u);} 
      for(size_t i=1;i<xs.size();i++){ int x=xs[i]; if(n-R.sz[x]<19) break; int G=R.cnt(x,sg); if(q<G) continue; cutinit(x); for(int d=0;d<6;d++) if((cutd[x][p]>>d&1)&&rest(i,0,d,q-G)) return; }
      if(q<12) for(size_t i=1;i<xs.size();i++) for(size_t j=1;j<ys.size();j++){ int k=R.sz[xs[i]]+R.sz[ys[j]]; if(k>16||n-k<19) break; auto it=B.find(key(xs[i],ys[j],sg)); if(it==B.end()) continue; int b0=(p*12+q)*36; for(int b=0;b<36;b++) if((it->second[(b0+b)>>3]>>((b0+b)&7)&1)&&rest(i,j,b/6,b%6)) return; }
      if(!NB) for(size_t i=1;i<xs.size();i++) for(size_t j=1;j<ys.size();j++){ int k=R.sz[xs[i]]+R.sz[ys[j]]; if(k<17||k>19||n-k<19) continue; for(int b=0;b<36;b++) if(rest(i,j,b/6,b%6)) for(int t=0;t<2;t++) if(bigblock(R,xs[i],ys[j],sg,p,q,b/6,b%6,t)){ big++; lock_guard<mutex> g(mu); bigs[str(R.word(xs[i]))+"|"+str(R.word(ys[j]))]++; return; } }
      fail++; lock_guard<mutex> g(mu); if(fl.size()<40) fl.push_back(str(w)+" ("+to_string(p)+","+to_string(q)+")"); };
    // cuts
    vector<u64> exd(6,0); for(int d=0;d<6&&d<mA;d++) for(int Q=0;Q<mC;Q++) if(!(msame&&d==Q)&&inT(d,Q)&&excluded(TM,d,Q)) exd[d]|=1ull<<Q;
    u64 exb=0; for(int P=0;P<6;P++) for(int Q=0;Q<6;Q++) if(P<mA&&Q<mC&&!(msame&&P==Q)&&(exd[P]>>Q&1)) exb|=1ull<<(P*6+Q);
    for(int x=1;x<(int)R.ch.size()&&R.sz[x]<=19;x++){ auto w=R.word(x); int lx=w.size(); w.insert(w.end(),m.begin(),m.end()); if(!cls(w)) continue; int sg=(lx+ml-1)&1; int G=R.cnt(x,sg); cutinit(x); bool any=false; for(int p=0;p<5;p++){ u64 qs=0; for(int d=0;d<6;d++) if(cutd[x][p]>>d&1) qs|=exd[d]; while(qs){ int q=__builtin_ctzll(qs)+G; qs&=qs-1; if(!inT(p,q)||(sg==0&&p==q)) continue; any=true; test(w,p,q); } } wc+=any; }
    for(auto&e:bigl){ if(((e.x.size()+e.y.size()+ml-1)&1)!=(size_t)e.sg) continue; W w=e.x; w.insert(w.end(),m.begin(),m.end()); w.insert(w.end(),e.y.rbegin(),e.y.rend()); if(!cls(w)) continue; wl++; test(w,e.p,e.q); }
    if(exb) for(auto&e:bl){ int lx=R.len[e.x],ly=R.len[e.y]; if(((lx+ly+ml-1)&1)!=e.sg) continue; bool first=true; vector<int> w; for(int p=0;p<5;p++) for(int q=0;q<12;q++){ int b0=(p*12+q)*36; u64 t; memcpy(&t,e.b->data()+(b0>>3),8); t>>=(b0&7); if(!(t&exb)) continue; if(!inT(p,q)||(e.sg==0&&p==q)) continue; if(first){ w=R.word(e.x); w.insert(w.end(),m.begin(),m.end()); auto y=R.word(e.y); w.insert(w.end(),y.rbegin(),y.rend()); if(!cls(w)) break; first=false; wb++; } test(w,p,q); } } });
  printf("words with an excluded rest: by a cut %ld, by a block %ld; pairs asked %ld (below 35/38 nodes, base: %ld), excluded themselves %ld, settled only by a block of 17 to 19: %ld, FAIL %ld\n",(long)wc,(long)wb,(long)asked,(long)small,(long)excl,(long)big,(long)fail); printf("words around a bound rest made with the %zu larger blocks of the step: %ld\n",bigl.size(),(long)wl); printf("larger blocks used: %zu\n",bigs.size()); for(auto&s:fl) printf("  %s\n",s.c_str()); }
