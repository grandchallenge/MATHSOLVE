\\ Exact conductor 1439 finite source and independent target. Not a Chern-cocycle computation.
need(c,m)=if(!c,error(m));
gindex(a,m)={
 for(i=0,m/4-1,if(Mod(5,m)^i==Mod(a,m)||Mod(5,m)^i==Mod(-a,m),return(i)));
 error("cyclotomic index");
};
main()={
 my(E=ellinit([1,1,0,2,-1]),Mm,sm,Mp,sp,a=3,l=19,c=77,d=229,r1,r2,r3,B=Mod(1,2),v,S,M,P,F,f=x^3+5*x^2+32*x-64,g,w,rt,vals,sg);
 need(ellglobalred(E)[1]==1439&&E.disc==-1439&&ellap(E,2)==1,"actual curve");
 [Mm,sm]=msfromell(E,-1);[Mp,sp]=msfromell(E,1);
 need(ellap(E,l)==-1&&2*mseval(Mm,sm,[oo,a/l])==1,"primitive cusp");
 need(c%l==1&&d%l==1&&c%8==5&&d%8==5&&gcd(c*d,6*2*l*1439)==1,"actual smoothers");
 need(vector(4,i,2*mseval(Mm,sm,[oo,[a,(a*c)%l,lift(Mod(a,l)/Mod(d,l)),lift(Mod(a*c,l)/Mod(d,l))][i]/l]))==[1,1,1,1],"four primitive inputs");
 r1=gindex(c,64);r2=gindex(d,64);r3=gindex(l,64);
 need([r1,r2,r3]==[15,9,7],"exact exponents");
 v=vector(16,i,2*mseval(Mp,sp,[oo,lift(Mod(5,64)^(i-1))/64]));
 need(v==[2,1,-3,0,0,0,3,-1,-2,0,2,0,0,0,-2,0],"exact sign sums");
 S=lift(Mod(sum(i=1,16,v[i]*x^(i-1)),x^8+1));
 need(S==-x^7+5*x^6-5*x^2+x+4,"raw polynomial");
 need(B*subst(S,x,1+y)==B*(y^2+y^3+y^5+y^7),"raw residual");
 for(s1=0,1,for(s2=0,1,for(s3=0,1,
   M=B*(1+x^if(s1,16-r1,r1))*(1+x^if(s2,16-r2,r2));
   P=B*(1+x^if(s3,16-r3,r3)+x^(2*if(s3,16-r3,r3)));
   need(valuation(subst(M,x,1+y),y)==2&&subst(P,x,1)==B,"smoothing and Euler unit");
   F=B*subst(lift(Mod(lift(B*S*M*P),x^8+1)),x,1+y);
   need(valuation(F,y)==4,"finite source valuation");
   if(s1+s2+s3==0,need(F==B*(y^4+y^5),"exact forward polynomial"));
 )));
 print("PASS cusp 3/19, four inputs 1, smoothers 77,229, source valuation 4");
 g=Mod(-21*x^2/8-137*x/8-110,f);w=g/norm(g);
 need(w==Mod((21*x^2+137*x)/16+55,f)&&norm(w)==1/4,"base norm representative");
 need(isprime(449)&&449%32==1&&gcd(449,77*229*19*1439)==1,"auxiliary target prime");
 rt=lift(polrootsmod(f,449));need(rt==[58,417,418]~,"split cubic");
 vals=vector(3,i,lift(Mod(subst(lift(w),x,rt[i]),449)));
 sg=vector(3,i,kronecker(vals[i],449));
 need(vals==[84,227,209]&&sg==[-1,1,-1],"actual target signs");
 print("PASS 449 target roots ",rt," values ",vals," signs ",sg);
 print("CERTIFICATE_COMPLETE");
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
