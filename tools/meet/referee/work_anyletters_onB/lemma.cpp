// Items 1 and 3: Lemma 2 (four more letters) on every word; smallest sides; the count of nodes left in the stretch; turning.   usage: lemma NMAX
#include "own.h"
struct St{int b,e,z;};                                             // longest stretches: letters b..e-1, z nodes
static vector<St> stretches(const S&w){ vector<St> r; int m=w.size(); for(int ty=0;ty<2;ty++) for(int i=0;i<m;){ auto ok=[&](int j){ return ty==0? w[j]=='1' : w[j]!='1'&&(j==i||w[j]!=w[j-1]); }; if(!ok(i)){ i++; continue; } int j=i; while(j<m&&ok(j)) j++; r.push_back({i,j,nodes(w.substr(i,j-i))}); i=j; } return r; }
int main(int c,char**v){ int N=atoi(v[1]); map<int,array<long,5>> bad; long tested=0,ex=0,cl=0,shape=0,words11=0; map<int,S> first;
  for(int n=5;n<=N;n++) words(n,[&](const S&w){ for(auto&r:stretches(w)){ if(r.z<5||r.e-r.b<2) continue; if(r.z<11&&n>16) continue; int cutp=min(r.e,r.b+3); char x=w[cutp-1]; S add; for(int i=0;i<4;i++){ x= x=='1'?'1': x=='0'?'2':'0'; add+=x; } S u=w.substr(0,cutp)+add+w.substr(cutp); if(!K(u)) { shape++; continue; }
        G a(w),b(u); if(r.z>=11){ words11++; if(b.c[0]!=a.c[0]+4||b.c[1]!=a.c[1]+4||w.substr(0,3)!=u.substr(0,3)||w.substr(w.size()-3)!=u.substr(u.size()-3)||a.es()!=b.es()) shape++; }
        int A=a.c[0],C=a.c[a.es()]; for(int P=0;P<A-1;P++) for(int Q=0;Q<C;Q++){ if(!a.es()&&P==Q) continue; int e0=excl(a,P,Q); if(e0<0){ if(r.z>=11) cl++; continue; }
            auto cmp=[&](int Q2,int part){ int e1=excl(b,P,Q2); if(r.z>=11){ tested++; ex+=e0; } if(e1!=e0){ auto&z=bad[r.z]; z[part]++; if(!first.count(r.z)) first[r.z]=w+" ("+to_string(P)+","+to_string(Q)+")"; } };
            if(Q<C-1) cmp(Q,1); if(Q>=1&&!( !a.es()&&P==Q+4)) cmp(Q+4,2); } } });
  printf("Lemma 2, all words of 5..%d nodes: stretches of 11 or more nodes %ld, comparisons %ld (excluded %ld), clashes %ld, shape errors %ld\n",N,words11,tested,ex,cl,shape);
  for(auto&[z,a]:bad) printf("  stretch of %d nodes: part 1 fails %ld, part 2 fails %ld, first %s\n",z,a[1],a[2],first[z].c_str()); if(bad.empty()||bad.rbegin()->first<11) puts("  no failure at 11 or more nodes");
  // dropping the hypotheses "P not the top", "Q not the top" (1), "Q >= 1" (2)
  long d1=0,d2=0,d3=0; for(int n=11;n<=min(N,20);n++) words(n,[&](const S&w){ for(auto&r:stretches(w)) if(r.z>=11){ char x=w[r.b+2]; S add; for(int i=0;i<4;i++){ x= x=='1'?'1': x=='0'?'2':'0'; add+=x; } G a(w),b(w.substr(0,r.b+3)+add+w.substr(r.b+3)); int A=a.c[0],C=a.c[a.es()];
      for(int Q=1;Q<C-1;Q++) if(a.es()||Q!=A-1) d1+=excl(a,A-1,Q)!=excl(b,A-1,Q); for(int P=0;P<A-1;P++){ if(a.es()||P!=C-1) d2+=excl(a,P,C-1)!=excl(b,P,C-1); if(a.es()||P) d3+=(a.es()||P!=4)&&excl(a,P,0)!=excl(b,P,4); } } });
  printf("hypotheses dropped (to 20 nodes): P the top %ld failures, Q the top in (1) %ld, Q = 0 in (2) %ld\n",d1,d2,d3);
  // item 3: every word of >= 19 nodes begins (and ends) with a word of 19..21 nodes
  int lo[3]={99,99,99}; for(int n=19;n<=21;n++) words(n,[&](const S&w){ G t(w); for(int s=0;s<2;s++){ int k=(s==0)+(s==t.es()); lo[k]=min(lo[k],t.c[s]); if(3*t.c[s]+(k==0)<n){ puts("HAND BOUND WRONG"); exit(1); } } }); printf("smallest side at 19..21 nodes: no spine end %d, one %d, both %d; n <= 3S (S+1/3 without an end) holds\n",lo[0],lo[1],lo[2]);
  // (ii): sides of M-, and what is left of the stretch
  vector<S> en{""}; for(size_t i=0;i<en.size();i++) if(en[i].size()<3) for(int l=0;l<3;l++) en.push_back(en[i]+char('0'+l)); int ls=99,lr=99,diff=0; long cnt=0; for(auto&a:en) for(auto&e:en) for(int ty=0;ty<3;ty++){ S R; for(int L=1;;L++){ R+= ty==2?'1':((L+ty)&1)?'0':'2'; S w=a+R+e; int n=nodes(w); if(n>54) break; if(n<39||!K(w)) continue; cnt++; G t(w); ls=min({ls,t.c[0],t.c[1]}); diff=max(diff,abs(t.c[0]-t.c[1]));
        for(int i=0;i<=(int)w.size();i++) for(int j=0;i+j<=(int)w.size();j++){ int x=nodes(w.substr(0,i)),y=nodes(w.substr(w.size()-j)); if(x+y>19) break; int b=max<int>(i,a.size()),f=min<int>(w.size()-j,w.size()-e.size()); lr=min(lr,f>b?nodes(w.substr(b,f-b)):0); } } }
  printf("words a R e of 39..54 nodes: %ld; smallest side %d, largest difference of the sides %d; least number of nodes of R left after a tool %d\n",cnt,ls,diff,lr); }
