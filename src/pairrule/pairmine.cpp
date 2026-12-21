// pairmine.cpp: the full T2+N build graph on graceful lines (up to mirror), all chains counted, per-tree facts, and a
// uniform sample of chains per tree (the corpus).
// usage: ./pairmine NMAX [SAMPLE_N SAMPLES_PER_TREE SEED OUTFILE]
// prints per level: lines, edges, trees reached; per tree (to pertree_N.txt): chains, min N moves, anchors, last leaves.
#include "core.h"

struct Ed { uint32_t src, tgt; uint8_t type,g1,p1,g2,p2,mir; };
int NMAX;
vector<vector<K>> G;                 // G[m] sorted canonical reachable graceful lines
vector<vector<int>> TID;             // tree id per line (index into TC[m])
vector<vector<string>> TC;           // tree canonical strings per level (sorted)
vector<vector<vector<string>>> ORB;  // per level, per tree: sorted distinct rooted strings (orbits)
vector<vector<array<uint8_t,16>>> LORB; // per line: orbit id per slot
vector<vector<Ed>> IN;               // edges into level m (T2 from m-1 and N from m-2)
vector<vector<double>> CNT;          // number of chains reaching each line
vector<vector<uint8_t>> MINN;        // least number of N moves on a chain to the line

int findIdx(int m,K k){ auto it=lower_bound(G[m].begin(),G[m].end(),k); if(it==G[m].end()||*it!=k) return -1; return it-G[m].begin(); }

