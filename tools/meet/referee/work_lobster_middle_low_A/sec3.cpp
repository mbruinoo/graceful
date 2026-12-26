// Referee A: section 3 to 5 of lobster_middle_low.md on concrete random irregular words, from the text. Pairs (p,q) at distance >= C.
// For each reading not settled by one cut: C0, C1, usable letters, i*, (S1)/(S2), Lemma A, sizes of R, e1, conditions 1 and 2, room in one of the two readings, hypotheses of H and L.
// usage: sec3 C lettersmin lettersmax words seed
#include <bits/stdc++.h>
using namespace std;typedef vector<int> V;mt19937_64 rg;
static int own(int l){return l==2?2:1;}static int oth(int l){return l?1:0;}
struct W{V l;V a,b;int n;}; // prefix counts, side 0 = first letter's side for reading 1
static W mk(const V&l,int s0){W w;w.l=l;w.a={0};w.b={0};for(size_t i=0;i<l.size();i++){int s=s0^(i&1);int x=s?oth(l[i]):own(l[i]),y=s?own(l[i]):oth(l[i]);w.a.push_back(w.a.back()+x);w.b.push_back(w.b.back()+y);}w.n=l.size();return w;}
static bool irr(const V&l){int n=l.size();for(int i=0;i+3<=n;i++)if(!l[i]&&!l[i+1]&&!l[i+2])return false;for(int i=0;i+6<=n;i++){bool o=true,t=true;for(int j=0;j<6;j++){o&=l[i+j]==1;t&=(l[i+j]!=1)&&(j==0||l[i+j]!=l[i+j-1]);}if(o||t)return false;}return true;}
static map<string,long> C_;static void chk(bool ok,const char*s,const W&w,int p,int q){C_[string(s)+(ok?" ok":" FAILS")]++;if(!ok&&C_[string(s)+" FAILS"]<3){printf("%s: ",s);for(int x:w.l)printf("%d",x);printf(" p%d q%d\n",p,q);}}
// one-cut statement for some cut (sizes >=20 each side)
static bool onecut(const W&w,int p,int q){int n=w.n;for(int c=1;c<n;c++){int d=w.a[c]-1-p,e=q-w.b[c];if(d<0||e<0)continue;if((d==0&&e>=5)||(e==0&&d>=5))continue;if(w.a[c]+w.b[c]<20||w.a[n]+w.b[n]-w.a[c]-w.b[c]<20)continue;return true;}return false;}
static W rev(const W&w){V l(w.l.rbegin(),w.l.rend());return mk(l,0);} // last letter stood on side 1, which becomes the new side 0
// result 0 near end (H/L), 1 four pieces with room, 2 no room
static int reading(const W&w,int p,int q,int C){int n=w.n,A=w.a[n],B=w.b[n];auto win=[&](int i){for(int j=i+1;j<=n;j++)if(w.a[j]-w.a[i]>p)return j;return -1;}; // letters 0-based, window [i,j)
  vector<int> we(n);for(int i=0;i<n;i++)we[i]=win(i);auto heavy=[&](int i){return we[i]>0&&w.b[we[i]]-w.b[i]>q;};
  chk(heavy(0),"C0 first window heavy",w,p,q);for(int i=0;i<n;i++)if(A-w.a[i]<=p)chk(B-w.b[i]<=q,"C1",w,p,q);
  auto us=[&](int i){return i>=1&&B-w.b[i]>=q+1&&we[i]>0&&A+B-w.a[we[i]]-w.b[we[i]]>=19;};
  chk(us(1),"letter 2 usable",w,p,q);int is=1;for(int i=1;i<n;i++)if(us(i))is=i;for(int i=1;i<=is;i++)if(!us(i))chk(false,"usable is an initial run",w,p,q);
  auto hyp=[&](int I,bool H){int j=we[I];int da=w.a[j]-w.a[I]-p,db=w.b[j]-w.b[I]-q;int ra=A-w.a[j],rb=B-w.b[j];chk(da==1||da==2,"da",w,p,q);chk(w.a[j]-w.a[j-1]>=da,"last letter of W",w,p,q);
    if(H){chk(db==1||db==2,"H: db",w,p,q);chk(w.b[I+1]-w.b[I]>=db,"H: first letter of W",w,p,q);chk(ra+rb<=25,"H: R at most 25",w,p,q);}
    else{chk(db<=0&&db>=1-rb,"L: db",w,p,q);chk(ra+rb<=18,"L: R at most 18",w,p,q);}
    chk(w.a[I]>=C+1-da-ra&&w.b[I]>=C+1-db-rb&&I>=1,"sizes of F",w,p,q);chk(j-I>=22,"W 22 letters",w,p,q);
    bool ok=true;for(int s=I+1;s<n;s++)for(int e=s+1;e<=n;e++){if(w.a[e-1]-w.a[s]<=p&&w.b[e]-w.b[s]>q)ok=false;}chk(ok,"later runs light",w,p,q);C_[string(H?"-> H, R=":"-> L, R=")+to_string(ra+rb)]++;};
  int lh=-1;for(int i=0;i<n;i++)if(heavy(i))lh=i;
  if(is+1<n&&B-w.b[is+1]>=q+1){C_["S2"]++;chk(we[is+1]>0,"S2 window exists",w,p,q);if(lh>is)hyp(lh,true);else hyp(is+1,false);return 0;}
  C_["S1"]++;chk(is+1>=22,"i* >= 22",w,p,q);auto good=[&](int i){for(int j=i+1;j<=n;j++)if(w.a[j]-w.a[i]==p&&w.b[j]-w.b[i]<=q-1)return j;return -1;};
  int i=-1;for(int t=is;t>=is-6&&t>=1;t--)if(heavy(t)||good(t)>0){i=t;break;}chk(i>=0,"one of the seven is good or heavy",w,p,q);if(i<0)return 0;
  chk(w.b[is+1]-w.b[i]<=9,"Lemma A: b(L)<=9",w,p,q);chk(w.b[is+1]+w.a[is+1]-w.b[i]-w.a[i]<=17,"Lemma A: |L|<=17",w,p,q);C_["b(L)="+to_string(w.b[is+1]-w.b[i])]++;
  if(heavy(i)){chk(lh==i,"last heavy",w,p,q);C_["S1 -> H"]++;hyp(i,true);return 0;}
  int j=good(i),e1=B-w.b[i]-q;chk(e1>=1&&e1<=9,"1<=e1<=9",w,p,q);int ax=w.a[1],bx=w.b[1];int bM=w.b[j]-w.b[i],ay=A-w.a[j],by=B-w.b[j],bN=w.b[i]-w.b[1],q1=q-bM-bx;
  chk(we[i]-j>=1&&we[i]-j<=2,"M is W without 1 or 2 letters",w,p,q);chk(ay+by>=20&&bN>=23&&p>=20,"condition 1",w,p,q);chk(q1>=0&&q1<by&&(q1>0||w.l[0]!=0),"condition 2",w,p,q);
  bool r=p>=by+bx+1&&bM>=ay+ax+1&&bN>=ay+ax;C_[r?"room":"no room"]++;return r?1:2;}
