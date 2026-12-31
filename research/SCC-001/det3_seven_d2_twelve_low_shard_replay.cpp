// Twelve-low common cubic/quadratic envelope. Exact GF(2) arithmetic.
#define main unique_low_predecessor_main
#include "det3_seven_d2_unique_low_replay.cpp"
#undef main
using U128=__uint128_t;
int par128(U128 x){return par((U64)x)^par((U64)(x>>64));}
struct Sys80{
    array<U128,80>A{};array<int,80>b{};int rank=0;bool ok=true;
    void eq(U128 x,int y){for(int i=79;i>=0;i--)if(x>>i&1){
        if(A[i]){x^=A[i];y^=b[i];}else{A[i]=x;b[i]=y;rank++;return;}}
        if(y)ok=false;
    }
    U128 solve(U128 x,bool c)const{for(int i=0;i<80;i++)if(A[i]&&(par128(A[i]&x)^(c?b[i]:0)))x^=(U128)1<<i;return x;}
};
B14 join(const B14&A,const B14&C){B14 T=A;for(auto x:C.vs())T.add(x);return T;}
B14 meet(const B14&A,const B14&C){B14 T;for(auto x:span(A))if(!C.rem(x))T.add(x);return T;}
B14 project(const B14&N,const vector<U64>&W){
    B14 T;for(auto v:N.vs()){U64 x=0;for(int i=0;i<(int)W.size();i++)x|=(U64)par(v&W[i])<<i;T.add(x);}return T;
}
U64 lift_coord(U64 x,const vector<U64>&W){U64 z=0;for(int i=0;i<(int)W.size();i++)if(x>>i&1)z^=W[i];return z;}
U64 tangent(const vector<U64>&W,const B14&K,int I){
    int mask=0;for(int i=0;i<6;i++)if(I>>i&1)mask|=3<<(2*i);
    auto ks=span(K);vector<U64>Z,L;for(auto k:ks)if(!(k&mask))Z.push_back(k);
    for(auto x:W){
        bool ok=false;
        for(auto k:ks){U64 z=x^k;if(z&mask)continue;bool good=true;
            for(auto v:Z)if(par(sw(z)&v))good=false;
            if(good){L.push_back(z);ok=true;break;}}
        assert(ok);
    }
    U64 q=0;for(int i=0;i<(int)L.size();i++)for(int j=i+1;j<(int)L.size();j++)
        if(par(sw(L[i])&L[j]))q|=1ull<<((1<<i)|(1<<j));
    return q;
}
U64 evalq(U64 q,int x){int b=0;for(int m=x;m;m=(m-1)&x)b^=(q>>m)&1;return b;}
const U64 M2=degmask(2),M3=degmask(3),M4=degmask(4),ALL=M2|M3|M4;
struct Env{U64 base=0;B64 dirs;};
// Exact support choices and sign-polars, then affine relaxation of valid covers.
struct Option{U64 s=0,neg=0;B64 dirs;};
vector<Option> options(int I,const B14*N,const B14&K,const vector<U64>&W){
    auto P=project(N[I],W);assert(P.d<=2);
    vector<Option> out;if(P.d<2)out.push_back({});
    auto B=ann(P,6).vs();vector<U64>W0;for(auto x:B)W0.push_back(lift_coord(x,W));
    U64 q=tangent(W0,K,I);
    auto tt=cosets(N[I],W);
    for(auto t:tt){
        Option o;o.s=t;int off=__builtin_ctzll(t);
        for(int y=0;y<(1<<(int)B.size());y++){
            int x=off^lift_coord(y,B);assert(t>>x&1);
            if(evalq(q,y))o.neg|=1ull<<x;
        }
        o.neg=anf(o.neg)&ALL;
        for(int a=-1;a<6;a++){U64 u=0;for(int x=0;x<64;x++)if((t>>x&1)&&(a<0||(x>>a&1)))u|=1ull<<x;
            o.dirs.add(anf(u)&ALL);}
        out.push_back(o);
    }return out;
}
long long covers=0,coverfail=0;
bool lows(Env&E,const vector<int>&L,const B14*N,const B14&K,const vector<U64>&W){
    assert(L.size()>=1&&L.size()<=3);
    vector<vector<Option>> O;for(int I:L)O.push_back(options(I,N,K,W));
    bool found=false;
    auto add=[&](const Option&a,const Option&b,const Option&c){
        if((a.s^b.s^c.s)!=~U64(0))return;
        covers++;
        U64 p=a.neg^b.neg^c.neg^(anf((a.s&b.s)^(a.s&c.s)^(b.s&c.s))&ALL);
        if(!found){E.base=p;found=true;}else E.dirs.add(E.base^p);
        for(auto x:a.dirs.vs())E.dirs.add(x);for(auto x:b.dirs.vs())E.dirs.add(x);for(auto x:c.dirs.vs())E.dirs.add(x);
    };
    Option z;
    if(L.size()==1){for(auto&a:O[0])add(a,z,z);}
    else if(L.size()==2){for(auto&a:O[0])for(auto&b:O[1])add(a,b,z);}
    else for(auto&a:O[0])for(auto&b:O[1])for(auto&c:O[2])add(a,b,c);
    return found;
}
bool reduce4(Env&E){
    array<U64,64>A{},rep{};B64 Q;
    for(auto x:E.dirs.vs()){
        U64 y=x&M4,z=x;
        while(y){int p=63-__builtin_clzll(y);if(A[p]){y^=A[p];z^=rep[p];}
            else{A[p]=y;rep[p]=z;break;}}
        if(!y)Q.add(z);
    }
    U64 y=E.base&M4;
    while(y){int p=63-__builtin_clzll(y);if(!A[p])return false;y^=A[p];E.base^=rep[p];}
    E.dirs=Q;return true;
}
U64 pack(U64 x){return compact(x,2)|(compact(x,3)<<15);}
long long bank=0,quarticpass=0,systempass=0,radpass=0;
map<int,long long> rh,freedim;

