// closeup: "can these branches close up?"  Fixed nodes have given numbers; each unknown node hangs at a fixed or an unknown node.
// Look for numbers of the unknown nodes whose lengths are, as a set, these numbers (all large, all different).
// Method: every assignment "length of node u = number of node t(u)", with every sign, is a linear system; depth first, exact fractions.
// Input, one line per question:  N  F f1..fF  m par1..parm   (par = index of an unknown node 0..m-1, or -k for the k-th fixed node)
// Output per line:  0 (none), or  1 d : expressions ; numbers     (d = free numbers; x0, x1.. are the free ones)
// optional at the end of the line:  X  a b c (X times): one more edge a-b, and one more length c to be made (a debt)
// and after that, optional:  S k r m : exactly one unknown node, with number = r mod m, is paid by a length that is k larger (a "site");
// no other number within 600 above it (k more nodes will get these numbers)
// usage: closeup [mind] [budget]     mind = least number of free numbers wanted (default 0)
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 LL;
struct Q{ll n,d;}; static Q mk(LL n,LL d){if(d<0){n=-n;d=-d;}LL a=n<0?-n:n,b=d;while(b){LL t=a%b;a=b;b=t;}if(a==0)a=1;return {(ll)(n/a),(ll)(d/a)};}
static Q sub(Q a,Q b){return a.d==b.d&&a.d==1?Q{a.n-b.n,1}:mk((LL)a.n*b.d-(LL)b.n*a.d,(LL)a.d*b.d);}
static Q mul(Q a,Q b){return mk((LL)a.n*b.n,(LL)a.d*b.d);} static Q dvd(Q a,Q b){return mk((LL)a.n*b.d,(LL)a.d*b.n);}
typedef vector<Q> V; static V vsub(const V&a,const V&b){V r(a.size());for(size_t i=0;i<a.size();i++)r[i]=sub(a[i],b[i]);return r;}
mt19937_64 rg(5); int mind=0; ll budget=300000, cnt; ll N; int m; vector<ll> fx; vector<int> par; vector<ll> sol; string expr; int dimsol; int ne; vector<array<ll,3>> ex; bool hasS; ll Sk,Sr,Sm; int site; bool over; ll LOW;
struct Row{int p;V r;};
ll lowdiv=80;
static bool leafsol(const vector<Row>&rows,const vector<V>&ine){
  vector<int> isp(m,-1);for(size_t i=0;i<rows.size();i++)isp[rows[i].p]=i;vector<int> fr;for(int i=0;i<m;i++)if(isp[i]<0)fr.push_back(i);
  int d=fr.size();if(d<mind)return false;vector<double> c(m);double L=LOW,H=N;int ok=0;vector<double> g(m);
  // range test with real numbers
  static uniform_real_distribution<double> U(0,1);
  for(int t=0;t<(d?60*d*d:1)&&!ok;t++){for(int i:fr)c[i]=L+(H-L)*U(rg);bool b=true;for(auto&R:rows){double s=-(double)R.r[m].n/R.r[m].d;for(int j:fr)if(R.r[j].n)s-=(double)R.r[j].n/R.r[j].d*c[j];c[R.p]=s;if(s<L||s>=H-1){b=false;break;}}
    if(b)for(auto&v:ine){double s=(double)v[m].n/v[m].d;for(int j=0;j<m;j++)if(v[j].n)s+=(double)v[j].n/v[j].d*c[j];if(s<=LOW*0.2){b=false;break;}}
    if(b){ok=1;g=c;}}
  if(!ok)return false;
  vector<ll> x(m);int T=d?4000:1;
  for(int t=0;t<T;t++){double w=t%3==0?0.3:0.06;for(int i:fr){double a=d?g[i]+(U(rg)-.5)*w*N*(t%2?1:.3):0;x[i]=(ll)a;if(x[i]<LOW||x[i]>=N)goto nx;}
    {bool b=true;for(auto&R:rows){LL den=R.r[m].d;for(int j:fr)den=den/__gcd((ll)den,R.r[j].d)*R.r[j].d;LL s=-(LL)R.r[m].n*(den/R.r[m].d);for(int j:fr)s-=(LL)R.r[j].n*(den/R.r[j].d)*x[j];if(s%den){b=false;break;}s/=den;if(s<LOW||s>=N-50){b=false;break;}x[R.p]=(ll)s;}
    if(!b)continue;
    vector<ll> y=x;sort(y.begin(),y.end());for(int i=0;i+1<m;i++)if(y[i+1]==y[i])b=false;
    for(ll f:fx)if(binary_search(y.begin(),y.end(),f))b=false;
    if(!b)continue;
    vector<ll> le;auto val=[&](ll k){return k<0?fx[-k-1]:x[k];};for(int u=0;u<m;u++)le.push_back(llabs(val(par[u])-x[u]));for(auto&e:ex){le.push_back(llabs(val(e[0])-val(e[1])));y.push_back(e[2]);}if(hasS){if(site<0||((x[site]-Sr)%Sm))continue;bool cl=false;for(ll q:x)cl|=q>x[site]&&q<=x[site]+600;for(ll q:fx)cl|=q>x[site]&&q<=x[site]+600;if(cl)continue;for(auto&q:y)if(q==x[site]){q+=Sk;break;}}sort(y.begin(),y.end());sort(le.begin(),le.end());if(le!=y)continue;
    sol=x;dimsol=d;ostringstream o;vector<string> nm(m);for(size_t a=0;a<fr.size();a++)nm[fr[a]]="x"+to_string(a);
    for(int i=0;i<m;i++){if(i)o<<", ";if(isp[i]<0){o<<nm[i];continue;}const V&r=rows[isp[i]].r;bool f=true;for(int j:fr)if(r[j].n){ll n=-r[j].n,dd=r[j].d;o<<(n<0?"-":f?"":"+");if(llabs(n)!=1||dd!=1){o<<llabs(n);if(dd!=1)o<<"/"<<dd;}o<<nm[j];f=false;}ll n=-r[m].n;if(n||f){if(n>=0&&!f)o<<"+";o<<n;if(r[m].d!=1)o<<"/"<<r[m].d;}}
    if(hasS)o<<" site "<<site;expr=o.str();return true;}
    nx:;}
  return false;}