// AIM=1: 2 to 4 stretches of strongly different slope (side 0 rich or side 1 rich), regular parts broken as rarely as the rules allow
static V steep(int L){V v;int k=2+rg()%3;vector<int> at{0};for(int i=1;i<k;i++)at.push_back(rg()%L);at.push_back(L);sort(at.begin(),at.end());vector<int> dir(k),nz(k);for(int i=0;i<k;i++)dir[i]=rg()%2,nz[i]=1+rg()%12;
  if(atoi(getenv("AIM"))==2){at.assign({0,(int)(rg()%(L/2)),(int)(L-8-rg()%33),L});k=3;dir={(int)(rg()%2),1,0};nz={(int)(1+rg()%30),1+(int)(rg()%4),1+(int)(rg()%4)};if(at[1]>at[2])at[1]=at[2];}
  for(int tr=0;(int)v.size()<L&&tr<100*L;tr++){int i=v.size(),g=0;while(at[g+1]<=i)g++;int s=(i&1)^dir[g];int l=(int)(rg()%30)<nz[g]?rg()%3:(s?0:2);v.push_back(l);V t(v.end()-min<int>(6,v.size()),v.end());if(!irr(t)){v.back()=rg()%3;t=V(v.end()-min<int>(6,v.size()),v.end());if(!irr(t))v.pop_back();}}return v;}
static V word(int L){if(getenv("AIM"))return steep(L);V v;int mode=rg()%4;double x[2][3];for(auto&t:x)for(double&y:t)y=(rg()%1000+1)/1000.0;if(mode==1){x[0][1]=x[1][1]=.05;x[0][0]=x[1][2]=.05;}if(mode==2){for(auto&t:x)for(double&y:t)y*=y*y;}V per;if(mode==3){int k=3+rg()%7;for(int i=0;i<k;i++)per.push_back(rg()%3);}
  int cut=mode==1?rg()%L:L;for(int tries=0;(int)v.size()<L&&tries<100*L;tries++){int i=v.size();int s=(i&1)^(i>=cut);int l;if(mode==3&&rg()%30)l=per[i%per.size()];else{double r=(rg()%10000)/10000.0*(x[s][0]+x[s][1]+x[s][2]);l=r<x[s][0]?0:r<x[s][0]+x[s][1]?1:2;}
    v.push_back(l);V t(v.end()-min<int>(6,v.size()),v.end());if(!irr(t))v.back()=rg()%3,t=V(v.end()-min<int>(6,v.size()),v.end());if(!irr(t))v.pop_back();}return v;}
int main(int c,char**a){int C=atoi(a[1]),lo=atoi(a[2]),hi=atoi(a[3]),N=atoi(a[4]);rg.seed(atoi(a[5]));long pairs=0,cut=0;for(int t=0;t<N;t++){int L=lo+rg()%(hi-lo+1);L-=L&1;V l=word(L);if((int)l.size()!=L||!irr(l))continue;W w=mk(l,0);int A=w.a[L],B=w.b[L];if(A<2*C+1||B<2*C+1)continue;W r=rev(w);
    for(int p=C;p<=A-1-C;p++)for(int q=C;q<=B-1-C;q++){if(p+q<(A+B)/2.0-1)continue;pairs++;if(onecut(w,p,q)||onecut(r,q,p)){cut++;continue;}int x=reading(w,p,q,C),y=reading(r,q,p,C);if(x==2&&y==2)chk(false,"room in one of the two readings",w,p,q);else C_["pair settled"]++;}}
  printf("C=%d pairs %ld, one cut %ld\n",C,pairs,cut);for(auto&x:C_)printf("  %s: %ld\n",x.first.c_str(),x.second);}
