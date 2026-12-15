\\ Actual optimal-map x-coordinate ratios; certified canonical j-isogeny bridge at 431.
\\ The finite source norm-divisor or cup is NOT evaluated.
need(c,msg)=if(!c,error(msg));
qvec(s,B)=Vec(s+O(x^B),-B)~;
qmatrix(v,B)=Mat(vector(#v,i,qvec(v[i],B)));
gindex(a,m)={
 for(i=0,m/4-1,if(Mod(5,m)^i==Mod(a,m)||Mod(5,m)^i==Mod(-a,m),return(i)));
 error("cyclotomic index");
};
checksource(E,N,k)={
 my(A=[97,31][k],a=[1,3][k],c=[389,125][k],d=[1165,373][k],v0=[-1,1][k],M,ms,V,P,B=Mod(1,2),r1,r2,r3,S);
 need(isprime(A)&&(A%32==1||A%32==31)&&ellap(E,A)==[-13,-7][k],"actual cancellation prime");
 need(c%A==1&&d%A==1&&c%8==5&&d%8==5&&gcd(c*d,6*N*A)==1,"actual smoothing parameters");
 [M,ms]=msfromell(E,-1);need(2*mseval(M,ms,[oo,a/A])==v0,"primitive odd cusp");
 [M,ms]=msfromell(E,1);
 V=vector(32,i,2*mseval(M,ms,[oo,lift(Mod(5,128)^(i-1))/128]));
 need(vecprod(vector(#V,i,denominator(V[i])==1)),"integral actual sign sums");
 S=lift(Mod(sum(i=1,32,V[i]*x^(i-1)),x^16+1));
 need(valuation(B*subst(S,x,1+y),y)==[6,2][k],"raw source order");
 r1=gindex(c,128);r2=gindex(d,128);r3=gindex(A,128);
 need(r1%2&&r2%2,"actual smoothing order");
 P=B*(1+x^r1)*(1+x^r2)*(1+x^r3+x^(2*r3));
 need(valuation(subst(lift(Mod(lift(B*S*P),x^16+1))*B,x,1+y),y)==[8,4][k],"actual finite source order");
 print("PASS optional sign-cancellation source N=",N," A=",A," coordinate=",v0," source order=",[8,4][k]);
};
main()={
my(E,N,p,D,F,V,g,Bx,B,C,C0,s,X,Y,f,xy,dx,L,K,G,H,S,W,A,R,old,new,mons,allmons,mat,ind,dim,u,T,E4,targets,J,Jall=List(),M2,M3,Bk,rr,coef);
for(k=1,2,
 E=ellinit(if(k==1,[1,0,0,0,-1],[1,1,0,2,-1]));
 N=ellglobalred(E)[1];p=if(k==1,17,449);D=ellmoddegree(E);
 need(N==[431,1439][k]&&D==[10,38][k]&&ellrootno(E)==-1,"actual models/degree");
 need(elltors(E)[1]==1&&#ellisomat(E)[1]==1,"actual optimal isogeny lattice");
 F=mfinit([N,2],1);V=mfbasis(F);g=#V;
 need(g==[36,120][k],"actual genus");
 Bx=2*g+2*D+2;B=if(k==1,7*(2*g-1)+1,Bx+5);
 default(seriesprecision,B+20);
 C=Mat(vector(g,i,mfcoefs(V[i],B-1)~));C0=C[2..g+1,];C=C*C0^-1;
 need(C[2..g+1,]==matid(g)&&valuation(denominator(C),p)==0,"integral pivot-normalized differential basis");
 s=vector(g,i,Ser(Mod(C[,i],p)));
 [X,Y]=elltaniyama(E,Bx+16);
 need(polcoef(X,-2)==1&&polcoef(Y,-3)==-1,"primitive cusp expansion");
 need(valuation(denominator(Vec(X)),p)==0&&valuation(denominator(Vec(Y)),p)==0,"p-integral formal coordinates");
 xy=Y^2+E.a1*X*Y+E.a3*Y-X^3-E.a2*X^2-E.a4*X-E.a6;
 f=Ser(concat([0],ellan(E,Bx+12)));
 dx=x*deriv(X)-f*(2*Y+E.a1*X+E.a3);
 need(valuation(xy,x)>Bx&&valuation(dx,x)>Bx,"formal elliptic equation and Neron pullback differential");
 X=Mod(1,p)*X;
 L=matrix(Bx+3,2*g,i,j,if(j<=g,polcoef(X*s[j],i-2),-polcoef(s[j-g],i-2))*Mod(1,p));
 K=matker(L);need(matsize(K)[2]==[18,45][k],"exact ratio nullity");
 if(k==1,
 G=[0,0,12,6,10,16,8,2,6,1,7,16,9,5,3,3,15,2,15,15,6,16,2,15,0,2,5,6,2,5,3,11,8,4,0,14]~;
 H=[12,1,16,9,7,10,3,13,1,5,6,6,13,10,14,15,13,3,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]~,
 G=[0,0,418,0,127,375,179,339,309,199,58,278,331,8,3,309,436,178,288,225,345,176,435,104,146,135,310,154,16,382,51,351,445,374,219,47,156,133,160,446,257,110,245,422,218,324,369,206,411,94,401,200,130,230,158,119,429,233,5,130,226,11,358,299,277,42,7,48,152,200,385,402,206,322,63,31,395,344,123,427,310,313,149,34,229,90,296,224,273,114,204,74,175,119,340,325,386,299,435,233,178,156,264,375,381,190,112,40,349,234,198,93,335,132,31,55,180,339,418,304]~;
 H=concat([418,31,96,279,349,439,350,205,175,78,363,1,320,81,150,27,156,293,275,360,221,256,439,177,411,421,281,45,109,436,358,366,370,408,188,198,195,4,437,96,103,372,385,148,191,179,242,336,410,5,231,91,267,239,74,346,436,337,284,54,274,119,8,124,381,108,396,56,221,389,419,204,144,292,425,1],vector(44,i,0))~
 );
 need(#G==g&&#H==g&&L*Mod(concat(G,H),p)==vector(Bx+3,i,Mod(0,p))~,"fixed actual x-coordinate ratio");
 S=sum(i=1,g,X*s[i]*G[i]-s[i]*H[i]);
 need(valuation(S,x)>Bx&&valuation(sum(i=1,g,s[i]*G[i]),x)==3,"pole-degree identity certificate");
 print("PASS actual x map N=",N," genus=",g," degree=",D," precision=",Bx," ratio nullity=",matsize(K)[2]);
 write(Str("target_",N,"_ratio.gpdata"),[p,g, G,H,lift(Mod(C,p))]);
 checksource(E,N,k);
 if(k==2,next);
 \\ The 431 bridge gives a complete canonical presentation and both j maps.
 W=mfatkininit(F,N);A=Mod(C0*(W[2]/W[3])*C0^-1,p);
 need(A*A==matid(g),"Fricke involution");
 K=matker(A-matid(g));need(matsize(K)[2]==8,"Fricke genus eight");
 R=K*matker(K[1..6,]);S=sum(i=1,g,R[i,1]*s[i])+O(x^B);
 need(valuation(S,x)==8,"section vanishes at both cusps");
 old=s;mons=vector(g,i,[i]);
 for(r=2,7,
  dim=(2*r-1)*(g-1);u=if(r==2,g,3);
  new=vector(#old*u,i,(old[(i-1)\u+1]*s[(i-1)%u+1])+O(x^B));
  mat=qmatrix(new,B);ind=matindexrank(mat)[2];
  need(#ind==dim,"complete pluricanonical basis");
  allmons=vector(#new,i,concat(mons[(i-1)\u+1],[(i-1)%u+1]));
  if(r<=3,
   \\ All degree-2 monomials, then all products of the chosen degree-2
   \\ basis with every canonical coordinate. Cubic relations modulo quadrics.
   Bk=r*(2*g-1)+1;
   T=vector(#old*g,i,(old[(i-1)\g+1]*s[(i-1)%g+1])+O(x^B));
   M2=qmatrix(T,Bk);M3=qmatrix(vector(#ind,i,new[ind[i]]),Bk);
   rr=matindexrank(M3)[1];need(#rr==dim,"relation basis rank");
   coef=matrix(dim,dim,i,j,M3[rr[i],j])^-1*matrix(dim,#T,i,j,M2[rr[i],j]);need(M3*coef==M2,"all exact canonical relations");
   write(Str("431_canonical_relations_degree",r,".gpdata"),
      [p,vector(#ind,i,allmons[ind[i]]),vector(#T,i,concat(mons[(i-1)\g+1],[(i-1)%g+1])),lift(coef)]);
   print("PASS canonical reduction table degree ",r," products ",#T," rank ",dim)
  );
  mons=vector(#ind,i,allmons[ind[i]]);
  old=vector(#ind,i,new[ind[i]]);
  print("PASS degree ",r," rank ",#ind)
 );
 T=Ser(Mod(mfcoefs(mfDelta(),B-1),p));
 E4=Ser(Mod(vector(B,i,if(i==1,1,240*sigma(i-1,3))),p));
 targets=[S*T,S*E4^3,S*subst(T,x,x^N),S*subst(E4,x,x^N)^3];
 mat=qmatrix(old,B);
 for(i=1,4,
  J=matinverseimage(mat,qvec(targets[i],B));
  need(#J==455&&mat*J==qvec(targets[i],B),"exact j bridge");
  need(valuation(targets[i],x)==[9,8,439,8][i],"actual cusp orders");
  listput(Jall,lift(J));
  print("PASS j bridge section ",i," nonzero ",#select(j->J[j]!=0,[1..#J]))
 );
 write("431_canonical_j_bridge.gpdata",[p,g,mons,Vec(Jall),lift(R[,1])]);
);
print("CERTIFICATE_COMPLETE")
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
