// Complete normalized rank-four k=2 profile/column-pivot envelope replay.
// Emit surviving profile-plane keys to stdout; audit counts to stderr.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using A=array<int,10>;using B=array<int,16>;using P=array<int,4>;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int a,int u){return __builtin_parity((unsigned)(u&(a>>1)))^(a&1);}
void require(bool x,const char*s){if(!x){cerr<<s<<"\n";exit(1);}}
int cap(int w,int d){return w<=2?min(4,1<<(2-w+d)):0;}
vector<P>L,C;vector<A>piv;
long long profiles=0,base=0,mp=0,me=0,ep=0,ee=0;
map<pair<int,int>,long long>hist;
set<A> keys;
void test(A a,B I,B w,P l,P c){
 int min3=99;for(int u:c){int n=0,h=0;for(int v:l){n+=w[u^v]<=2;h+=w[u^v]==3;}if(!n)return;if(n==1)min3=min(min3,h);}
 if(min3<=1)return;
 base++;
 bool mass=false,pass=false;
 for(auto p:piv){
  int outside=0;for(int i=0;i<10;i++)if(a[i]<2)outside+=p[i];
  if(!outside)continue;
  B hi{},m{},lo{};
  for(int u=0;u<16;u++){for(int i=0;i<10;i++)if(I[u]>>i&1)hi[u]+=p[i];m[u]=cap(w[u],hi[u]);}
  bool ok=true;for(int u:c){int n=0;for(int v:l)n+=m[u^v];if(n<4)ok=false;}if(!ok)continue;
  mass=true;me++;
  vector<int>sel;for(int i=0;i<10;i++)for(int j=0;j<p[i];j++)sel.push_back(i);
  P support;support.fill(1023);
  for(int u:c){int n=0;for(int v:l)n+=m[u^v];for(int v:l){v^=u;int need=4-n+m[v];if(need<=0||!m[v])continue;int d=0;while((1<<(2-w[v]+d))<need)d++;if(d==hi[v])for(int j=0;j<4;j++)if(I[v]>>sel[j]&1)support[j]&=I[v];}}
  for(int u=0;u<16;u++)for(int j=0;j<4;j++){require(support[j]>>sel[j]&1,"pivot");if(!(support[j]&~I[u]))lo[u]++;}
  // No nonlinear fourth-bit contribution from d>=2 exponent-three flags.
  for(int u:c){
   vector<int>low,tri;for(int v:l){v^=u;if(w[v]<=2)low.push_back(v);if(w[v]==3&&lo[v]<=1)tri.push_back(v);}
   if(low.size()==1&&tri.size()<2)ok=false;
   if(low.size()==2&&tri.empty())ok=false;
   if(low.size()==2&&(m[low[0]]<2||m[low[1]]<2)){
    int v=m[low[0]]<2?low[0]:low[1];
    if(tri.size()+(lo[v]<=1)<2)ok=false;
   }
  }
  if(ok){ee++;pass=true;}
 }
 mp+=mass;ep+=pass;
 if(pass){require(a[4]==0&&a[5]==0&&a[6]==0&&a[7]==0&&a[8]==0&&a[9]>1,"five emitting positions only");hist[{count_if(a.begin(),a.end(),[](int x){return x>1;}),w[0]==0}]++;keys.insert(a);for(int x:a)cout<<x<<",";cout<<" L ";for(int x:l)cout<<x<<",";cout<<"\n";}
}
int main(){
 for(int x=1;x<16;x++)for(int y=x+1;y<16;y++)if(y<(x^y)){L.push_back({0,x,y,x^y});P c{};int j=0;for(int u=0;u<16;u++)if(u==min({u,u^x,u^y,u^x^y}))c[j++]=u;require(j==4,"cells");C.push_back(c);}
 A p{};auto rp=[&](auto&&self,int j,int rem)->void{if(j==10){if(!rem&&accumulate(p.begin()+4,p.end(),0)>0)piv.push_back(p);return;}for(int i=0;i<=min(2,rem);i++){p[j]=i;self(self,j+1,rem-i);}};rp(rp,0,4);
 A a{2,4,8,16};auto rec=[&](auto&&self,int j,int lo)->void{if(j<10){for(int x=lo;x<32;x++){a[j]=x;self(self,j+1,x);}return;}int r=count_if(a.begin(),a.end(),[](int v){return v>1;});if(r<5||r>9)return;profiles++;B I{},w{};int n=0;for(int u=0;u<16;u++){for(int i=0;i<10;i++)I[u]|=bit(a[i],u)<<i;w[u]=pc(I[u]);n+=w[u]<=2;}if(n<4)return;for(int l=0;l<35;l++)test(a,I,w,L[l],C[l]);};rec(rec,4,0);
 cerr<<"profiles "<<profiles<<" base "<<base<<" mass "<<mp<<" ext "<<me<<" pass "<<ep<<" ext "<<ee<<" unique "<<keys.size()<<"\n";
 for(auto [h,n]:hist)cerr<<h.first<<" emit zero "<<h.second<<" : "<<n<<"\n";
 require(profiles==701617&&base==2355,"predecessor census");
 require(mp==1733&&me==108987&&ep==306&&ee==27730&&keys.size()==28,"common pivot census");
 require(hist==map<pair<int,int>,long long>{{{5,0},170},{{5,1},136}},"residual zero-present/absent");
}
