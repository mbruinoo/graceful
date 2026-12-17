// Which vertices can carry label 0, using (a) all graceful placements, (b) only L+D-buildable ones,
// (c) only L+D+P-buildable ones.  L = one leaf, D = two leaves, P = pendant pair (README, Lemma IC / IC2 and addendum).
// (The all-labellings part repeats zero.cpp of 7 Dec, REPORT.md section 1; the buildable columns are new.)
// Usage: ./zero_ld M [LIVE]    placements with m <= M edges.  Prints one summary line per m and the exception trees.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int M; bool LIVE; bool TMOVE=getenv("TMOVE")!=0;   // TMOVE=1: the third column also allows T (three leaves at once)
static inline u64 keyOf(const int*pos,int m){u64 k=0;for(int d=1;d<=m;d++)k|=(u64)pos[d]<<(4*(d-1));return k;}
vector<unordered_set<u64>> LD, LDP;   // index m
// remove vertex set S (bitmask) from placement (pos, m); return key or ~0
static u64 removeS(const int*pos,int m,unsigned S,int k){
    int mm=m-k; if(mm<1) return ~0ULL; int c[16]; int r=0; for(int x=0;x<=m;x++){c[x]=r; if(!(S>>x&1)) r++;}
    int np[16]; unsigned seen=0;
    for(int d=1;d<=m;d++){int a=pos[d],b=a+d; if((S>>a&1)||(S>>b&1)) continue; int nd=c[b]-c[a]; if(seen>>nd&1) return ~0ULL; seen|=1u<<nd; np[nd]=c[a];}
    if(seen!=((1u<<(mm+1))-2)) return ~0ULL;
    return keyOf(np,mm);
}
struct Code{u64 v;int len; bool operator<(const Code&o)const{return len!=o.len?len<o.len:v<o.v;} bool operator==(const Code&o)const{return len==o.len&&v==o.v;}};
int adjn[16],adj[16][16];
static Code rooted(int v,int p){Code ch[16];int n=0;for(int i=0;i<adjn[v];i++){int c=adj[v][i];if(c!=p)ch[n++]=rooted(c,v);}
    sort(ch,ch+n); Code r{1,1}; for(int i=0;i<n;i++){r.v=(r.v<<ch[i].len)|ch[i].v; r.len+=ch[i].len;} r.v<<=1; r.len++; return r;}
