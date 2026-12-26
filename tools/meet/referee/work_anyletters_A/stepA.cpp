// the step without parity: every way of reading letters from both ends, every pair.  Own logic.
// usage: stepA BLOCKS cutmax blockmax n0      (rests have at least 19 nodes when n >= n0)
#include "ra.h"
static Trie R; struct K3{int x,y,sg;}; static unordered_map<u64,array<u8,280>> B; static u64 key(int x,int y,int s){ return ((u64)x<<33)|((u64)y<<1)|s; }
static int CUT,BLK,OFF=0; // OFF=5 (environment): own lead, pairs p 5..9, q 5..11, blocks only, table from blocks5A
static vector<array<short,6>> cutd; // cutd[x][p] = mask of d in 0..5 : x has a labelling with ends (p, P-1-d)
static vector<once_flag>* ofl;
static void cutinit(int x){ call_once((*ofl)[x],[&]{ auto w=R.word(x); Tree T; T.addword(w,0); int P=T.cnt[T.side[T.spine.back()]]; for(int p=0;p<5;p++){ short m=0; for(int d=0;d<6;d++) if(P-1-d>=0&&p<T.cnt[0]){ int f[80]; if(T.n==1){ if(p==0&&d==0) m|=1; continue; } if(T.spine.size()==1?p!=P-1-d:(T.side[T.spine.back()]==0&&p==P-1-d)) continue;
      if(excluded(T,p,P-1-d)&&T.n>8) continue; int r=solve(T,p,P-1-d,f,T.n<=14?LONG_MAX:300000,T.n<=14?1:6,x*7+p); if(r==1){ if(!good(T,f)||f[T.spine[0]]!=p||f[T.spine.back()]!=P-1-d){ printf("BAD\n"); exit(1);} m|=1<<d; } } cutd[x][p]=m; } }); }