int main(int argc,char**argv){
  NMAX=atoi(argv[1]); int SN = argc>2? atoi(argv[2]) : 0; int SPT = argc>3? atoi(argv[3]) : 0; unsigned seed = argc>4? atoi(argv[4]) : 1; string outf = argc>5? argv[5] : "corpus.txt";
  G.assign(NMAX+3,{}); TID.assign(NMAX+3,{}); TC.assign(NMAX+3,{}); ORB.assign(NMAX+3,{}); LORB.assign(NMAX+3,{}); IN.assign(NMAX+3,{}); CNT.assign(NMAX+3,{}); MINN.assign(NMAX+3,{});
  { Edges E={{0,1}}; G[2].push_back(pack(E)); }
  vector<vector<pair<K,Ed>>> pend(NMAX+3);
  for(int m=2;m<=NMAX;m++){
    // finalize level m: collect pending targets
    if(m>2){ vector<K> ks; for(auto&pr:pend[m]) ks.push_back(pr.first); sort(ks.begin(),ks.end()); ks.erase(unique(ks.begin(),ks.end()),ks.end()); G[m]=ks;
      IN[m].reserve(pend[m].size()); for(auto&pr:pend[m]){ Ed e=pr.second; e.tgt=findIdx(m,pr.first); IN[m].push_back(e);} vector<pair<K,Ed>>().swap(pend[m]); }
    size_t L=G[m].size();
    // tree ids and orbits
    TID[m].resize(L); LORB[m].resize(L);
    { unordered_map<string,int> idx; vector<string> names; Edges E; vector<int> raw(L);
      for(size_t i=0;i<L;i++){ unpack(G[m][i],m,E); auto A=adj(E,m); string c=treeCanon(A); auto it=idx.find(c); if(it==idx.end()){ int id=names.size(); idx[c]=id; names.push_back(c); raw[i]=id; } else raw[i]=it->second; }
      vector<int> ord(names.size()); iota(ord.begin(),ord.end(),0); sort(ord.begin(),ord.end(),[&](int a,int b){return names[a]<names[b];});
      vector<int> rank(names.size()); for(size_t r=0;r<ord.size();r++) rank[ord[r]]=r; TC[m].resize(names.size()); for(size_t r=0;r<ord.size();r++) TC[m][r]=names[ord[r]];
      ORB[m].assign(names.size(),{});
      for(size_t i=0;i<L;i++){ int t=rank[raw[i]]; TID[m][i]=t; unpack(G[m][i],m,E); auto A=adj(E,m); auto rs=rootedAll(A);
        if(ORB[m][t].empty()){ auto v=rs; sort(v.begin(),v.end()); v.erase(unique(v.begin(),v.end()),v.end()); ORB[m][t]=v; }
        for(int s=0;s<m;s++) LORB[m][i][s]=lower_bound(ORB[m][t].begin(),ORB[m][t].end(),rs[s])-ORB[m][t].begin(); }
    }
    // counts
    CNT[m].assign(L,0); MINN[m].assign(L,255);
    if(m==2){ CNT[2][0]=1; MINN[2][0]=0; }
    for(auto&e:IN[m]){ int sl = e.type==0? m-1 : m-2; CNT[m][e.tgt]+=CNT[sl][e.src]; MINN[m][e.tgt]=min<int>(MINN[m][e.tgt], MINN[sl][e.src]+e.type); }
    long nT2=0,nN=0; for(auto&e:IN[m]) (e.type?nN:nT2)++;
    printf("m=%d lines %zu in-edges T2 %ld N %ld trees %zu\n",m,L,nT2,nN,TC[m].size()); fflush(stdout);
    if(m==NMAX) break;
    // generate moves
    Edges E;
    for(size_t i=0;i<L;i++){ unpack(G[m][i],m,E);
      genMoves(E,m,true, m+2<=NMAX, [&](const Move&mv,const Edges&F,int n){ bool mir; K k=canonK(F,n,mir);
        Ed e{(uint32_t)i,0,(uint8_t)mv.type,(uint8_t)mv.g1,(uint8_t)mv.p1,(uint8_t)(mv.g2<0?255:mv.g2),(uint8_t)(mv.p2<0?255:mv.p2),(uint8_t)mir};
        pend[n].push_back({k,e}); });
    }
  }
  // ---------- per-tree report ----------
  for(int n=3;n<=NMAX;n++){
    int T=TC[n].size(); vector<double> ch(T,0); vector<int> mn(T,255); vector<int> nl(T,0);
    vector<set<int>> anc(T), lastT2(T), lastN(T); vector<int> stair4(T,0);
    Edges E;
    for(size_t i=0;i<G[n].size();i++){ int t=TID[n][i]; ch[t]+=CNT[n][i]; mn[t]=min<int>(mn[t],MINN[n][i]); nl[t]++;
      anc[t].insert(LORB[n][i][0]); anc[t].insert(LORB[n][i][n-1]);
      // top-4 staircase: start positions p_d of lengths n-1..n-4, p_{n-1}=0, p_d - p_{d+1} in {0,1}; check both mirror images
      unpack(G[n][i],n,E); for(int mir=0;mir<2;mir++){ vector<int> p(n,-1); for(auto&e:E){ int a=e.first,b=e.second; if(mir){int a2=n-1-b,b2=n-1-a;a=a2;b=b2;} p[b-a]=a; }
        bool ok=(p[n-1]==0); for(int d=n-2; d>=max(1,n-4) && ok; d--) if(!(p[d]-p[d+1]==0||p[d]-p[d+1]==1)) ok=false; if(ok) stair4[t]=1; }
    }
    for(auto&e:IN[n]){ int t=TID[n][e.tgt]; // last-added vertices
      Move mv{e.type,e.g1,e.p1,e.g2==255?-1:e.g2,e.p2==255?-1:e.p2,0,0};
      auto tslot=[&](int s){ return e.mir? n-1-s : s; };
      if(e.type==0) lastT2[t].insert(LORB[n][e.tgt][tslot(newL1(mv))]);
      else { lastN[t].insert(LORB[n][e.tgt][tslot(newL1(mv))]); lastN[t].insert(LORB[n][e.tgt][tslot(newL2(mv))]); }
    }
    char fn[64]; sprintf(fn,"pertree_%d.txt",n); FILE*f=fopen(fn,"w");
    int nAncAll=0,nLastAll=0,nLastT2All=0,nSt=0; int maxmn=0;
    for(int t=0;t<T;t++){
      // count leaves orbits
      int nOrb=ORB[n][t].size(); set<int> leafOrb; for(int o=0;o<nOrb;o++) if(ORB[n][t][o].size()>2){ /* rooted at v: degree = number of top-level children */ }
      // leaf orbits: rooted string of a leaf = "(" + child + ")" with exactly one top-level child
      for(int o=0;o<nOrb;o++){ const string&s=ORB[n][t][o]; int depth=0,top=0; for(size_t c=1;c+1<s.size();c++){ if(s[c]=='('){ if(depth==0) top++; depth++; } else depth--; } if(top==1) leafOrb.insert(o); }
      set<int> lastAll=lastT2[t]; lastAll.insert(lastN[t].begin(),lastN[t].end());
      bool aAll = (int)anc[t].size()==nOrb; bool lAll=true, lT2=true; for(int o:leafOrb){ if(!lastAll.count(o)) lAll=false; if(!lastT2[t].count(o)) lT2=false; }
      nAncAll+=aAll; nLastAll+=lAll; nLastT2All+=lT2; nSt+=stair4[t]; maxmn=max(maxmn,mn[t]);
      fprintf(f,"%d %s chains %.4g lines %d minN %d orbits %d anchors %zu leaforbits %zu lastany %d lastT2 %d stair4 %d\n",t,TC[n][t].c_str(),ch[t],nl[t],mn[t],nOrb,anc[t].size(),leafOrb.size(),(int)lAll,(int)lT2,stair4[t]);
    }
    fclose(f);
    printf("n=%d trees %d | every vertex orbit on an end slot: %d | every leaf orbit last-added (T2 or N): %d | by T2 alone: %d | top-4 staircase: %d | max minN %d\n",n,T,nAncAll,nLastAll,nLastT2All,nSt,maxmn);
    fflush(stdout);
  }
  // ---------- leaf-adding test (env PAIRS=L): P1(T') every vertex u' admits a T2 leaf in some reachable line;
  // P2 for a leaf l of T' and vertex u': some reachable line of T' whose last move is a T2 insert of l admits a T2 leaf on u'.
  if(getenv("PAIRS")){ int PL=atoi(getenv("PAIRS"));
    for(int n=4;n<=min(PL,NMAX);n++){
      int T=TC[n].size(); vector<set<string>> rec(T); vector<set<int>> p1(T); vector<set<string>> all(T); vector<int> seenT(T,0);
      Edges E;
      auto encM=[&](auto&self,int r,int par,int mk,const vector<vector<int>>&A)->string{ vector<string> c; for(int y:A[r]) if(y!=par) c.push_back(self(self,y,r,mk,A)); sort(c.begin(),c.end()); string s= r==mk? "[":"("; for(auto&x:c) s+=x; return s+(r==mk?"]":")"); };
      vector<vector<int>> admit(G[n].size());
      for(size_t i=0;i<G[n].size();i++){ unpack(G[n][i],n,E); set<int> ad;
        genMoves(E,n,true,false,[&](const Move&mv,const Edges&F,int nn){ ad.insert(mv.p1); });
        admit[i]=vector<int>(ad.begin(),ad.end()); int t=TID[n][i]; for(int u:ad) p1[t].insert(LORB[n][i][u]);
        if(!seenT[t]){ seenT[t]=1; auto A=adj(E,n); for(int s0=0;s0<n;s0++) if(A[s0].size()==1) for(int u=0;u<n;u++) all[t].insert(encM(encM,s0,-1,u,A)); } }
      for(auto&e:IN[n]) if(e.type==0){ int t=TID[n][e.tgt]; Move mv{0,e.g1,e.p1,-1,-1,0,0}; int s0 = e.mir? n-1-newL1(mv) : newL1(mv);
        unpack(G[n][e.tgt],n,E); auto A=adj(E,n); for(int u:admit[e.tgt]) rec[t].insert(encM(encM,s0,-1,u,A)); }
      int c1=0,c2a=0,c2e=0;
      for(int t=0;t<T;t++){ bool ok1 = (int)p1[t].size()==(int)ORB[n][t].size(); c1+=ok1; c2a += rec[t].size()==all[t].size();
        // exists-form: every vertex orbit u' has some leaf l with (l,u') recorded. Vertex orbit of the mark: rebuild by rooting at the mark.
        set<string> uo; for(auto&s2:rec[t]){ /* recover u' orbit: re-root string at mark */ auto [nn,EE]=make_pair(0,0); (void)nn;(void)EE; uo.insert(s2); }
        // simpler: count u' orbits covered via a decode
        set<string> cov; for(auto&s2:rec[t]){ // decode marked string to adjacency, root at mark
          vector<vector<int>> A; vector<int> st; int mk=-1; for(char ch:s2){ if(ch=='('||ch=='['){ int v=A.size(); A.push_back({}); if(!st.empty()){A[st.back()].push_back(v);A[v].push_back(st.back());} if(ch=='[') mk=v; st.push_back(v);} else st.pop_back(); }
          cov.insert(encR(mk,-1,A)); }
        c2e += (int)cov.size()==(int)ORB[n][t].size();
        if(rec[t].size()<all[t].size() && getenv("PAIRSV")) printf("  P2-forall short n=%d %s %zu of %zu\n",n,TC[n][t].c_str(),rec[t].size(),all[t].size()); }
      printf("n=%d trees %d | P1 every vertex admits a T2 leaf: %d | P2 forall (leaf l, vertex u'): %d | P2 exists l for every u': %d\n",n,T,c1,c2a,c2e); fflush(stdout);
    }
  }
  // ---------- uniform chain sample ----------
  if(SN>0 && SN<=NMAX && SPT>0){
    mt19937_64 rng(seed); FILE*f=fopen(outf.c_str(),"w");
    // predecessor lists per level
    vector<vector<vector<int>>> pred(NMAX+1);
    for(int m=3;m<=SN;m++){ pred[m].assign(G[m].size(),{}); for(size_t j=0;j<IN[m].size();j++) pred[m][IN[m][j].tgt].push_back(j); }
    int T=TC[SN].size(); vector<vector<int>> linesOf(T); for(size_t i=0;i<G[SN].size();i++) linesOf[TID[SN][i]].push_back(i);
    for(int t=0;t<T;t++){
      double tot=0; for(int i:linesOf[t]) tot+=CNT[SN][i];
      for(int s=0;s<SPT;s++){
        uniform_real_distribution<double> U(0,tot); double r=U(rng); int cur=linesOf[t].back(); for(int i:linesOf[t]){ if(r<CNT[SN][i]){cur=i;break;} r-=CNT[SN][i]; }
        int m=SN; Edges FE; unpack(G[m][cur],m,FE);
        fprintf(f,"C %d %d %s\n",t,SN,edgesStr(FE).c_str());
        vector<int> id(m); iota(id.begin(),id.end(),0); // id[slot of current line] = final slot
        vector<string> steps;
        while(m>2){
          double tt=0; for(int j:pred[m][cur]){ auto&e=IN[m][j]; tt+=CNT[e.type?m-2:m-1][e.src]; }
          uniform_real_distribution<double> U2(0,tt); double r2=U2(rng); int pick=pred[m][cur].back(); for(int j:pred[m][cur]){ auto&e=IN[m][j]; double w=CNT[e.type?m-2:m-1][e.src]; if(r2<w){pick=j;break;} r2-=w; }
          auto&e=IN[m][pick]; int sm = e.type? m-2: m-1; Move mv{e.type,e.g1,e.p1,e.g2==255?-1:e.g2,e.p2==255?-1:e.p2,0,0};
          auto tslot=[&](int s){ return e.mir? m-1-s : s; };
          // src line slot s -> target slot tslot(shiftT(mv,s))
          vector<int> nid(sm); for(int s=0;s<sm;s++) nid[s]=id[tslot(shiftT(mv,s))];
          // gap data on the source line
          Edges SE; unpack(G[sm][e.src],sm,SE); int k=0; for(auto&x:SE) if(x.first<e.g1 && e.g1<=x.second) k++;
          char buf[200];
          if(e.type==0) sprintf(buf,"S T2 m %d g %d k %d d %d new %d par %d",sm,e.g1,k,sm-k,id[tslot(newL1(mv))],id[tslot(parL1(mv))]);
          else sprintf(buf,"S N m %d g1 %d k %d D %d g2 %d new1 %d par1 %d new2 %d par2 %d",sm,e.g1,k,sm-1-k,e.g2,id[tslot(newL1(mv))],id[tslot(parL1(mv))],id[tslot(newL2(mv))],id[tslot(parL2(mv))]);
          steps.push_back(buf); id=nid; cur=e.src; m=sm;
        }
        fprintf(f,"S start %d %d\n",id[0],id[1]);
        for(int j=steps.size()-1;j>=0;j--) fprintf(f,"%s\n",steps[j].c_str());
      }
    }
    fclose(f);
  }
}
