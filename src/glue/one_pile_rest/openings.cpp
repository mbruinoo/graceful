// openings of a small tree: node 0 = p on 0, node v given; numbers -i (lows), N-c (tops), small s, or M (left open).
// input line: n v par[1..n-1] must[0..n-1] O C S cap ; must=1: node has to get a number.  output: one line per opening, "L" number codes; end "."
#include <bits/stdc++.h>
using namespace std;
int n,v,par_[128],must_[128],O,C,S; long cap,cnt; int o; 
const int FREE=9999, TOP=1000; // value: low/small x in [-o..S]; top N-c stored as TOP+c
int val[128]; bool lowu[64]; int topu[64]; bool prom[64]; bool paid[64]; vector<int> kids[128]; bool slen[64],snum[64];
set<string> seen;
bool isTop(int a){return a!=FREE&&a>=TOP;}
void emit(){
  for(int i=0;i<n;i++) if(must_[i]&&val[i]==FREE) return;
  string s; for(int i=0;i<n;i++){ s+= val[i]==FREE?string("M"):isTop(val[i])?"T"+to_string(val[i]-TOP):to_string(val[i]); s+=' '; }
  if(seen.insert(s).second){ puts(s.c_str()); cnt++; }
}
// phase 2: small numbers for open nodes hanging at small/low nodes; also an edge length may not repeat
void small(){
  // find an open node with a low/small parent (not p unless must)
  for(int i=1;i<n;i++) if(val[i]==FREE && val[par_[i]]!=FREE && !isTop(val[par_[i]]) && (par_[i]!=0||must_[i])){
    int P=val[par_[i]];
    for(int x=1;x<=S;x++) if(!lowu[x+32]){ val[i]=x; lowu[x+32]=1; bool ok=1; for(int k:kids[i]) if(isTop(val[k])) ok=0; if(ok) small(); val[i]=FREE; lowu[x+32]=0; if(cnt>=cap) return; }
    return;
  }
  // small lengths
  set<int> L; for(int i=1;i<n;i++){ int a=val[i],b=val[par_[i]]; if(a==FREE||b==FREE||isTop(a)||isTop(b)) { if(a!=FREE&&b!=FREE&&isTop(a)&&isTop(b)) return; continue;} if(!L.insert(abs(a-b)).second) return; }
  set<int> A; for(int i=1;i<n;i++) if(val[i]!=FREE&&!isTop(val[i])&&val[i]>0) A.insert(val[i]);
  int miss=0; for(int a:A) if(!L.count(a)) miss++; for(int l:L) if(!A.count(l)) return; if(miss>1) return;
  emit();
}
void finish(){ for(int i=1;i<=o;i++) if(!lowu[32-i]) return; small(); }
// process length N-l, l=0,1,...
void rec(int l){
  if(cnt>=cap) return;
  // stop here? all used tops must be paid, no promises
  { bool ok= l>=o; if(ok) for(int c=0;c<=C&&ok;c++){ if(topu[c]>=0&&!paid[c]) ok=0; if(prom[c]&&topu[c]<0) ok=0; } if(ok){ // no edge low-top unpaid: every assigned edge low/top must be registered
      bool good=1; for(int i=1;i<n&&good;i++){int a=val[i],b=val[par_[i]]; if(a==FREE||b==FREE) continue; if(isTop(a)!=isTop(b)){int c=(isTop(a)?a:b)-TOP,x=isTop(a)?b:a; if(c+x>=l) good=0;} if(isTop(a)&&isTop(b)) good=0;}
      if(good) finish(); } }
  if(l>C) return;
  // length N-l must be paid if l<o or number used
  bool mustpay = l<o || topu[l]>=0;
  // existing assigned edge with this length?
  int ex=0; for(int i=1;i<n;i++){int a=val[i],b=val[par_[i]]; if(a==FREE||b==FREE||isTop(a)==isTop(b)) continue; int c=(isTop(a)?a:b)-TOP,x=isTop(a)?b:a; if(c+x==l) ex++;}
  if(ex>1) return;
  auto pay=[&](){ paid[l]=1; bool p0=prom[l]; if(l>=o&&topu[l]<0) prom[l]=1; rec(l+1); prom[l]=p0; paid[l]=0; };
  if(ex==1){ pay(); return; }
  if(!mustpay) rec(l+1);
  // choose an edge: low/small x, top c=l-x   (N-c-x = N-l)
  for(int i=1;i<n;i++) for(int d=0;d<2;d++){ int lo=d?i:par_[i],hi=d?par_[i]:i; if(hi==0) continue;
    int a=val[lo],b=val[hi]; if(a!=FREE&&isTop(a)) continue; if(b!=FREE&&!isTop(b)) continue; if(a!=FREE&&b!=FREE) continue;
    for(int x=(a!=FREE?a:-o);x<=(a!=FREE?a:S);x++){ int c=l-x; if(a==FREE&&(x==0||lowu[x+32])) continue; if(c<o||c>C) continue; if(b!=FREE?b-TOP!=c:topu[c]>=0) continue;
      if(c<l&&b==FREE&&!paid[c]) continue;   // the number N-c appears after its length was passed
      val[lo]=x; val[hi]=TOP+c; bool A=a==FREE,B=b==FREE; if(A) lowu[x+32]=1; if(B) topu[c]=hi;
      // new edges made by these numbers may not have a length already passed
      bool ok=1; for(int i2=1;i2<n&&ok;i2++){int p=val[i2],q=val[par_[i2]]; if(p==FREE||q==FREE) continue; if(isTop(p)&&isTop(q)){ok=0;break;} if(isTop(p)==isTop(q)) continue; int cc=(isTop(p)?p:q)-TOP,xx=isTop(p)?q:p; if(cc+xx<l&&i2!=i){ // must be an edge already counted
            bool isnew=(A&&(i2==lo||par_[i2]==lo))||(B&&(i2==hi||par_[i2]==hi)); if(isnew) ok=0; } }
      if(ok) pay();
      val[lo]=a; val[hi]=b; if(A) lowu[x+32]=0; if(B) topu[c]=-1; if(cnt>=cap) return;
    } }
}
int main(){ while(scanf("%d %d",&n,&v)==2){ for(int i=0;i<n;i++) kids[i].clear(); for(int i=1;i<n;i++){scanf("%d",par_+i);kids[par_[i]].push_back(i);} for(int i=0;i<n;i++) scanf("%d",must_+i); scanf("%d %d %d %ld",&O,&C,&S,&cap);
  seen.clear(); cnt=0; for(o=1;o<=O;o++) for(int t=0;t<2;t++){ for(int i=0;i<n;i++) val[i]=FREE; memset(lowu,0,sizeof lowu); memset(topu,-1,sizeof topu); memset(prom,0,sizeof prom); memset(paid,0,sizeof paid);
    val[0]=0; lowu[32]=1; if(t==0){val[v]=-o; lowu[32-o]=1;} else {val[v]=TOP+o; topu[o]=v;} rec(0);
    }
  puts("."); fflush(stdout);} }
