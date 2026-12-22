// mine.cpp : ALL fillings (a,b,t) with at most R zigzag runs; each is turned into a pattern, and the freedom of the pattern (solution space of its linear system) is computed.
//   mine M R [minfree]   prints distinct patterns of freedom >= minfree with one example, and per freedom counts
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <algorithm>
using namespace std; typedef long long ll; const ll P=1000003;
int M,T,R; bool us[200],oc[200]; int A;
struct Run{int leg,x0,L,dir,dl,k;}; // starts at node x0 (slot), first step dir*L, lengths change by dl, k arcs
vector<Run> rs; int c1,d1; // local slots 1..M ; x0 local
ll cnt[12]; ll sols; map<string,vector<int>> pats; int minfree; set<ll> cov; long covT[200][200];
ll pw(ll a,ll e){ll r=1;for(a%=P;e;e>>=1,a=a*a%P)if(e&1)r=r*a%P;return r;}
int rankp(vector<vector<ll>>&m){int r=0,n=m.size();if(!n)return 0;int c=m[0].size();for(int j=0;j<c&&r<n;j++){int p=-1;for(int i=r;i<n;i++)if(((m[i][j]%P)+P)%P){p=i;break;}if(p<0)continue;swap(m[p],m[r]);ll iv=pw((m[r][j]%P+P)%P,P-2);for(auto&x:m[r])x=((x%P+P)%P)*iv%P;for(int i=0;i<n;i++)if(i!=r){ll f=(m[i][j]%P+P)%P;if(f)for(int q=0;q<c;q++)m[i][q]=((m[i][q]-f*m[r][q])%P+P)%P;}r++;}return r;}
typedef vector<ll> V; // coefficients: m_1..m_n, t, const
void leaf(){ sols++; int n=rs.size(); int N=n+2; auto unit=[&](int i,ll c){V v(N,0);v[i]=c;return v;};
  auto add=[&](V a,const V&b,ll s=1){for(int i=0;i<N;i++)a[i]+=s*b[i];return a;};
  // blocks: value start, size vector ; length blocks: v arcs + runs ; slot blocks: c1,d1, odd/even nodes of runs
  struct B{int lo;V sz;int id;}; vector<B> lb,sb; V one=unit(N-1,1);
  lb.push_back({c1+T,one,0});lb.push_back({d1+T,one,1}); sb.push_back({c1,one,0});sb.push_back({d1,one,1});
  for(int i=0;i<n;i++){auto&r=rs[i];int lo=r.dl>0?r.L:r.L-r.k+1;V z=unit(i,2);z[N-1]=r.k%2;lb.push_back({lo,z,2+i});
    int no=(r.k+1)/2,ne=r.k/2;int y1=r.x0+r.dir*r.L;int s=r.dl; // node1=y1, node2=y1-dir*(L+dl)=x0-dir*dl ; node3=y1+dir*dl.. 
    V zo=unit(i,1);zo[N-1]=(r.k%2);V ze=unit(i,1);
    int so=r.dir*s; sb.push_back({so>0?y1:y1-no+1,zo,2+2*i}); if(ne||true){int y2=r.x0-r.dir*s;int se=-r.dir*s; if(ne)sb.push_back({se>0?y2:y2-ne+1,ze,3+2*i}); else {} }}
  auto lt=[](const B&a,const B&b){return a.lo<b.lo;}; sort(lb.begin(),lb.end(),lt);sort(sb.begin(),sb.end(),lt);
  vector<V> ls(n+2),ss(2*n+2); vector<char> has(2*n+2,0);V c=one;for(auto&b:lb){ls[b.id]=c;c=add(c,b.sz);} c=one;for(auto&b:sb){ss[b.id]=c;has[b.id]=1;c=add(c,b.sz);}
  vector<V> eq; V tt=unit(n,1);
  eq.push_back(add(add(ss[0],tt),ls[0],-1));eq.push_back(add(add(ss[1],tt),ls[1],-1));
  // position of the last node of each run / start nodes
  int prev=-1; V pos;
  auto hi=[&](V s,V z){return add(add(s,z),one,-1);};
  for(int i=0;i<n;i++){auto&r=rs[i]; if(i==0||rs[i-1].leg!=r.leg)pos=r.leg==0?ss[0]:ss[1];
    V zl=unit(i,2);zl[N-1]=r.k%2;V L=r.dl>0?ls[2+i]:hi(ls[2+i],zl); int so=r.dir*r.dl; V zo=unit(i,1);zo[N-1]=r.k%2;V ze=unit(i,1);
    V y1=so>0?ss[2+2*i]:hi(ss[2+2*i],zo); eq.push_back(add(add(pos,L,r.dir),y1,-1));
    V last; if(has[3+2*i]){V y2=so<0?ss[3+2*i]:hi(ss[3+2*i],ze); V w=y2;w=add(w,pos,-1);w[N-1]+=r.dir*r.dl;eq.push_back(w);
      if(r.k%2==0)last=so<0?hi(ss[3+2*i],ze):ss[3+2*i];}
    if(r.k%2)last=so>0?hi(ss[2+2*i],zo):ss[2+2*i]; pos=last;}
  vector<vector<ll>> m; for(auto&e:eq){m.push_back(vector<ll>(e.begin(),e.end()-1));}
  // runs with one arc have m fixed at 0 here (block of even nodes absent): add m_i=0
  for(int i=0;i<n;i++)if(rs[i].k==1){V e=unit(i,1);e.pop_back();m.push_back(e);}
  int f=n+1-rankp(m); if(f<0)f=0; if(f>11)f=11; cnt[f]++;
  if(f>=minfree){string s;char buf[80];for(int i=0;i<n;i++){auto&r=rs[i];sprintf(buf,"%d%c%c%d",r.leg,r.dir>0?'R':'L',r.dl>0?'+':'-',r.k==1?1:r.k%2+2);s+=buf;} s+="|";for(auto&b:lb){sprintf(buf,"%d,",b.id);s+=buf;}s+="|";for(auto&b:sb){sprintf(buf,"%d,",b.id);s+=buf;}
    covT[A][T]++; if(!pats.count(s)){vector<int>e={A,M-A,T,c1,d1};for(auto&r:rs){e.push_back(r.leg);e.push_back(r.dir*r.L);e.push_back(r.dl);e.push_back(r.k);}pats[s]=e;}}
}
void leg(int l,int used);
void go(int l,int used,int x){ // at node x of leg l ; may stop leg or start a new run
  if(l==0){A=used; if(A>=2||A==1)leg(1,used);} else if(used==M)leaf();
  if((int)rs.size()>=R||used==M)return;
  Run pr;bool same=rs.size()&&rs.back().leg==l;if(same)pr=rs.back();
  for(int dir=-1;dir<=1;dir+=2)for(int L=M;L>=1;L--){int y=x+dir*L;if(y<1||y>M||oc[y]||us[L])continue;
    int lastL=same?pr.L+(pr.k-1)*pr.dl:0,ld=same?(pr.k%2?pr.dir:-pr.dir):0;
    if(same&&dir==-ld&&(L==lastL+pr.dl||(pr.k==1&&abs(L-lastL)==1)))continue;   // that would have been the same run
    us[L]=oc[y]=1; rs.push_back({l,x,L,dir,-1,1}); go(l,used+1,y); 
    for(int dl=-1;dl<=1;dl+=2){int k=1,cx=y,cL=L,cd=dir;vector<pair<int,int>>st;rs.back().dl=dl;
      while(true){int nL=cL+dl,ny=cx-cd*nL;if(nL<1||nL>M||us[nL]||ny<1||ny>M||oc[ny])break;us[nL]=oc[ny]=1;st.push_back({nL,ny});cL=nL;cx=ny;cd=-cd;k++;Run sv=rs.back();rs.back().k=k;go(l,used+k,cx);rs.back()=sv;}
      for(auto&z:st)us[z.first]=oc[z.second]=0; rs.back().k=1;}
    rs.pop_back();us[L]=oc[y]=0;}
}
void leg(int l,int used){ if(used==M)return;for(int c=1;c<=M-T;c++)if(!oc[c]&&!us[c+T]){ if(l==1&&!us[M]&&c!=M-T)continue; oc[c]=us[c+T]=1;(l?d1:c1)=c;go(l,used+1,c);oc[c]=us[c+T]=0;}}
int main(int n,char**v){M=atoi(v[1]);R=atoi(v[2]);minfree=n>3?atoi(v[3]):3;
 for(T=n>4?atoi(v[4]):1;T<=(n>4?atoi(v[4]):M-2);T++)leg(0,0);
 fprintf(stderr,"M %d R %d fillings %lld by freedom:",M,R,sols);for(int i=0;i<12;i++)fprintf(stderr," %d:%lld",i,cnt[i]);fprintf(stderr," patterns kept %zu\n",pats.size());
 for(auto&p:pats){printf("%s ",p.first.c_str());for(int x:p.second)printf("%d ",x);puts("");}
 if(getenv("MAP"))for(int a=2;a<=M-2;a++){fprintf(stderr,"%2d ",a);for(int t=1;t<=M-2;t++)fputc(covT[a][t]?'#':'.',stderr);fputc('\n',stderr);}
}
