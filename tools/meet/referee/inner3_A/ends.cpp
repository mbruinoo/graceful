// v near the left end of a large word (X has fewer than 18 nodes, or is empty, or v is the leaf of step 1), for ALL beginnings and all letters right of v. ends TM GMAX SECONDS
// Context: letters left of v (outward), maybe closed by the end of the word, and letters right of v. Goals: each t = 0..TM, and "big" (t large).
// t: U (B < X < Y, v on c = t) or L0 (M < B < X < Y, beta <= 1, M any stretch with t - c >= 12 nodes of R, so 17 nodes or more). Y is huge, so only parities matter.
// big: L0 with four consecutive c, at most one (c, parity of beta) missing (two of the four c put M's last step on side O).
// X empty: B is the whole beginning. X closed: its places from the table or Statement N. X not closed: 18 nodes or more are already known left of B.
#include "base.h"
struct C{ string l,r; int lf; bool end; bool mid; u64 open; }; // l outward from v, r outward; mid = letter of v
static bool ones(const string&s,size_t a){ for(size_t i=a;i<s.size();i++) if(s[i]!='1') return false; return true; }
static bool bad(const string&o){ if(o.empty()) return true; if(o[0]=='1') return false; size_t i=1; if(i<o.size()&&o[i]=='0') i++; for(;i<o.size();i++) if(o[i]=='0') return false; return true; }
int main(int ac,char**av){ int TM=atoi(av[1]),GM=atoi(av[2]); double lim=atof(av[3]); int MAXN=getenv("MAXN")?atoi(getenv("MAXN")):28; TB.build(); completeBlocks(14); vector<C> cur; u64 all=(1ull<<(TM+2))-1; for(int m=0;m<2;m++) for(int lf=0;lf<=m;lf++){ cur.push_back({"","",lf,false,(bool)m,all}); if(lf) cur.push_back({"","",lf,true,(bool)m,all}); } double t0=omp_get_wtime();
 if(getenv("P")){ // exactly P steps left of v, every beginning (or a random part SMP of them); only the right side grows
  int P=atoi(getenv("P")); double smp=getenv("SMP")?atof(getenv("SMP")):1; mt19937 g(P); cur.clear(); for(u32 b=0;b<(1u<<P);b++) for(int m=0;m<2;m++) for(int lf=0;lf<=m;lf++){ if(P==0&&!lf) continue; if(smp<1&&(g()%1000000)>=smp*1e6) continue; string l; for(int i=0;i<P;i++) l+=(b>>i&1)?'1':'0'; string s=string(l.rbegin(),l.rend())+(m?'1':'0'); if(no3(s)) cur.push_back({l,"",lf,true,(bool)m,all}); } }
 for(int G=0;G<=GM&&cur.size();G++){ // extend: right by one letter, left by one letter or the end
  vector<C> nx; bool stop=false; map<int,int> which; long ended=0;
  #pragma omp parallel
  { Blocks B;
  #pragma omp for schedule(dynamic,8)
  for(size_t z=0;z<cur.size();z++){ if(stop) continue; if(omp_get_wtime()-t0>lim){stop=true;continue;} if(B.used>10000000){B.mem.clear();B.used=0;} C c=cur[z]; string L(c.l.rbegin(),c.l.rend()); string w=L+(c.mid?'1':'0')+c.r; int v=L.size(); int got4[64][2]; memset(got4,0,sizeof got4); 
    for(int i=v;i>=0&&c.open;i--){ Two Xs=sizes(w.data(),i); if(!c.end&&Xs.n()<18) continue; if(!c.end&&i==0) continue; bool LA=!c.end&&ones(w.substr(0,i),0); u32 xm=0; bool Xn=false; if(c.end&&i>0){ if(Xs.n()<=NT) xm=TB.last(w.data(),i); else Xn=true; }
     for(int j=v+1;j<=(int)w.size()&&c.open;j++){ string b=w.substr(i,j-i); Two S=sizes(b.data(),j-i); if(S.n()>MAXN) break; int Lb=j-i,vv=v-i; const Trip&T=B.get(b,vv,c.lf); bool fr=false; for(int k=1;k<Lb-1;k++) if(b[k]=='0'&&(k!=vv||c.lf)) fr=true; bool xl=true; for(int k=1;k<i;k++) if(w[k]=='0') xl=false; if(c.end&&i>0&&(b[0]=='0'||(!xl))) fr=true; string out=w.substr(j); bool RA=ones(out,0),bd=bad(out); bool nf=!fr&&(c.end||LA);
       int XS=i?Xs.s[(i-1)&1]:0; auto aok=[&](int a){ int d=T.F-1-a; if(!c.end||i==0) return true; if(d>=XS) return false; if(Xn) return !zo(w.data(),i)||!(d&1); return (bool)(xm>>d&1); };
       const u64 ev=0x5555555555555555ull; vector<array<array<bool,2>,2>> U(T.V),Q(T.V); for(auto&x:U)x={}; for(auto&x:Q)x={}; for(int a=0;a<T.F;a++) if(aok(a)) for(int cc=0;cc<T.V;cc++){ u64 m=T.at(a,cc); int pa=(T.F-1-a)&1; for(int f=0;f<2;f++){ if(m&(f?~ev:ev)) U[cc][pa][f]=true; if(m>>f&1) Q[cc][pa][f]=true; } }
       auto sat=[&](array<array<bool,2>,2>&m,bool RR){ auto one=[&](int pa){ return RR&&!nf?m[pa][0]&&m[pa][1]:m[pa][0]||m[pa][1]; }; if(LA) return one(0)&&one(1); if(RR&&!nf) return (m[0][0]||m[1][0])&&(m[0][1]||m[1][1]); return m[0][0]||m[0][1]||m[1][0]||m[1][1]; };
       for(int t=0;t<=TM&&t<T.V;t++) if((c.open>>t&1)&&sat(U[t],RA)) c.open&=~(1ull<<t);
       if(!bd||(RA&&out.size())){ for(int cc=0;cc<T.V;cc++) if(sat(Q[cc],RA)) for(int t=cc+3;t<=TM;t++){ bool en=t>=cc+12; if(!en){ int R=(v&1)^c.lf,r=0,nn=0; for(size_t k=j;k<w.size();k++){ int o=((int)k&1)==R?1:w[k]=='1'; if(r+o>t-cc) break; r+=o; nn+=1+(w[k]=='1'); } en=r==t-cc&&nn>=17; } if(en) c.open&=~(1ull<<t); }
         if(c.open>>(TM+1)&1) for(int s=2;s+3<T.V&&s<=9;s++){ int miss=0; for(int cc=s;cc<s+4;cc++) for(int f=0;f<2;f++){ bool ok=LA?Q[cc][0][f]&&Q[cc][1][f]:Q[cc][0][f]||Q[cc][1][f]; if(nf&&!ok) ok=LA?(Q[cc][0][0]||Q[cc][0][1])&&(Q[cc][1][0]||Q[cc][1][1]):Q[cc][0][!f]||Q[cc][1][!f]; miss+=!ok; } if(miss<=1){ c.open&=~(1ull<<(TM+1)); break; } } } } }
    if(c.open){
     #pragma omp critical
     { nx.push_back(c); ended+=c.end; for(int t=0;t<=TM+1;t++) if(c.open>>t&1) which[t]++; } } } }
  if(getenv("P")&&!stop&&G<GM&&nx.size()){ } else printf("%s G %d contexts %zu open %zu (closed by the end: %ld)%s %.0fs |",getenv("P")?getenv("P"):"",G,cur.size(),nx.size(),ended,stop?" STOPPED":"",omp_get_wtime()-t0); if(G>3&&!(getenv("P")&&!stop&&G<GM&&nx.size())) for(auto&p:which) printf(" %s%d:%d",p.first==TM+1?"big":"t",p.first,p.second); if(!(getenv("P")&&!stop&&G<GM&&nx.size())) puts(""); fflush(stdout); if(nx.empty()) break; if(stop||G==GM){ sort(nx.begin(),nx.end(),[](const C&a,const C&b){return a.l.size()<b.l.size();}); for(size_t i=0;i<nx.size()&&i<6;i++) printf("  %s[%c]%s lf %d end %d open %llx\n",string(nx[i].l.rbegin(),nx[i].l.rend()).c_str(),nx[i].mid?'1':'0',nx[i].r.c_str(),nx[i].lf,nx[i].end,(unsigned long long)nx[i].open); break; }
  vector<C> up; for(auto&c:nx) for(char b:{'0','1'}){ C d=c; d.r+=b; string s=string(d.l.rbegin(),d.l.rend())+(d.mid?'1':'0')+d.r; if(!no3(s)) continue; if(d.end){ up.push_back(d); continue; } for(char a:{'0','1','E'}){ C e=d; if(a=='E'){ if(e.l.empty()) continue; e.end=true; } else e.l+=a; string s2=string(e.l.rbegin(),e.l.rend())+(e.mid?'1':'0')+e.r; if(no3(s2)) up.push_back(e); } } cur.swap(up); } }
