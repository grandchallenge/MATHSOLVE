// Rank-six d=2, one exponent-two and no exponent-one label in every cell.
#include <array>
#include <vector>
#include <set>
#include <map>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
using U64=uint64_t;
int par(U64 x){return __builtin_parityll(x);}
int wt(U64 x){return __builtin_popcountll(x);}
int sw(int x){return ((x&0x1555)<<1)|((x&0x2aaa)>>1);}
// Exact binary row spaces with highest-bit pivots.
template<int N> struct B{
    array<U64,N>a{};int d=0;
    U64 rem(U64 x)const{for(int i=N-1;i>=0;i--)if(x>>i&1)x^=a[i];return x;}
    void add(U64 x){if constexpr(N<64){assert(!(x>>N));}for(int i=N-1;i>=0;i--)if(x>>i&1){
        if(a[i])x^=a[i];else{a[i]=x;d++;return;}}assert(!x);}
    vector<U64>vs()const{vector<U64>v;for(auto x:a)if(x)v.push_back(x);return v;}
};
template<int N> B<N> ann(const B<N>&b,int ambient=N){
    B<N> n;for(int i=0;i<ambient;i++)if(!b.a[i]){
        U64 v=1ull<<i;for(int j=0;j<ambient;j++)if(b.a[j]&&par(b.a[j]&v))v^=1ull<<j;n.add(v);
    }return n;
}
template<int N> vector<U64> span(const B<N>&b){
    vector<U64>v={0};for(auto x:b.vs()){int n=v.size();for(int i=0;i<n;i++)v.push_back(v[i]^x);}return v;
}
using B14=B<14>;using B20=B<20>;using B64=B<64>;
using Cells=array<array<int,8>,8>;
vector<Cells> cells;
void init(){
    set<array<int,8>> seen;
    for(int a=1;a<64;a++)for(int b=a+1;b<64;b++)for(int c=b+1;c<64;c++){
        if(c==(a^b))continue;
        array<int,8>J={0,a,b,c,a^b,a^c,b^c,a^b^c};sort(J.begin(),J.end());
        if(!seen.insert(J).second)continue;
        Cells C{};int s=0;U64 vis=0;
        for(int i=0;i<64;i++)if(!(vis>>i&1)){
            for(int j=0;j<8;j++){C[s][j]=i^J[j];vis|=1ull<<(i^J[j]);}s++;
        }
        assert(s==8);
        // The quotient representatives must use one common linear indexing.
        for(int i=0;i<8;i++)for(int j=0;j<8;j++)assert((C[i][0]^C[j][0])==C[i^j][0]);
        cells.push_back(C);
    }assert(cells.size()==1395);
}
U64 anf(U64 t){
    for(int i=0;i<6;i++){U64 m=0;for(int x=0;x<64;x++)if(!(x>>i&1))m|=1ull<<x;
        t^=(t&m)<<(1<<i);}return t;
}
U64 degmask(int k){U64 m=0;for(int x=0;x<64;x++)if(wt(x)==k)m|=1ull<<x;return m;}
U64 compact(U64 q,int k){U64 z=0;int p=0;for(int x=0;x<64;x++)if(wt(x)==k)z|=((q>>x)&1)<<p++;return z;}
U64 expand(U64 q,int k){U64 z=0;int p=0;for(int x=0;x<64;x++)if(wt(x)==k)z|=((q>>p++)&1)<<x;return z;}
int qrow(U64 q,int i){int r=0;for(int j=0;j<6;j++)if(i!=j)r|=((q>>((1<<i)|(1<<j)))&1)<<j;return r;}
int qrank(U64 q){B14 T;for(int i=0;i<6;i++)T.add(qrow(q,i));return T.d;}
template<int N> struct Affine{
    B<N>A;array<int,N> rhs{};bool ok=true;
    void equation(U64 x,int y){
        for(int i=N-1;i>=0;i--)if(x>>i&1){
            if(A.a[i]){x^=A.a[i];y^=rhs[i];}else{A.a[i]=x;rhs[i]=y;A.d++;return;}
        }if(y)ok=false;
    }
    U64 solve(U64 p,bool inhom)const{
        for(int i=0;i<N;i++)if(A.a[i]&&(par(A.a[i]&p)^(inhom?rhs[i]:0)))p^=1ull<<i;
        return p;
    }
};
vector<U64> cosets(const B14&N,const vector<U64>&W){
    B14 P;for(U64 v:N.vs()){int r=0;for(int t=0;t<6;t++)r|=par(v&W[t])<<t;P.add(r);}
    assert(P.d<=4);
    auto V=P.vs();vector<U64>tt(1<<V.size());
    for(int x=0;x<64;x++){int r=0;for(int t=0;t<(int)V.size();t++)r|=par(V[t]&x)<<t;tt[r]|=1ull<<x;}
    return tt;
}
long long profiles=0,tested=0,allone=0,sources=0,terminal=0,extensions=0;
long long cubic_zero=0,quadratic=0,localrank=0,affinefit=0,mixedfit=0;
map<int,long long>rad_hist;
void actual(const B14&R,const B14&K,const Cells&C,const int*ex,const B14*N){
    extensions++;assert(R.d==6);
    B14 D=K;vector<U64>W;for(auto x:ann(R).vs())if(D.rem(x)){D.add(x);W.push_back(x);}
    assert(W.size()==6);for(auto k:K.vs())for(auto r:R.vs())assert(!par(k&r));
    // Each cell has one full magnitude-four packet. Bit three is its quadratic
    // sign XOR all magnitude-eight indicators. No lower-bit carry survives.
    const U64 m4=degmask(4),m3=degmask(3),m2=degmask(2),high=m4|m3;
    array<vector<vector<U64>>,8> supports;
    Affine<20> cub;
    for(int s=0;s<8;s++){
        B20 env;U64 base=0,q4=0;
        for(int I:C[s])if(ex[I]==3){
            auto tt=cosets(N[I],W);supports[s].push_back(tt);
            if(tt.size()==16){
                U64 p=anf(tt[0]);q4^=p&m4;base^=compact(p,3);
                for(auto t:tt)env.add(compact(anf(t)^p,3));
            }else if(tt.size()==8)env.add(compact(anf(tt[0]),3));
        }
        // In this exhaustive subclass, the quartic coefficient always vanishes.
        assert(!q4);
        for(auto v:ann(env).vs())cub.equation(v,par(v&base));
    }
    assert(cub.ok&&cub.A.d==20&&cub.solve(0,true)==0);cubic_zero++;
    // Target cubic-free six-space is a row/column compression. Compute the
    // possible quadratic coefficients of each cell after imposing zero high terms.
    auto ks=span(K);assert(ks.size()==4);
    array<B64,8> env;array<U64,8>bases{};
    for(int s=0;s<8;s++){
        int l=-1;for(int I:C[s])if(ex[I]==2){assert(l<0);l=I;}assert(l>=0);
        int mask=0;for(int i=0;i<6;i++)if(l>>i&1)mask|=3<<(2*i);
        vector<U64>Z,L;for(auto k:ks)if(!(k&mask))Z.push_back(k);
        // Tangent lift: zero inactive coordinates and orthogonal to residual K0.
        for(auto x:W){
            int lift=-1;
            for(auto k:ks){int z=x^k;if(z&mask)continue;bool ok=true;
                for(auto v:Z)if(par(sw(z)&v))ok=false;
                if(ok){lift=z;break;}}
            assert(lift>=0);L.push_back(lift);
        }
        U64 base=0;B64 E;
        for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)if(par(sw(L[i])&L[j]))base|=1ull<<((1<<i)|(1<<j));
        for(auto&tt:supports[s]){
            if(tt.size()<4)continue;
            // Full ambient normal rank four implies nonempty support.
            // Otherwise grant empty support as well as every affine coset.
            U64 b=tt.size()==16?(anf(tt[0])&(high|m2)):0;base^=b;
            for(auto t:tt)E.add((anf(t)&(high|m2))^b);
        }
        // Affine elimination on high coefficients retains every possible
        // quadratic coefficient, even allowing linear combinations of offsets.
        array<U64,64>A{},rep{};B64 Q;
        for(auto x:E.vs()){
            U64 y=x&high,z=x;
            while(y){int p=63-__builtin_clzll(y);if(A[p]){y^=A[p];z^=rep[p];}
                else{A[p]=y;rep[p]=z;break;}}
            if(!y)Q.add(z);
        }
        U64 y=base&high;
        while(y){int p=63-__builtin_clzll(y);if(!A[p])return;y^=A[p];base^=rep[p];}
        assert(!(base&high));env[s]=Q;bases[s]=base;
    }
    quadratic++;
    int can0=0,can4=0;
    for(int s=0;s<8;s++){
        bool z=!env[s].rem(bases[s]),four=false;
        for(auto x:span(env[s]))if(qrank(x^bases[s])==4){four=true;break;}
        can0+=z;can4+=four;if(!z&&!four)return;
    }
    if(can0<1||can4<7)return;localrank++;
    // One affine family q_s = q_0 + s_1 q_1 + s_2 q_2 + s_3 q_3.
    Affine<60> eq;
    for(int s=0;s<8;s++){
        B64 E;for(auto q:env[s].vs())E.add(compact(q,2));
        for(auto v:ann(E,15).vs()){
            U64 x=v;for(int k=0;k<3;k++)if(s>>k&1)x|=v<<(15*(k+1));
            eq.equation(x,par(v&compact(bases[s],2)));
        }
    }
    if(!eq.ok)return;affinefit++;
    vector<U64> sol={eq.solve(0,true)};
    for(int k=0;k<60;k++)if(!eq.A.a[k])sol.push_back(eq.solve(1ull<<k,false));
    // Common radical over the particular solution and all homogeneous directions.
    B14 rad;
    for(auto x:sol)for(int k=1;k<=3;k++){
        U64 q=expand((x>>(15*k))&32767,2);
        for(int i=0;i<6;i++)rad.add(qrow(q,i));
    }
    rad_hist[6-rad.d]++;if(rad.d==6)mixedfit++;
}
array<int,7>ids;const array<array<int,2>,5>P={{{0,0},{1,0},{2,0},{3,0},{1,2}}};
void check(){
    int k[4]={};for(int t=0;t<4;t++)for(int i=0;i<14;i++)k[t]|=par(P[ids[i/2]][i%2]&t)<<i;
    B14 K;K.add(k[1]);K.add(k[2]);if(K.d!=2)return;profiles++;
    int ex[64];B14 N[64];
    for(int I=0;I<64;I++){
        int mask=0;for(int i=0;i<6;i++)if(I>>i&1)mask|=3<<(2*i);
        vector<int>L,rad;for(int x:k)if(!(x&mask))L.push_back(x);
        for(int x:L){bool yes=true;for(int y:L)if(par(sw(x)&y))yes=false;if(yes)rad.push_back(x);}
        int n=__builtin_ctz((unsigned)L.size()),r=__builtin_ctz((unsigned)rad.size());
        int a=wt(I)+(n+r)/2;ex[I]=a;if(a!=2&&a!=3)continue;
        // Exact ambient normal: consistency relations and corrected radical forms.
        for(int z=mask;z;z=(z-1)&mask)if(!par(z&k[1])&&!par(z&k[2]))N[I].add(z);
        for(int v:rad)if(v){
            int x=sw(v);bool found=false;
            for(int e=mask;;e=(e-1)&mask){
                if(!par((x^e)&k[1])&&!par((x^e)&k[2])){N[I].add(x^e);found=true;break;}
                if(e==0)break;
            }assert(found);
        }assert(N[I].d==2*a-2);
    }
    for(auto&C:cells){
        tested++;bool yes=true;B14 S;
        for(auto&cell:C){int n=0,m=0;
            for(int I:cell){n+=ex[I]==1;m+=ex[I]==2;
                if(ex[I]==2)for(auto v:N[I].vs())S.add(v);}
            if(n||m!=1){yes=false;break;}
        }
        if(!yes)continue;allone++;if(S.d>6)continue;
        for(int src=0;src<6;src++){
            int sm=3<<(2*src);bool ok=true;for(auto v:S.vs())if(v&sm)ok=false;
            if(!ok)continue;sources++;
            B14 A=K;A.add(1<<(2*src));A.add(2<<(2*src));B14 V0=ann(A);
            for(int t=1;t<4;t++){
                int z=t<<12;if(V0.rem(z))continue;B14 R=S;R.add(z);if(R.d>6)continue;
                terminal++;
                if(R.d==6){actual(R,K,C,ex,N);continue;}
                assert(R.d==5);B14 E;for(auto x:V0.vs())E.add(R.rem(x));
                for(auto x:span(E))if(x){B14 T=R;T.add(x);actual(T,K,C,ex,N);}
            }
        }
    }
}
void rec(int i,int j){
    if(i==6){for(int t=0;t<4;t++){ids[6]=t;check();}return;}
    for(int t=j;t<5;t++){ids[i]=t;rec(i+1,t);}
}
int main(){
    init();rec(0,0);
    cout<<"profiles "<<profiles<<" tested "<<tested<<" allone "<<allone<<" source "<<sources
        <<" terminal "<<terminal<<" extensions "<<extensions<<" cubic_zero "<<cubic_zero
        <<" quadratic "<<quadratic<<" localrank "<<localrank<<" affinefit "<<affinefit
        <<" mixedfit "<<mixedfit<<"\n";
    for(auto[d,c]:rad_hist)cout<<"radical_dimension "<<d<<" count "<<c<<"\n";
    assert(profiles==800&&tested==1116000&&allone==3072&&sources==6144&&terminal==9216);
    assert(extensions==285696&&cubic_zero==extensions&&quadratic==extensions);
    assert(localrank==258048&&affinefit==258048&&mixedfit==0&&rad_hist.size()==1&&rad_hist[2]==258048);
    cout<<"PASS complete rank-six d=2 unique-low-per-cell subclass\n";
}
