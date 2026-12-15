\\ Exact finite source-reciprocity arithmetic, not evaluation of an etale Chern cocycle.
need(c,msg)=if(!c,error(msg));
main()={
my(E=ellinit([1,0,0,0,-1]),Mp,sp,Mm,sm,A=32,a=3,c=5,d=37,rows,P,M,S,v,r=-1,pp,f=x^3+x^2-64,e,g,w,p=479,rt,signs,rr,mp,ms);
need(ellglobalred(E)[1]==431&&E.disc==-431&&ellap(E,2)==-1,"actual curve");
need(elltors(E)[1]==1&&#ellisomat(E)[1]==1,"period lattice inputs");
need(gcd(c,12*A)==1&&gcd(d,12*431)==1,"literal source parameters");
[Mp,sp]=msfromell(E,1);[Mm,sm]=msfromell(E,-1);
for(n=1,4,
 need(vecprod(vector(2^(n-1),i,2*mseval(Mm,sm,[oo,(2*i-1)/2^n])==0)),"smaller cusp minus vanishing");
);
rows=[a,(a*c)%A,lift(Mod(a,A)/Mod(d,A)),lift(Mod(a*c,A)/Mod(d,A))];
need(rows==[3,15,7,3],"source residues");
mp=vector(4,i,2*mseval(Mp,sp,[oo,rows[i]/A]));
ms=vector(4,i,2*mseval(Mm,sm,[oo,rows[i]/A]));
need(mp==[-1,-2,0,-1]&&ms==[1,0,0,1],"actual homological period coordinates");
print("PASS actual cusp inputs ",rows," plus=",mp," minus=",ms);
for(i=0,31,if(Mod(5,128)^i==Mod(c*d,128)||Mod(5,128)^i==Mod(-c*d,128),r=i;break));
need(r==26,"cyclotomic coordinate");
M=(c*d)^2+c*d*x^r;
need(valuation(Mod(1,2)*subst(M,x,1+y),y)==2,"residual smoothing order");
v=vector(32,i,2*mseval(Mp,sp,[oo,lift(Mod(5,128)^(i-1))/128]));
need(vecprod(vector(#v,i,denominator(v[i])==1)),"integral sign sums");
S=lift(Mod(sum(i=1,32,v[i]*x^(i-1)),x^16+1));
need(S==3*x^15-3*x^14+3*x^6-3*x^5+5*x^3+5*x,"exact finite character sum");
need(valuation(Mod(1,2)*subst(S,x,1+y),y)==6,"source character valuation before smoothing");
P=lift(Mod(M*S,x^16+1));
pp=Mod(1,2)*subst(P,x,1+y);
need(pp==Mod(1,2)*(y^14+y^13+y^11+y^9+y^8),"exact residual character polynomial");
need(valuation(pp,y)==8,"smoothed finite character valuation");
print("PASS source character polynomial order 8: ",pp);
e=Mod(-3*x^2/4-3*x/4+13,f);g=Mod(3*x^2/16-5*x/16-3/2,f);w=e*g/norm(e*g);
need(norm(e)==1&&norm(g)==-2&&norm(w)==1/4,"prescribed base squareclass");
need(w==Mod(-57*x^2/32+191*x/32+9/4,f),"exact representative");
need(isprime(p)&&p%32==31&&p!=431,"auxiliary prime splits real octic layer");
rt=lift(polrootsmod(f,p));need(rt==[197,301,459]~,"cubic split roots");
rr=vector(3,j,lift(Mod(subst(lift(w),x,rt[j]),p)));
signs=vector(3,j,kronecker(rr[j],p));
need(rr==[337,312,308]&&signs==[-1,-1,1],"nonzero target localization");
print("PASS auxiliary target prime 479: roots ",rt," residues ",rr," quadratic signs ",signs);
print("CERTIFICATE_COMPLETE")
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
