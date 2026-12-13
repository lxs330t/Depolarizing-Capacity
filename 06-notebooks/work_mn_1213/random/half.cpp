#include <cmath>
#include <algorithm>
#include <cstdio>
#include <vector>
#include <cstdlib>
using namespace std;
double f[2][251][501],r[2][501];
double P[251][501][7],Q[251][501][7];
double best(double p,int k,int T,int L,int maxd,bool verbose) {
 double q=p/3,w=1-p,eta=1-4*q,nu=2*sqrt(w*q)+2*q,ell=log(w/q),sigma=2*sqrt(w*q)/nu,h=pow(nu,k),b=pow(eta,2*k),g=log(nu/(eta*eta)),lg=log1p(h)-log1p(b);
 for(int j=0;j<=L;j++)r[0][j]=0;r[0][0]=1;
 for(int i=0;i<k;i++){
  for(int j=0;j<=L;j++)r[1][j]=0;
  for(int j=0;j<=i&&j<L;j++){r[1][j]+=r[0][j]*(1-sigma);r[1][j+1]+=r[0][j]*sigma/2;r[1][abs(j-1)]+=r[0][j]*sigma/2;}
  for(int j=0;j<=L;j++)r[0][j]=r[1][j];
 }
 double th=.5,D=0;
 for(int j=0;j<=L;j++){r[0][j]*=.5;
    r[1][j]=r[0][j]*pow((1+exp(-ell*j/2)),th);
    double x=ell*j/2;
    D+=r[0][j]*(exp(-x)*expm1(th*log1p(exp(x)))+exp(x)*expm1(th*log1p(exp(-x))));
 }
 for(int m=0;m<2;m++){
  for(int t=0;t<=T;t++)for(int j=0;j<=L;j++)f[m][t][j]=0;f[m][0][0]=1;
  for(int t=1;t<=T;t++)for(int j=0;j<=L;j++)for(int a=0;a<=min(min(k,j),66);a++)f[m][t][j]+=f[m][t-1][j-a]*r[m][a];
 }
 for(int i=0;i<=T;i++)for(int a=0;a<=L;a++)for(int u=0;u<=min(6,L-a);u++){P[i][a][u]=Q[i][a][u]=0;}
 for(int t=1;t<=T;t++){
  double coeff=1;
  for(int v=0;v<=t;v++){
   for(int a=0;a<=L;a++)for(int u=0;u<=min(6,L-a);u++){
    P[t][a][u]+=coeff*f[0][v][a]*f[0][t-v][a+u];
    Q[t][a][u]+=coeff*f[1][v][a]*f[1][t-v][a+u];
   }
   coeff*=(t-v)*1./(v+1);
  }
 }
 double bestlog=-1e6;int bd=0;double bz=0,bl=0,ratio=0,nn=0;
 for(double s=2.1;s<=4.41;s+=.01){
  double n=ceil(s/lg),z=n*h;
  vector<double>A(maxd+2),B(maxd+2);
  double pr=exp(-n*log1p(h));
  for(int t=1;t<=T;t++){
   pr*=(n-t+1)*h/t;
   if(pr<1e-16)continue;
   double base=(n-t)*log1p(h*D)-th*log(2.);
   for(int a=0;a<=L;a++){
    for(int u=0;u<=min(L-a,6);u++){
     double pp=P[t][a][u],qq=Q[t][a][u];
     if(pp<1e-20)continue;
     double c=base+th*ell*a/2+log(qq/pp),x=ell*u/2;
     int i=ceil(c/(th*log(2.))),j=ceil((c+th*x)/(th*log(2.)));
     double v=pr*pp*exp(x)*log1p(exp(-2*x));
     if(i<=maxd){A[i]+=v;B[i]+=v*exp(c-th*i*log(2.));}
     if(u>0&&j<=maxd){v=pr*pp*exp(-x)*log1p(exp(2*x));A[j]+=v;B[j]+=v*exp(c+th*(x-j*log(2.)));}
    }
   }
  }
  double alle=0.,cost=0.;
  for(int d=1;d<=maxd;d++){
   alle+=A[d];cost=pow(.5,th)*cost+B[d];
   double ev=alle-cost;
   double chi=exp(-d*log(2.)+n*log1p(b)),j2=exp(-2*d*log(2.)+n*(log1p(6*b+b*b)-log1p(b))),j3=exp(n*(log1p(b*b)-log1p(b)));
   double gap=ev-exp(-n*lg)*.5*(1+sqrt(3*chi+2*j2+j3));
   if(gap<=0)continue;
   double V=(log(gap)-log(n*k*log(2.))-d*log(2.)+n*log1p(h))/log(10.);
   if(V>bestlog){bestlog=V;bd=d;bz=z;bl=ev;ratio=gap;nn=n;}
  }
 }
 if(verbose)printf("k=%d log10=%12.5f d=%4d z=%9.5f n=%18.12e E=%11.8g gap=%11.8g\n",k,bestlog,bd,bz,nn,bl,ratio);fflush(stdout);
 return bestlog;
}
int main(int argc,char **argv){
 for(int k=atoi(argv[1]);k<=atoi(argv[2]);k+=atoi(argv[3]))best(.184,k,atoi(argv[4]),atoi(argv[5]),atoi(argv[6]),true);
}