// smallest side a word of m>=N nodes can have, by (ends on it or not): exact by DP over 19..60 nodes
int main(int c,char**v){ CUT=atoi(v[2]); BLK=atoi(v[3]); int L=max(CUT,BLK-1); R.build(L); cutd.resize(R.ch.size()); vector<once_flag> of(R.ch.size()); ofl=&of;
  { Trie S15; S15.build(15); FILE*f=fopen(v[1],"rb"); K3 k; array<u8,280> a; while(fread(&k,sizeof k,1,f)==1){ if(fread(a.data(),280,1,f)!=1) return 1; B[key(conv(S15,R,k.x),conv(S15,R,k.y),k.sg)]=a; } fclose(f); }
  // side sizes: minimum over words with >=19 nodes, by whether first and last spine node are on that side
  { int best[2][2]={{99,99},{99,99}}; map<array<int,5>,bool> cur; // (nodes, count on side S, side now, run of zeros, first on S)
    vector<set<array<int,5>>> lv(41); for(int s=0;s<2;s++) for(int l=0;l<3;l++){ int own=l==2?2:1,oth=l?1:0; lv[l+1].insert({s?own:oth,s,l==0,s,0}); }
    for(int n=1;n<=40;n++) for(auto&t:lv[n]){ if(n>=19&&n<=40) best[t[3]][t[1]]=min(best[t[3]][t[1]],t[0]); for(int l=0;l<3;l++){ if(l==0&&t[2]==2) continue; if(n+l+1>40) continue; int s=1-t[1]; int own=l==2?2:1,oth=l?1:0; lv[n+l+1].insert({t[0]+(s?own:oth),s,l==0?t[2]+1:0,t[3],0}); } }
    printf("smallest side at 19..40 nodes: no end on it %d, one end %d, both ends %d\n",best[0][0],min(best[0][1],best[1][0]),best[1][1]); }
  long totfail=0; vector<array<int,3>> q0; if(getenv("OFF")){ OFF=5; for(int p=5;p<=9;p++) for(int q=5;q<=11;q++) for(int sg=0;sg<2;sg++) if(sg||p!=q) q0.push_back({p,q,sg}); } else for(int p=0;p<=4;p++) for(int q=(p?1:5);q<=30;q++) for(int sg=0;sg<2;sg++){ if(sg==0&&p==q) continue; q0.push_back({p,q,sg}); }
  mutex mu; int nfar=0,ncore=0; vector<long> fails(q0.size()),leaves(q0.size()); vector<int> deepest(q0.size()); vector<vector<string>> show(q0.size()); vector<int> nbig(q0.size()); vector<vector<array<int,2>>> kept(q0.size());
  par(q0.size(),[&](size_t z,int){ int p=q0[z][0],q=q0[z][1],sg=q0[z][2]; bool far=q>=5&&!OFF;
    vector<int> X{0},Y{0}; vector<int> lx,ly;
    unordered_map<u64,int> bign; // blocks of 17 to 19 nodes looked for so far: 1 found, 2 none
    auto trybig=[&](int x,int y)->bool{ if(q>11||BLK<17) return false; for(int k=17;k<=BLK;k++) for(int a=x;a;a=R.par[a]) for(int b=y;b;b=R.par[b]) if(R.sz[a]+R.sz[b]==k){ int&m=bign[((u64)a<<32)|b]; if(m==2) continue; if(m==1) return true; bool same=R.lastside(a)==((R.lastside(b)^sg)); m=2; for(int P=0;P<6&&m==2;P++) for(int Q=0;Q<6&&m==2;Q++) if(inT(P,Q)&&!(same&&P==Q)) for(int t=0;t<2;t++) if(bigblock(R,a,b,sg,p,q,P,Q,t)){ m=1; nbig[z]++; kept[z].push_back({a,b}); break; } if(m==1) return true; } return false; };
    auto cutok=[&](int x)->bool{ if(!far||!x||R.sz[x]>CUT) return false; int G=R.cnt(x,sg); int ls=R.lastside(x); // y starts on side 1-ls; w's last on side sg
        if(q!=30&&q-G<0) return false; cutinit(x); short m=cutd[x][p]; if(!m) return false; bool same=(1-ls)==sg; for(int d=0;d<6;d++) if(m>>d&1){ int Q=q==30?1000:q-G; if(same&&Q==d) continue; if(inT(d,Q)) return true; } return false; };
    auto blk=[&](int x,int y)->bool{ if(!x||!y||R.sz[x]+R.sz[y]>BLK||q>11) return false; auto it=B.find(key(x,y,sg)); if(it==B.end()) return bign.count(((u64)x<<32)|y)&&bign[((u64)x<<32)|y]==1; int b=((p-OFF)*12+q)*36; for(int i=b;i<b+36;i++) if(it->second[i>>3]>>(i&7)&1) return true; return false; };
    function<void(int,int)> rec=[&](int x,int y){ // x, y read; X, Y the chains of prefixes
        if(OFF&&fails[z]) return; // own lead: one failing way is enough
        deepest[z]=max(deepest[z],(int)R.sz[x]+R.sz[y]);
        bool ex=R.sz[x]<=R.sz[y]; for(int t=0;t<2;t++,ex=!ex){ int u=ex?x:y; bool full=true; for(int l=0;l<3;l++){ int j=R.ch[u][l]; bool legal=!(l==0&&R.len[u]>=2&&R.let_[u]==0&&R.let_[R.par[u]]==0); if(legal&&j<0) full=false; }
            if(q>11&&!ex) continue; if(!full){ if(R.sz[u]>=L) continue; // letters 0/1 may still fit: extend those, and report the rest
               }
            // extend this side
            bool any=false; for(int l=0;l<3;l++){ bool legal=!(l==0&&R.len[u]>=2&&R.let_[u]==0&&R.let_[R.par[u]]==0); if(!legal) continue; int j=R.ch[u][l]; if(j<0){ // word leaves the table on this side: only the other side can help
                   any=true; // treat as open branch: continue on the other side alone
                   auto save=ex; (void)save; function<void(int,int)> one=[&](int a,int b){ if(OFF&&fails[z]) return; int w=ex?b:a; if(q>11&&ex){ fails[z]++; if(show[z].size()<3) show[z].push_back(str(R.word(a))+" | "+str(R.word(b))); return; } bool ended=false; for(int m=0;m<3;m++){ if(m==0&&R.len[w]>=2&&R.let_[w]==0&&R.let_[R.par[w]]==0) continue; int k=R.ch[w][m]; if(k<0){ ended=true; continue; } int na=ex?a:k,nb=ex?k:b; bool ok=false; if(!ex) ok=cutok(k); for(int a2=na;a2&&!ok;a2=R.par[a2]) if(ex||a2==na) for(int b2=nb;b2&&!ok;b2=R.par[b2]) if(!ex||b2==nb) ok=blk(a2,b2); if(!ok) one(na,nb); else leaves[z]++; } if(ended){ if(trybig(a,b)){ leaves[z]++; return; } fails[z]++; if(show[z].size()<3) show[z].push_back(str(R.word(a))+" | "+str(R.word(b))); } }; one(x,y); continue; }
                any=true; int nx=ex?j:x,ny=ex?y:j; bool ok=false; if(ex) ok=cutok(j); if(!ok){ if(ex){ for(int b2=ny;b2&&!ok;b2=R.par[b2]) ok=blk(nx,b2);} else for(int a2=nx;a2&&!ok;a2=R.par[a2]) ok=blk(a2,ny); } if(ok) leaves[z]++; else rec(nx,ny); }
            if(any) return; }
        if(trybig(x,y)){ leaves[z]++; return; } fails[z]++; if(show[z].size()<3) show[z].push_back(str(R.word(x))+" | "+str(R.word(y))); };
    rec(0,0); });
  long cf=0,ff=0; for(size_t z=0;z<q0.size();z++){ bool far=q0[z][1]>=5; (far?nfar:ncore)++; if(fails[z]) (far?ff:cf)++; totfail+=fails[z]; if(fails[z]) { printf("p=%d q=%d %s: failing ways %ld closed %ld",q0[z][0],q0[z][1],q0[z][2]?"other side":"same side",fails[z],leaves[z]); for(auto&s:show[z]) printf("   %s",s.c_str()); puts(""); } }
  long nb=0; for(int x:nbig) nb+=x; printf("blocks of 17..%d nodes used: %ld\n",BLK,nb); for(size_t z=0;z<q0.size();z++) if(nbig[z]) printf("  (%d,%d,%s): %d\n",q0[z][0],q0[z][1],q0[z][2]?"other":"same",nbig[z]); if(c>5){ FILE*f=fopen(v[5],"w"); for(size_t z=0;z<q0.size();z++) for(auto&k:kept[z]) fprintf(f,"%s %s %d %d %d\n",str(R.word(k[0])).c_str(),str(R.word(k[1])).c_str(),q0[z][2],q0[z][0],q0[z][1]); fclose(f); } long cl=0; int dp=0; for(size_t z=0;z<q0.size();z++){ cl+=leaves[z]; dp=max(dp,deepest[z]); }
  printf("inner pairs %d, with a failing way %ld; far pairs %d, with a failing way %ld; closed branches %ld; failing ways %ld; deepest reading %d nodes\n",ncore,cf,nfar,ff,cl,totfail,dp); }
