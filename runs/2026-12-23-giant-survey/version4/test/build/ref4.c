// Reference only: my own reading of design.md items 3 to 7, written from that page (fade4 not read) on top of version 3's published fade3.c.
#include "WORK/giants/scripts/fade3.c"
// camera-nights with a vetted, deep enough plate: night index ci (sorted), camera cc, missed ck, model rate ce, calendar year cy; co[n+1] offsets by night
typedef struct{int nc,m;const int*co,*cc,*ck,*cy;const double*ce;int quiet;}CN;
static double midblock(const CN*q,int cam,int a,int b,int*nb){ // weighted (upper) middle of block values with camera-nights a..b-1 left out; cam<0: all cameras
  static double v[4000],w[4000];int k=0,n=0,y=-1;double K=0,E=0;
  for(int i=0;i<=q->m;i++){ if(i<q->m&&((i>=a&&i<b)||(cam>=0&&q->cc[i]!=cam)))continue;
    if(i==q->m||(q->cy[i]!=y&&n>=5)){if(n>=5&&k<4000){v[k]=(K-E)/n;w[k++]=n;}n=0;K=E=0;if(i==q->m)break;}
    y=q->cy[i];n++;K+=q->ck[i];E+=q->ce[i];}
  *nb=k;if(!k)return 0;double t=0,c=0;for(int i=0;i<k;i++)t+=w[i];
  for(int i=1;i<k;i++)for(int j=i;j>0&&v[j]<v[j-1];j--){double z=v[j];v[j]=v[j-1];v[j-1]=z;z=w[j];w[j]=w[j-1];w[j-1]=z;}
  for(int i=0;i<k;i++){c+=w[i];if(c>.5*t)return v[i]>0?v[i]:0;}return v[k-1]>0?v[k-1]:0;}
static double chance4(const CN*q,int i,int j,double*Ko,double*Eo){int a=q->co[i],b=q->co[j+1],nb;double K=0,E=0,all=-1,qr[256];for(int c=0;c<q->nc;c++)qr[c]=-1;
  for(int k=a;k<b;k++){int c=q->cc[k];if(qr[c]<0){qr[c]=0;if(q->quiet){double x=midblock(q,c,a,b,&nb);if(nb<3){if(all<0){int z;all=midblock(q,-1,a,b,&z);}x=all;}qr[c]=x;}}double e=q->ce[k]+qr[c];if(e>.95)e=.95;K+=q->ck[k];E+=e;}
  *Ko=K;*Eo=E;return K>E?K*log(K/E)-K+E:0;}
int fade4r(int n,const double*jd,const double*m,const u64*ser,const char*miss,const char*mask,double mindepth,double mind,double maxd,double G,int nc,const int*co,const int*cc_,const int*ck,const int*cy,const double*ce,int quiet,const int*ps,const int*pc,const double*pv,double*out){
  if(n<15)return 0; D3 d3={n,nc,jd,m,ser,miss,0,0,ps,pc,pv,G,mindepth,2}; CN q4={nc,co[n],co,cc_,ck,cy,ce,quiet}; int N=1;while(N<n+1)N<<=1;
  double*s=malloc(n*8),*w=malloc(n*8),*bf=malloc(n*8),*af=malloc(n*8),*v=malloc((ps[n]+1)*8);int*r=malloc(n*4),*I=malloc((N+1)*4),*O=malloc((N+1)*4),*O0=calloc(N+1,4),*cc=malloc(nc*4+4);
  memcpy(s,m,n*8);qsort(s,n,8,cmpd);{int*c=calloc(n,4);for(int i=0;i<n;i++){int a=0,b=n;while(a<b){int h=(a+b)/2;if(s[h]<m[i])a=h+1;else b=h;}while(c[a])a++;c[a]=1;r[i]=a;}free(c);}
  for(int i=0;i<n;i++)add(O0,N,r[i],1);
  for(int i=0;i<n;i++){double t[5];bf[i]=af[i]=NAN;if(i>=5){for(int k=0;k<5;k++)t[k]=m[i-5+k];bf[i]=med(t,5);}if(i+5<n){for(int k=0;k<5;k++)t[k]=m[i+1+k];af[i]=med(t,5);}}
  double best=-1;int found=0,lim=N>>1;
  for(int i=5;i<n-9;i++){ if(mask[i])continue;
    u64 S=0;int tr=-1,cnt=0;double L=bf[i]-.25+(best>mindepth?best:mindepth)-1e-9;
    for(int j=i;j<n-5;j++){ if(mask[j])break; double d=jd[j]-jd[i];if(d>maxd)break; S|=ser[j];cnt+=m[j]>=L;
      int c=j-i+1; if(c<5||d<mind||__builtin_popcountll(S)<2||n-c<10)continue;
      if(2*cnt<c||fabs(bf[i]-af[j])>.5+1e-9)continue; if(tr<0){memset(I,0,(N+1)*4);memcpy(O,O0,(N+1)*4);tr=i;} for(;tr<=j;tr++){add(I,N,r[tr],1);add(O,N,r[tr],-1);}
      double B=tmed(O,lim,s,n-c),depth=tmed(I,lim,s,c)-B; if(depth<mindepth||depth<best||(depth==best&&c<=out[3]))continue;
      if(fabs(bf[i]-B)>.25||fabs(af[j]-B)>.25)continue;
      int q=(c+3)/4; double bq=q%2?s[kth(I,lim,q/2+1)]:.5*(s[kth(I,lim,q/2)]+s[kth(I,lim,q/2+1)]); if(bq-B<.25)continue;
      int cd=0,nm=0;for(int a=i;a<=j;a++){nm+=miss[a];cd+=!miss[a]&&m[a]-B>=mindepth;} int need=nm>0&&2*cd<=c;
      int k=0;for(int a=0;a<n;a++)if(a<i||a>j)w[k++]=fabs(m[a]-B); double sc=1.4826*qmed(w,k); if(depth<3*sc)continue;
      if(!second(&d3,i,j,B,depth,need,v,cc))continue;
      double K=0,E=0,g=0; if(need){g=chance4(&q4,i,j,&K,&E); if(g<G)continue;}
      best=depth;found=1;out[0]=i;out[1]=j;out[2]=depth;out[3]=c;out[4]=B;out[5]=sc;out[7]=g;out[8]=K;out[9]=E;out[10]=need;}}
  free(s);free(w);free(bf);free(af);free(v);free(r);free(I);free(O);free(O0);free(cc);return found;}
