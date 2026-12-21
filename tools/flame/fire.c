// 2D fire: stable-fluids with buoyancy, cooling, vorticity confinement. Writes uint8 heat frames.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define W 3840
#define H 412
#define N (W*H)
#define I(x,y) ((y)*W+(x))
static float u[N],v[N],T[N],a[N],b[N],p[N],dv[N],w[N];
static inline int wx(int x){return x<0?x+W:x>=W?x-W:x;}
static void adv(float*d,const float*s,float dt,float diss){
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=I(x,y);
  float mx=x-.5f*dt*u[i],my=y-.5f*dt*v[i];
  #define SAMP(S,X,Y,R) {float yy=(Y)<0?0:(Y)>H-1.001f?H-1.001f:(Y);float xx=(X);if(xx<0)xx+=W;if(xx>=W)xx-=W;int x0=(int)xx,y0=(int)yy;float fx=xx-x0,fy=yy-y0;if(x0>=W)x0=0;int x1=x0+1==W?0:x0+1;int y1=y0+1<H?y0+1:y0;R=(S[I(x0,y0)]*(1-fx)+S[I(x1,y0)]*fx)*(1-fy)+(S[I(x0,y1)]*(1-fx)+S[I(x1,y1)]*fx)*fy;}
  float uu,vv,r;SAMP(u,mx,my,uu)SAMP(v,mx,my,vv)
  SAMP(s,x-dt*uu,y-dt*vv,r) d[i]=r*diss;}
}
static float h1(int n){unsigned x=n*374761393u;x=(x^(x>>13))*1274126177u;x^=x>>16;return (x&0xffffff)/16777215.f;}
static float n2(float x,float t){int xi=floorf(x),ti=floorf(t);float fx=x-xi,ft=t-ti;fx=fx*fx*(3-2*fx);ft=ft*ft*(3-2*ft);
 #define K(a,b) h1((a)*7919+(b)*104729+13)
 return (K(xi,ti)*(1-fx)+K(xi+1,ti)*fx)*(1-ft)+(K(xi,ti+1)*(1-fx)+K(xi+1,ti+1)*fx)*ft;}
int main(int c,char**g){int warm=atoi(g[1]),frames=atoi(g[2]),sub=atoi(g[3]);FILE*f=fopen(g[4],"wb");unsigned char*o=malloc(N);
 for(int s=0;s<warm+frames*sub;s++){float t=s*.016f;
  for(int x=0;x<W;x++){float q=n2(x/70.f,t*.8f)*.6f+n2(x/34.f+50,t*1.3f)*.3f+n2(x/11.f+90,t*3.f)*.2f;
   float e=(q-.40f)*3.2f;if(e<0)e=0;if(e>1)e=1;
   for(int y=H-12;y<H;y++){int i=I(x,y);if(e>T[i])T[i]=e;v[i]=v[i]*.5f-.5f*(1.2f+e*4.5f);u[i]+= (n2(x/20.f+200,t*4)-.5f)*.5f;}}
  // forces
  #pragma omp parallel for
  for(int y=1;y<H-1;y++)for(int x=0;x<W;x++){int l=wx(x-1),r=wx(x+1);w[I(x,y)]=.5f*(v[I(r,y)]-v[I(l,y)]-u[I(x,y+1)]+u[I(x,y-1)]);}
  #pragma omp parallel for
  for(int y=2;y<H-2;y++)for(int x=0;x<W;x++){int i=I(x,y),l=wx(x-1),r=wx(x+1);
   float gx=.5f*(fabsf(w[I(r,y)])-fabsf(w[I(l,y)])),gy=.5f*(fabsf(w[i+W])-fabsf(w[i-W]));float m=1/(sqrtf(gx*gx+gy*gy)+1e-4f);
   float eps=.16f;u[i]+=eps*gy*m*w[i];v[i]-=eps*gx*m*w[i];
   v[i]-=.16f*T[i];
   u[i]+=.010f*(n2(x/60.f+7,y/60.f+t*1.1f)-.5f)*(1+2*T[i]);}
  // project
  #pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int l=wx(x-1),r=wx(x+1);float vu=y?v[I(x,y-1)]:v[I(x,y)],vd=y<H-1?v[I(x,y+1)]:0;dv[I(x,y)]=-.5f*(u[I(r,y)]-u[I(l,y)]+vd-vu);}
  for(int k=0;k<44;k++)for(int col=0;col<2;col++){
   #pragma omp parallel for
   for(int y=0;y<H;y++){float*pr=p+y*W;const float*up=y?pr-W:0,*dn=y<H-1?pr+W:pr;for(int x=(y+col)&1;x<W;x+=2){int l=x?x-1:W-1,r=x<W-1?x+1:0;
     float g=.25f*(dv[y*W+x]+pr[l]+pr[r]+(up?up[x]:0)+dn[x]);pr[x]+=1.7f*(g-pr[x]);}}}
  #pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=I(x,y),l=wx(x-1),r=wx(x+1);u[i]-=.5f*(p[I(r,y)]-p[I(l,y)]);
   v[i]-=.5f*((y<H-1?p[i+W]:p[i])-(y?p[i-W]:0));}
  adv(a,u,1,.9985f);adv(b,v,1,.9985f);adv(w,T,1,1);
  memcpy(u,a,sizeof u);memcpy(v,b,sizeof v);
  for(int i=0;i<N;i++){float q=w[i];q-=.0065f+.012f*q*q*q;T[i]=q<0?0:q;}
  if(s>=warm&&(s-warm)%sub==0){for(int i=0;i<N;i++){float q=T[i]*255;o[i]=q>255?255:q;}fwrite(o,1,N,f);}
 }}
