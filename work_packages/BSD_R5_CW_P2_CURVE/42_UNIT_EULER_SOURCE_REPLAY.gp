\\ Exact 431 primitive odd cusp, Hecke/parabolic construction, finite source valuation and smaller Frobenius target.
need(c,msg)=if(!c,error(msg));
gindex(a,m)={
 for(i=0,m/4-1,if(Mod(5,m)^i==Mod(a,m)||Mod(5,m)^i==Mod(-a,m),return(i)));
 error("cyclotomic index");
};
main()={
my(E=ellinit([1,0,0,0,-1]),Mm,sm,Mp,sp,N=431,l=11,a=2,c=133,d=397,r1,r2,r3,M,S,v,P,B=Mod(1,2),w,f=x^3+x^2-64,t,rt,vals,signs,G,H);
need(ellglobalred(E)[1]==N&&E.disc==-431&&ellap(E,2)==-1,"curve identity");
[Mm,sm]=msfromell(E,-1);[Mp,sp]=msfromell(E,1);
need(ellap(E,l)==-5&&2*mseval(Mm,sm,[oo,a/l])==1,"small odd cusp");
need(c%l==1&&d%l==1&&c%8==5&&d%8==5&&gcd(c*d,6*2*l*N)==1,"source conditions");
need(vector(4,i,2*mseval(Mm,sm,[oo,[a,(a*c)%l,lift(Mod(a,l)/Mod(d,l)),lift(Mod(a*c,l)/Mod(d,l))][i]/l]))==[1,1,1,1],"four exact primitive inputs");
G=[1725,7;106457,432];H=[1,0;431,1]*G;
need(matdet(G)==1&&matdet(H)==1&&G[1,1]%N==1&&G[2,2]%N==1&&G[2,1]%N==0,"Gamma1 matrix");
need(H[1,2]==7&&H[2,2]==3449&&isprime(3449)&&3449%8==1&&3449%N==1,"prime progression");
need(2*mseval(Mm,sm,[oo,7/432])==1&&2*mseval(Mm,sm,[oo,7/3449])==1&&ellap(E,3449)==-105,"parabolic path and odd trace");
print("PASS odd cusp 2/11 and Gamma1 construction 7/432 -> 7/3449, traces -5 and -105");
r1=gindex(c,128);r2=gindex(d,128);r3=gindex(l,128);
need(r1%2==1&&r2%2==1,"odd smoothing exponents");
v=vector(32,i,2*mseval(Mp,sp,[oo,lift(Mod(5,128)^(i-1))/128]));
need(vecprod(vector(#v,i,denominator(v[i])==1)),"exact sign sums");
S=lift(Mod(sum(i=1,32,v[i]*x^(i-1)),x^16+1));
need(valuation(B*subst(S,x,1+y),y)==6,"raw character valuation");
for(s1=0,1,for(s2=0,1,for(s3=0,1,
 M=B*(1+x^if(s1,32-r1,r1))*(1+x^if(s2,32-r2,r2));
 P=B*(1+x^if(s3,32-r3,r3)+x^(2*if(s3,32-r3,r3)));
 need(valuation(subst(M,x,1+y),y)==2&&subst(P,x,1)==B,"smoothing and Euler order");
 need(valuation(subst(lift(Mod(lift(B*S*M*P),x^16+1))*B,x,1+y),y)==8,"smoothed source order");
)));
print("PASS finite conductor128 valuation8 for all coordinate inversion choices; Euler unit");
w=(-57*x^2+191*x+72)/32;
need(lift(Mod(17,32)^2)==1&&lift(Mod(17,32))!=1&&lift(Mod(17,32))!=31,"residue degree2");
need(factormod(f,17)[,2]==[1,1]~,"separable factors");
t=ffgen(Mod(1,17)*(x^2-x+2),'T);
rt=[15+t*0,t,1-t];need(vecprod(vector(3,i,subst(f,x,rt[i])==0)),"three actual roots");
vals=vector(3,i,subst(w,x,rt[i]));need(vals==[14+t*0,t+9,10-t],"target values over F289");
signs=vector(3,i,vals[i]^144);need(signs==[1,-1,-1],"target quadratic signs");
need(kronecker(7,17)==-1&&kronecker(14,17)==-1,"base norm and rational branch");
print("PASS F289 target signs +1,-1,-1; nonzero after residue-degree-two restriction");
print("CERTIFICATE_COMPLETE")
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