static V form(int k){V r(m+1,Q{0,1});if(k<0)r[m]=Q{fx[-k-1],1};else r[k]=Q{1,1};return r;}
static bool go(int k,const vector<int>&ord,unsigned mask,const vector<Row>&rows,vector<V>&ine){
  if(k==ne)return leafsol(rows,ine);
  if(++cnt>budget){over=true;return false;}
  int u=ord[k];int s0=rg()&1;
  for(int si=0;si<2;si++){int s=(si^s0)?1:-1;int A=u<m?par[u]:(int)ex[u-m][0],B=u<m?u:(int)ex[u-m][1];if(A<0&&B>=0){ll f=fx[-A-1];if(f<1000&&s==1)continue;if(f>N-1000&&s==-1)continue;}
    V d=vsub(form(A),form(B));if(s<0)for(auto&q:d)q.n=-q.n;
    int off=rg()%ne;for(int ti=0;ti<ne;ti++){int t=(ti+off)%ne;if(mask>>t&1)continue;for(int sh=0;sh<=(hasS&&site<0&&t<m?1:0);sh++){V r=d;if(sh)site=t;if(sh)r[m]=sub(r[m],Q{Sk,1});if(t<m)r[t]=sub(r[t],Q{1,1});else r[m]=sub(r[m],Q{ex[t-m][2],1});
      for(auto&R:rows)if(r[R.p].n){Q c=r[R.p];for(int j=0;j<=m;j++)if(R.r[j].n)r[j]=sub(r[j],mul(c,R.r[j]));}
      int pv=-1;for(int i=0;i<m;i++)if(r[i].n){pv=i;break;}
      ine.push_back(d);if(t>=m)ine.back()=V(m+1,Q{0,1}),ine.back()[m]=Q{N,1};bool good=false;
      if(pv<0){if(r[m].n==0)good=go(k+1,ord,mask|1u<<t,rows,ine);}
      else if((int)rows.size()+1<=m-mind){Q c=r[pv];int nz=0;for(auto&q:r)q=q.n?dvd(q,c):q;for(int i=0;i<m;i++)nz+=r[i].n!=0;bool bad=false;
        if(nz==1){double v=-(double)r[m].n/r[m].d;if(v<LOW||v>=N-50)bad=true;}
        if(!bad){vector<Row> nr;nr.reserve(rows.size()+1);for(auto&R:rows){Row z=R;if(z.r[pv].n){Q e=z.r[pv];for(int j=0;j<=m;j++)if(r[j].n)z.r[j]=sub(z.r[j],mul(e,r[j]));int q=0;for(int i=0;i<m;i++)q+=z.r[i].n!=0;if(q==1){double v=-(double)z.r[m].n/z.r[m].d;if(v<LOW||v>=N-50){bad=true;break;}}}nr.push_back(z);}
          if(!bad){nr.push_back({pv,r});good=go(k+1,ord,mask|1u<<t,nr,ine);}}}
      ine.pop_back();if(good)return true;if(sh)site=-1;if(over)return false;}}}
  return false;}
int main(int c,char**a){if(c>1)mind=atoi(a[1]);if(c>2)budget=atoll(a[2]);if(c>3)lowdiv=atoll(a[3]);string line;
  while(getline(cin,line)){istringstream in(line);int F;if(!(in>>N>>F))continue;fx.resize(F);for(auto&f:fx)in>>f;in>>m;par.resize(m);for(auto&p:par)in>>p;int X=0;in>>X;ex.assign(X,{0,0,0});for(auto&e:ex)in>>e[0]>>e[1]>>e[2];string w;hasS=false;site=-1;if(in>>w&&w=="S"){hasS=true;in>>Sk>>Sr>>Sm;}ne=m+X;LOW=N/lowdiv;
    if(m==0){vector<ll> a,b;for(auto&e:ex){a.push_back(llabs(fx[-e[0]-1]-fx[-e[1]-1]));b.push_back(e[2]);}sort(a.begin(),a.end());sort(b.begin(),b.end());puts(a==b?"1 0 : ; ":"0 none");fflush(stdout);continue;}bool ok=false,anyover=false;for(int rep=0;rep<4&&!ok;rep++){vector<int> ord(ne);iota(ord.begin(),ord.end(),0);if(rep)shuffle(ord.begin(),ord.end(),rg);cnt=0;over=false;site=-1;vector<V> ine;ok=go(0,ord,0,{},ine);anyover|=over;if(!over)break;}
    if(!ok)puts(anyover?"0 budget":"0 none");else{printf("1 %d : %s ;",dimsol,expr.c_str());for(ll x:sol)printf(" %lld",x);puts("");}fflush(stdout);}}
