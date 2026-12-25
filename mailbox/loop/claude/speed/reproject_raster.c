#include <math.h>
typedef struct{float x,y,z;}V;
static V mix(V a,V b,float t){V r={a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,a.z+(b.z-a.z)*t};return r;}
void raster(const float*T,const int*ID,int n,float L,float R,float B,float Tp,int W,int H,float*iz,int*id){
 for(int i=0;i<W*H;i++){iz[i]=0;id[i]=-1;}
 for(int k=0;k<n;k++){const V*p=(const V*)(T+9*k);V q[4];int m=0;const float nr=-0.05f;
  for(int e=0;e<3;e++){V a=p[e],b=p[(e+1)%3];int ia=a.z<nr,ib=b.z<nr;if(ia)q[m++]=a;if(ia!=ib)q[m++]=mix(a,b,(nr-a.z)/(b.z-a.z));}
  for(int t=1;t+1<m;t++){V v[3]={q[0],q[t],q[t+1]};float x[3],y[3],w[3];
   for(int j=0;j<3;j++){w[j]=1.f/-v[j].z;x[j]=(v[j].x*w[j]-L)/(R-L)*W-.5f;y[j]=(Tp-v[j].y*w[j])/(Tp-B)*H-.5f;}
   float A=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(A)<1e-8f)continue;
   float a0=fminf(x[0],fminf(x[1],x[2])),a1=fmaxf(x[0],fmaxf(x[1],x[2])),b0=fminf(y[0],fminf(y[1],y[2])),b1=fmaxf(y[0],fmaxf(y[1],y[2]));
   if(a1<0||b1<0||a0>W-1||b0>H-1)continue;
   int X0=a0<0?0:(int)ceilf(a0),X1=a1>W-1?W-1:(int)a1,Y0=b0<0?0:(int)ceilf(b0),Y1=b1>H-1?H-1:(int)b1;
   for(int Y=Y0;Y<=Y1;Y++)for(int X=X0;X<=X1;X++){
    float l1=((X-x[0])*(y[2]-y[0])-(x[2]-x[0])*(Y-y[0]))/A,l2=((x[1]-x[0])*(Y-y[0])-(X-x[0])*(y[1]-y[0]))/A,l0=1-l1-l2;
    if(l0<-1e-5f||l1<-1e-5f||l2<-1e-5f)continue;float z=l0*w[0]+l1*w[1]+l2*w[2];
    if(z>iz[Y*W+X]){iz[Y*W+X]=z;id[Y*W+X]=ID[k];}}}}}