struct Tree{vector<u64> orb; vector<int> rep; set<u64> all,ld,ldp; u64 ex;};
int pos[16],par[16],m; long long cntAll,cntLD,cntLDP,total; map<u64,Tree> T; double lastT=0;
static int fnd(int*p,int x){while(p[x]!=x)x=p[x];return x;}
static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
static void handle(){
    for(int v=0;v<=m;v++)adjn[v]=0;
    for(int d=1;d<=m;d++){int a=pos[d],b=a+d;adj[a][adjn[a]++]=b;adj[b][adjn[b]++]=a;}
    int lv[16],nl=0; for(int v=0;v<=m;v++) if(adjn[v]==1) lv[nl++]=v;
    bool ld=false,ldp=false;
    for(int i=0;i<nl&&!ld;i++){u64 q=removeS(pos,m,1u<<lv[i],1); if(q!=~0ULL){ if(LD[m-1].count(q)){ld=true;} else if(LDP[m-1].count(q)) ldp=true; }}
    if(!ld&&m>2) for(int i=0;i<nl&&!ld;i++)for(int j=i+1;j<nl&&!ld;j++){u64 q=removeS(pos,m,(1u<<lv[i])|(1u<<lv[j]),2); if(q!=~0ULL){ if(LD[m-2].count(q)) ld=true; else if(LDP[m-2].count(q)) ldp=true; }}
    if(ld) ldp=true;
    if(!ldp&&m>2) for(int i=0;i<nl&&!ldp;i++){int x=adj[lv[i]][0]; if(adjn[x]==2){u64 q=removeS(pos,m,(1u<<lv[i])|(1u<<x),2); if(q!=~0ULL&&LDP[m-2].count(q)) ldp=true;}}
    if(!ldp&&TMOVE&&m>3) for(int i=0;i<nl&&!ldp;i++)for(int j=i+1;j<nl&&!ldp;j++)for(int h=j+1;h<nl&&!ldp;h++){u64 q=removeS(pos,m,(1u<<lv[i])|(1u<<lv[j])|(1u<<lv[h]),3); if(q!=~0ULL&&LDP[m-3].count(q)) ldp=true;}
    if(m<M){u64 k=keyOf(pos,m); if(ld)LD[m].insert(k); if(ldp)LDP[m].insert(k);}  // the last size is not needed as a base
    cntAll++; cntLD+=ld; cntLDP+=ldp;
    // tree key: rooted at centre(s)
    int deg[16],rem=m+1; bool gone[16]={0}; for(int v=0;v<=m;v++)deg[v]=adjn[v];
    vector<int> cur; for(int v=0;v<=m;v++) if(deg[v]<=1) cur.push_back(v);
    while(rem>2){vector<int> nx; for(int v:cur){gone[v]=1;rem--; for(int i=0;i<adjn[v];i++){int c=adj[v][i]; if(!gone[c]&&--deg[c]==1) nx.push_back(c);}} cur=nx;}
    Code best{0,0}; bool first=true; for(int v:cur){Code c=rooted(v,-1); if(first||c<best){best=c;first=false;}}
    auto it=T.find(best.v);
    if(it==T.end()){Tree t; t.ex=keyOf(pos,m); map<u64,int> o; for(int v=0;v<=m;v++){u64 c=rooted(v,-1).v; if(!o.count(c))o[c]=v;} for(auto&p:o){t.orb.push_back(p.first);t.rep.push_back(p.second);} it=T.emplace(best.v,t).first;}
    Tree&t=it->second; u64 c0=rooted(0,-1).v,cm=rooted(m,-1).v;
    t.all.insert(c0);t.all.insert(cm); if(ld){t.ld.insert(c0);t.ld.insert(cm);} if(ldp){t.ldp.insert(c0);t.ldp.insert(cm);}
    if(LIVE){double w=now(); if(w-lastT>0.7){lastT=w; printf("{\"msg\":\"%d edges: %s\",\"done\":%lld,\"total\":%lld,\"cum\":[%lld,%lld,%lld],\"legend\":[\"built\",\"built with pendant pair\",\"not built\"],\"edges\":[",m,ld?"built":ldp?"built with pendant pair":"not built",cntAll,total,cntLD,cntLDP-cntLD,cntAll-cntLDP);
        for(int d=1;d<=m;d++)printf("%s[%d,%d,%d]",d>1?",":"",pos[d],pos[d]+d,ld?0:1); printf("]}\n"); fflush(stdout);}}
}
static void rec(int d,int*p){ if(d==0){handle();return;} for(int a=0;a+d<=m;a++){int x=fnd(p,a),y=fnd(p,a+d); if(x==y)continue; int q[16]; memcpy(q,p,sizeof q); q[x]=y; pos[d]=a; rec(d-1,q);} }
int main(int argc,char**argv){ M=atoi(argv[1]); LIVE=argc>2; LD.resize(M+1);LDP.resize(M+1);
    int one[16]={0,0}; LD[1].insert(keyOf(one,1)); LDP[1].insert(keyOf(one,1));
    // graceful tree placement counts (README b_n) for the progress total
    long long B[]={0,1,2,4,12,40,164,752,4020,23576,155632,1112032,8733628,73547332};
    for(m=2;m<=M;m++){ cntAll=cntLD=cntLDP=0; T.clear(); total=B[m]; int p[16]; for(int i=0;i<16;i++)p[i]=i; rec(m,p);
        if(LIVE){printf("{\"msg\":\"%d edges: all checked\",\"done\":%lld,\"total\":%lld,\"cum\":[%lld,%lld,%lld]%s}\n",m,cntAll,cntAll,cntLD,cntLDP-cntLD,cntAll-cntLDP,m==M?",\"end\":\"done\"":""); fflush(stdout);}
        int ea=0,el=0,ep=0,oa=0,ol=0,op=0,mx=0;
        for(auto&e:T){Tree&t=e.second;int n=t.orb.size(); int a=n-t.all.size(),l=n-t.ld.size(),q=n-t.ldp.size(); ea+=a>0;el+=l>0;ep+=q>0;oa+=a;ol+=l;op+=q;mx=max(mx,l);}
        printf("m=%d n=%d placements=%lld LD=%lld LDP=%lld trees=%zu | trees missing a 0-orbit (trees,orbits): all=(%d,%d) LD=(%d,%d) LDP=(%d,%d) | most orbits missed by one tree (LD)=%d\n",m,m+1,cntAll,cntLD,cntLDP,T.size(),ea,oa,el,ol,ep,op,mx);
        if(m>=5) for(auto&e:T){Tree&t=e.second; if(t.ld.size()==t.orb.size())continue;
            printf("  EXC n=%d all_missing=%zu LD_missing=%zu LDP_missing=%zu edges:",m+1,t.orb.size()-t.all.size(),t.orb.size()-t.ld.size(),t.orb.size()-t.ldp.size());
            for(int d=1;d<=m;d++)printf(" %llu-%llu",(t.ex>>(4*(d-1)))&15,((t.ex>>(4*(d-1)))&15)+d);
            printf(" | missing vertex (LD):"); for(size_t i=0;i<t.orb.size();i++) if(!t.ld.count(t.orb[i])) printf(" %d",t.rep[i]); printf("\n");}
        fflush(stdout);
        if(m>=2){ if(m-2>=1){unordered_set<u64>().swap(LD[m-2>1?m-2:0]);} }
    }
}
