// Exact normalized affine flag census for rank-four k=3 and k=4.
// See RANK_FOUR_ISOLATED_CELL.md. No enumeration of independent packet phases.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
void require(bool good,const char* msg){if(!good){cerr<<msg<<"\n";exit(1);}}
int bit(int a,int u){return __builtin_parity((unsigned)(u&(a>>1)))^(a&1);}
int block(int x,int y){
 int s=y&1;
 int Y=(y&14)==0, X=(x&14)==0;
 return __builtin_parity((unsigned)(x&y))^((1^s)&Y)^(s&X);
}
int main(){
 array<int,10>a{2,4,8,16};
 long long allprofiles=0,lowprofiles=0,covered=0,k4cover=0;
 map<int,long long> isolated,zero;
 auto rec=[&](auto&&self,int j,int lo)->void{
  if(j<10){for(int v=lo;v<32;v++){a[j]=v;self(self,j+1,v);}return;}
  int r=count_if(a.begin(),a.end(),[](int v){return v>1;});
  if(r<5||r==10)return;
  allprofiles++;
  array<int,16>w{};int low=0;
  for(int u=0;u<16;u++){
   for(int i=0;i<10;i++)w[u]+=bit(a[i],u);
   if(w[u]<=2)low++;
  }
  if(low==16)k4cover++;
  if(low<8)return;
  lowprofiles++;
  for(int l=1;l<16;l++){
   bool ok=true;int q=0;
   for(int u=0;u<16;u++)if(u<(u^l)){
    int v=u^l;
    if(min(w[u],w[v])>2){ok=false;break;}
    if(min(w[u],w[v])<=2&&max(w[u],w[v])>=4)q++;
   }
   if(!ok)continue;
   covered++;isolated[q]++;zero[w[0]==0]++;
   require(q>=2,"isolated signed cell");
  }
 };
 rec(rec,4,0);
 require(allprofiles==701617&&lowprofiles==34&&covered==41&&k4cover==0,"full flag census");
 require(isolated==map<int,long long>{{2,12},{4,12},{5,5},{8,12}},"isolated histogram");
 require(zero==map<int,long long>{{0,24},{1,17}},"zero present/absent");
 int checks=0;
 for(int x=0;x<16;x++)for(int y=0;y<16;y++)if((y&3)==2){
  require(block(x,y)==__builtin_parity((unsigned)(x&y)),"sharp coordinate slice");
  checks++;
 }
 require(checks==64,"slice cardinality");
 // Both switch values retain cubic symbol when only the switch is fixed.
 for(int s=0;s<2;s++){
  int cube=0;
  for(int b=0;b<8;b++)cube^=s?block(b<<1,1):block(0,b<<1);
  require(cube==1,"switch-only cubic");
 }
 cout<<"profiles "<<allprofiles<<" low-cover profiles "<<lowprofiles<<" profile-line pairs "<<covered<<" k4 cover "<<k4cover<<"\n";
 for(auto [q,n]:isolated)cout<<"isolated cells "<<q<<" : "<<n<<"\n";
 cout<<"zero absent "<<zero[0]<<" zero present "<<zero[1]<<" sharp block checks "<<checks<<"\nPASS\n";
}