// Target rank histogram: contractions T(a,W,W) and T(a,W,F2^9).
// Histograms are basis invariant and insensitive to affine translations.
using Sig=array<int,49>;
set<Sig> targets;
long long assignments=0,projected_assignments=0,individual_radpass=0,signaturepass=0,signaturebanks=0; long long max_projected_dim=0;
int rank6(const array<int,6>&a){
    int B[9]={},r=0;for(int x:a)while(x){int k=31-__builtin_clz((unsigned)x);if(B[k])x^=B[k];else{B[k]=x;r++;break;}}return r;
}
bool signature(U128 x){
    U64 h=expand((U64)(x>>60),3);
    array<U64,3> q;
    for(int j=0;j<3;j++)q[j]=expand((U64)(x>>(15*(j+1)))&32767,2);
    array<array<int,6>,6> T{};
    for(int a=0;a<6;a++)for(int b=0;b<6;b++)if(a!=b){
        int v=0;for(int c=0;c<6;c++)if(c!=a&&c!=b)v|=((h>>((1<<a)|(1<<b)|(1<<c)))&1)<<c;
        for(int j=0;j<3;j++)v|=((q[j]>>((1<<a)|(1<<b)))&1)<<(6+j);
        T[a][b]=v;
    }
    Sig S{};array<array<int,6>,64> C{};
    for(int a=1;a<64;a++){
        int p=__builtin_ctz((unsigned)a);
        for(int b=0;b<6;b++)C[a][b]=C[a&(a-1)][b]^T[p][b];
        int f=rank6(C[a]);if(!f)return false;
        auto low=C[a];for(auto &v:low)v&=63;
        int w=rank6(low);S[7*w+f]++;
    }
    individual_radpass++;
    return targets.count(S);
}

void testbank(const B14&R,const B14&K,const Cells&C,const int*ex,const B14*N){
    bank++;
    B14 D=K;vector<U64>W;for(auto x:ann(R).vs())if(D.rem(x)){D.add(x);W.push_back(x);}
    assert(W.size()==6);Sys80 sys;
    for(int s=0;s<8;s++){
        vector<int>L;for(int I:C[s])if(ex[I]==2)L.push_back(I);
        Env E;if(!lows(E,L,N,K,W)){coverfail++;return;}
        for(int I:C[s])if(ex[I]==3){
            auto tt=cosets(N[I],W);
            U64 b=tt.size()==16?(anf(tt[0])&ALL):0;
            E.base^=b;for(auto t:tt)E.dirs.add((anf(t)&ALL)^b);
        }
        if(!reduce4(E))return;
        B64 P;for(auto x:E.dirs.vs())P.add(pack(x));
        for(auto x:ann(P,35).vs()){
            U64 q=x&32767,c=x>>15;
            U128 row=q|((U128)c<<60);
            for(int i=0;i<3;i++)if(s>>i&1)row|=(U128)q<<(15*(i+1));
            sys.eq(row,par(x&pack(E.base)));
        }
    }
    quarticpass++;
    if(!sys.ok)return;systempass++;
    vector<U128> sols={sys.solve(0,true)};
    for(int i=0;i<80;i++)if(!sys.A[i])sols.push_back(sys.solve((U128)1<<i,false));
    B14 rad;
    for(auto x:sols){
        for(int i=1;i<=3;i++){
            U64 q=expand((U64)(x>>(15*i))&32767,2);
            for(int j=0;j<6;j++)rad.add(qrow(q,j));
        }
        U64 h=expand((U64)(x>>60),3);
        for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){
            U64 r=0;for(int k=0;k<6;k++)if(k!=i&&k!=j)r|=((h>>((1<<i)|(1<<j)|(1<<k)))&1)<<k;
            rad.add(r);
        }
    }
    rh[6-rad.d]++;
    if(rad.d==6){
        radpass++;int d=80-sys.rank;freedim[d]++;
        // Mixed third differences do not involve q0. Project the exact affine
        // solution space, deduplicate homogeneous directions by binary elimination.
        array<U128,65>P{};int pd=0;
        for(int i=1;i<(int)sols.size();i++){
            U128 z=sols[i]>>15;
            for(int b=64;b>=0;b--)if((z>>b)&1){
                if(P[b])z^=P[b];else{P[b]=z;pd++;break;}
            }
        }
        max_projected_dim=max(max_projected_dim,(long long)pd);
        assert(d>=pd&&d<60&&pd<60);
        long long mult=1ll<<(d-pd);
        // Gray code enumerates every projected assignment once, constant storage.
        vector<U128> basis;for(auto p:P)if(p)basis.push_back(p);
        U128 x=sols[0]>>15;bool good=false;
        for(uint64_t i=0;i<(1ull<<pd);i++){
            if(i)x^=basis[__builtin_ctzll(i)];
            projected_assignments++;assignments+=mult;
            auto before=individual_radpass;
            bool sig=signature(x<<15);
            if(individual_radpass!=before)individual_radpass=before+mult;
            if(sig){signaturepass+=mult;good=true;}
        }
        signaturebanks+=good;
    }
}
long long prf=0,labels=0,source_count=0,forced=0,extensions_count=0;
int selection=-1, shard=-1, stopshard=-1; bool listonly=false; long long processed=0;
long long orbitlabels=0;
vector<array<int,6>> stabilizer;

