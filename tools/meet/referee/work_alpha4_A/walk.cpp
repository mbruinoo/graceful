// referee A's own walk. usage: walk rows letters maxlen [maxstates]
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64;
static const char AL[]="012abcde"; enum{A0,A1,A2,Aa,Ab,Ac,Ad,Ae,NL};
static int lid(char c){return strchr(AL,c)-AL;}
static const int SZ[NL]={3,4,5,3,4,5,2,1};
struct TN{u32 ch[NL];u64 term;};
int main(int argc,char**argv){
  string letters=argv[2]; int maxlen=atoi(argv[3]); size_t maxst=argc>4?atoll(argv[4]):20000000;
  bool use[NL]={0}; for(char c:letters) use[lid(c)]=1;
  vector<TN> T(1,TN{}); // 0 = null
  auto nn=[&](){T.push_back(TN{});return (u32)T.size()-1;};
  u32 root[64]; for(int i=0;i<64;i++)root[i]=nn(); u32 troot=nn(), capn=nn(); T[capn].term=1;
  auto add=[&](u32 r,const string&w,int q){u32 n=r; for(char c:w){int l=lid(c); if(!T[n].ch[l]){u32 m=nn();T[n].ch[l]=m;} n=T[n].ch[l];} T[n].term|=1ull<<q;};
  { ifstream f(argv[1]); string k,w; int a,b; long used=0;
    while(f>>k>>w>>a>>b){ if((int)w.size()>maxlen) continue; bool ok=1; for(char c:w) if(!use[lid(c)]) ok=0; if(!ok) continue; used++;
      string r(w.rbegin(),w.rend());
      if(k=="B"){ add(root[a],w,b); add(root[b],r,a); }
      else { add(troot,w,a); if(use[Ae]) add(root[a],r+"e",b); } }
    fprintf(stderr,"rows used %ld trie %zu\n",used,T.size()); }
  // minimise the trie bottom-up (children always have larger index than parents)
  vector<u32> cls(T.size(),0); vector<TN> D(1,TN{});
  { struct H{size_t operator()(const array<u64,NL+1>&a)const{u64 h=1469598103934665603ull; for(u32 x:a){h^=x;h*=1099511628211ull;} return h;}};
    unordered_map<array<u64,NL+1>,u32,H> M; M.reserve(T.size()/4);
    for(size_t n=T.size()-1;n>0;n--){ array<u64,NL+1> k; bool any=T[n].term; for(int l=0;l<NL;l++){k[l]=T[n].ch[l]?cls[T[n].ch[l]]:0; if(k[l])any=1;} k[NL]=T[n].term;
      if(!any){cls[n]=0;continue;}
      auto it=M.find(k); if(it==M.end()){TN t; for(int l=0;l<NL;l++)t.ch[l]=k[l]; t.term=k[NL]; D.push_back(t); it=M.emplace(k,D.size()-1).first;} cls[n]=it->second; } }
  u32 R[64]; for(int i=0;i<64;i++)R[i]=cls[root[i]]; u32 TR=cls[troot], CAP=cls[capn];
  fprintf(stderr,"dawg %zu\n",D.size()); T.clear(); T.shrink_to_fit(); cls.clear(); cls.shrink_to_fit();
  // states
  struct St{u64 off; u32 len; uint8_t ph,cnt; u32 parent; uint8_t letter; u64 sig[2];};
  vector<St> S; vector<u32> pool; pool.reserve(1<<28);
  vector<vector<u32>> watch(D.size()); vector<u32> mark(D.size(),0); u32 stamp=0;
  auto par=[&](int ph,int l){ bool x=(l==Ae||l==A0), y=(l==Aa||l==Ac); if(ph==0) return x?1:5; if(ph==1) return y?2:5; if(ph==2) return x?3:5; if(ph==3) return y?4:5; if(ph==4) return x?1:5; return 5;};
  priority_queue<pair<u64,u32>,vector<pair<u64,u32>>,greater<pair<u64,u32>>> Q;
  long refused=0,excusedSmall=0,excusedPar=0; FILE*ref=fopen(("refused_"+letters+".txt").c_str(),"w"), *exc=fopen(("excused_"+letters+".txt").c_str(),"w");
  auto wordof=[&](u32 i){string w; while(S[i].parent!=UINT32_MAX){w+=AL[S[i].letter]; i=S[i].parent;} reverse(w.begin(),w.end()); return w;};
  vector<u32> nx;
  { nx={CAP,TR}; sort(nx.begin(),nx.end()); St s{0,(u32)nx.size(),0,2,UINT32_MAX,0,{0,0}}; pool=nx; S.push_back(s); Q.push({0,0}); }
  size_t done=0;
  while(!Q.empty()){
    u32 i=Q.top().second; Q.pop(); done++;
    vector<u32> cur(pool.begin()+S[i].off,pool.begin()+S[i].off+S[i].len);
    u64 F=0; for(u32 n:cur)F|=D[n].term;
    // places finishing after one more letter
    u64 Fl[NL]={0}; for(int l=0;l<NL;l++){ for(u32 n:cur) Fl[l]|=D[D[n].ch[l]].term; for(u64 m=F;m;m&=m-1) Fl[l]|=D[D[R[__builtin_ctzll(m)]].ch[l]].term; }
    for(int c=0;c<NL;c++){ if(!use[c]) continue;
      ++stamp; nx.clear(); auto put=[&](u32 m){ if(m && mark[m]!=stamp){mark[m]=stamp;nx.push_back(m);} };
      for(u32 n:cur) put(D[n].ch[c]);
      for(u64 m=F;m;m&=m-1) put(D[R[__builtin_ctzll(m)]].ch[c]);
      auto sh=[&](int y,int z){ if(Fl[y]&1) put(D[R[0]].ch[z]); };
      if(c==A0) sh(Ad,Ad); if(c==A1){sh(Ad,Aa);sh(Aa,Ad);} if(c==A2){sh(Ad,Ab);sh(Ab,Ad);}
      sort(nx.begin(),nx.end());
      int ph=par(S[i].ph,c); int cnt=min(28,S[i].cnt+SZ[c]);
      // acceptance: add the far end leaf
      u64 Fx=0; for(int z=0;;){ for(u32 n:nx) Fx|=D[n].term; (void)z; break; }
      u64 acc=0; for(u32 n:nx) acc|=D[D[n].ch[Ae]].term; for(u64 m=Fx;m;m&=m-1) acc|=D[D[R[__builtin_ctzll(m)]].ch[Ae]].term;
      if(!acc){ string w=wordof(i)+AL[c]; int nodes=2; for(char ch:w)nodes+=SZ[lid(ch)];
        if(ph==3){excusedPar++; fprintf(exc,"%s %d\n",w.c_str(),nodes);} else if(nodes<=27){excusedSmall++; fprintf(exc,"%s %d\n",w.c_str(),nodes);} else {refused++; fprintf(ref,"%s %d\n",w.c_str(),nodes); if(refused<20){fprintf(stderr,"REFUSED %s %d\n",w.c_str(),nodes); fflush(ref);} } }
      // covered?
      u64 sig[2]={0,0}; for(u32 n:nx){u32 h=n*2654435761u; sig[(h>>31)&1]|=1ull<<((h>>24)&63);} 
      bool cov=0;
      for(u32 x:nx){ for(u32 j:watch[x]){ St&t=S[j]; if(t.len>nx.size()||(t.sig[0]&~sig[0])||(t.sig[1]&~sig[1])) continue; if(t.cnt<cnt || (t.ph!=ph && t.ph!=5)) continue;
            u32 k=0; for(;k<t.len;k++) if(mark[pool[t.off+k]]!=stamp) break; if(k==t.len){cov=1;break;} } if(cov)break; }
      if(!cov && watch[0].size()) cov=1; // an empty stored set (never expected)
      if(cov) continue;
      St s{pool.size(),(u32)nx.size(),(uint8_t)ph,(uint8_t)cnt,i,(uint8_t)c,{sig[0],sig[1]}};
      pool.insert(pool.end(),nx.begin(),nx.end()); S.push_back(s); u32 id=S.size()-1;
      u32 best=0; size_t bl=SIZE_MAX; for(u32 x:nx) if(watch[x].size()<bl){bl=watch[x].size();best=x;} if(!nx.empty()) watch[best].push_back(id);
      Q.push({((u64)nx.size()<<32)|id,id});
    }
    if(done%100000==0) fprintf(stderr,"done %zu kept %zu queue %zu pool %zu refused %ld small %ld par %ld t %.0f\n",done,S.size(),Q.size(),pool.size(),refused,excusedSmall,excusedPar,(double)clock()/CLOCKS_PER_SEC);
    if(S.size()>maxst){fprintf(stderr,"STOP maxstates\n");break;}
  }
  fprintf(stderr,"END closed=%d kept %zu followed %zu pool %zu refused %ld excused_small %ld excused_parity %ld t %.0f\n",(int)Q.empty(),S.size(),done,pool.size(),refused,excusedSmall,excusedPar,(double)clock()/CLOCKS_PER_SEC);
}