set<vector<U64>> rows_seen;
void extend6(B14 R,const B14&V,const B14&K,const Cells&C,const int*ex,const B14*N,const vector<vector<int>>&L){
    if(R.d>6)return;
    for(auto r:R.vs())if(V.rem(r))return;
    // Constant-one support rank gap: joint projected normal span <= number of labels - 1.
    for(auto A:L)if(A.size()>1){
        B14 H;for(int I:A)H=join(H,N[I]);
        if(H.d-meet(H,R).d>(int)A.size()-1+(6-R.d))return;
    }
    if(R.d==6){
        for(auto A:L)if(A.size()>1){
            B14 H;for(int I:A)H=join(H,N[I]);
            int d=H.d-meet(H,R).d;
            if(d>(int)A.size()-1)return;
        }
        // Canonicalize for deduplication after arbitrary extension order.
        auto v=R.vs();for(int i=0;i<(int)v.size();i++)for(int j=i+1;j<(int)v.size();j++)
            if(v[j]>>(63-__builtin_clzll(v[i]))&1)v[j]^=v[i];
        if(rows_seen.insert(v).second)testbank(R,K,C,ex,N);
        return;
    }
    B14 Q;for(auto v:V.vs())Q.add(R.rem(v));
    for(auto x:span(Q))if(x){B14 T=R;T.add(x);extend6(T,V,K,C,ex,N,L);}
}
void force_pairs(int i,const vector<vector<int>>&L,B14 S,const B14&V,const B14&K,const Cells&C,const int*ex,const B14*N){
    if(S.d>6)return;
    for(auto x:S.vs())if(V.rem(x))return;
    if(i==(int)L.size()){forced++;extend6(S,V,K,C,ex,N,L);return;}
    auto A=L[i];if(A.size()==1){force_pairs(i+1,L,S,V,K,C,ex,N);return;}
    B14 H;for(int I:A)H=join(H,N[I]);
    // Each adjoined independent quotient vector reduces projected H rank by one.
    // Branch through all vectors of H in the admissible source-annihilator V.
    if(H.d-meet(H,S).d<=(int)A.size()-1){force_pairs(i+1,L,S,V,K,C,ex,N);return;}
    set<U64> seen;
    for(auto x:span(H))if(x&&!V.rem(x)){
        U64 r=S.rem(x);if(r&&seen.insert(r).second){B14 T=S;T.add(x);force_pairs(i,L,T,V,K,C,ex,N);}
    }
}
void check2(){
    int k[4]={};for(int t=0;t<4;t++)for(int i=0;i<14;i++)k[t]|=par(P[ids[i/2]][i%2]&t)<<i;
    B14 K;K.add(k[1]);K.add(k[2]);if(K.d!=2)return;prf++;
    // Five-plus-one nonterminal line distribution, up to GL2 and minimality.
    const array<array<int,7>,6> reps={{{1,1,1,1,1,2,2},{1,1,1,1,1,2,3},{0,1,1,1,2,2,0},{0,1,1,1,2,2,1},{0,1,1,1,2,2,2},{0,1,1,1,2,2,3}}};
    int rep=-1;for(int i=0;i<6;i++)if(ids==reps[i])rep=i;
    if(rep<0||(selection>=0&&rep!=selection))return;
    // A basis change preserving each pair restriction space acts by an ordinary
    // pair permutation for this sorted representative.
    stabilizer.clear();
    array<int,6> perm={0,1,2,3,4,5};
    do{bool ok=true;for(int i=0;i<6;i++)if(ids[i]!=ids[perm[i]])ok=false;
        if(ok)stabilizer.push_back(perm);
    }while(next_permutation(perm.begin(),perm.end()));
    int ex[64];B14 N[64];
    for(int I=0;I<64;I++){
        int mask=0;for(int i=0;i<6;i++)if(I>>i&1)mask|=3<<(2*i);
        vector<int>L,rad;for(int x:k)if(!(x&mask))L.push_back(x);
        for(int x:L){bool yes=true;for(int y:L)if(par(sw(x)&y))yes=false;if(yes)rad.push_back(x);}
        int n=__builtin_ctz((unsigned)L.size()),r=__builtin_ctz((unsigned)rad.size());
        int a=wt(I)+(n+r)/2;ex[I]=a;if(a!=2&&a!=3)continue;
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
        vector<vector<int>>L;bool ok=true;int ones=0;B14 S;
        for(auto&cell:C){
            vector<int>A;for(int I:cell){if(ex[I]==1)ok=false;if(ex[I]==2)A.push_back(I);}
            if(A.empty()){ok=false;break;}
            if(A.size()==1){ones++;S=join(S,N[A[0]]);}
            L.push_back(A);
        }
        if(!ok)continue;
        int two=0,three=0;for(auto A:L){two+=A.size()==2;three+=A.size()==3;}
        assert((ones==6&&three==2)||(ones==4&&two==4));
        labels++;
        bool canonical=true;
        for(auto p:stabilizer){
            array<int,8> T{};
            for(int i=0;i<8;i++)for(int k=0;k<6;k++)if(C[0][i]>>k&1)T[i]|=1<<p[k];
            sort(T.begin(),T.end());if(T<C[0]){canonical=false;break;}
        }
        if(!canonical)continue;
        int oid=orbitlabels++;
        if(listonly){cout<<"ORBIT "<<oid<<" J";for(int v:C[0])cout<<" "<<v;cout<<"\n";continue;}
        if(oid<shard||oid>=stopshard)continue;
        processed++;
        if(S.d>6)continue;rows_seen.clear();
        for(int src=0;src<6;src++){
            B14 A=K;A.add(1<<(2*src));A.add(2<<(2*src));B14 V=ann(A);
            bool z=true;for(auto x:S.vs())if(V.rem(x))z=false;if(!z)continue;source_count++;
            for(int t=1;t<4;t++){int x=t<<12;if(V.rem(x))continue;
                B14 T=S;T.add(x);force_pairs(0,L,T,V,K,C,ex,N);
            }
        }
    }
}
void rec2(int i,int j){if(i==6){for(int t=0;t<4;t++){ids[6]=t;check2();}return;}for(int t=j;t<4;t++){ids[i]=t;rec2(i+1,t);}}
int main(int argc,char**argv){
    assert(argc==3||argc==4);selection=stoi(argv[1]);assert(selection>=0&&selection<6);listonly=string(argv[2])=="list";if(!listonly){assert(argc==4);shard=stoi(argv[2]);stopshard=stoi(argv[3]);assert(shard>=0&&stopshard>shard);}
    int n;cin>>n;for(int i=0;i<n;i++){Sig S;for(auto &v:S)cin>>v;targets.insert(S);}assert(!targets.empty());
    init();rec2(0,0);
    cout<<"request_profile "<<selection<<" request_begin "<<shard<<" request_end "<<stopshard<<"\n";
    cout<<"profiles "<<prf<<" label_profiles "<<labels<<" orbitlabels "<<orbitlabels<<" source "<<source_count<<" forced "<<forced<<" banks "<<bank<<" quarticpass "<<quarticpass<<" systempass "<<systempass<<" radpass "<<radpass<<"\n";
    for(auto [d,n]:rh)cout<<"radical "<<d<<" count "<<n<<"\n";
    for(auto [d,n]:freedim)cout<<"freedim "<<d<<" count "<<n<<"\n";
    cout<<"covers "<<covers<<" coverfail "<<coverfail<<"\n";
    if(!listonly)assert(stopshard<=orbitlabels&&processed==stopshard-shard);
    cout<<"processed "<<processed<<" projected_assignments "<<projected_assignments<<" max_projected_dim "<<max_projected_dim<<"\n";
    cout<<"assignments "<<assignments<<" individual_radpass "<<individual_radpass<<" signaturepass "<<signaturepass<<" signaturebanks "<<signaturebanks<<"\n";
}
