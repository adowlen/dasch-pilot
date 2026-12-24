// Version 3 of the fade search (v3/design.md): nights on which the star was missed on a deep enough plate carry the plate limit as a lower bound.
// For every run of nights [i,j], mind to maxd days long, >=5 nights, >=2 cameras, with B = median of all OTHER nights:
//   depth = median(inside) - B >= mindepth;  median of the brightest quarter inside - B >= 0.25;  the 5 nights before and the 5 after have medians within 0.25 of B;
//   depth >= 3 * 1.4826 * MAD(other nights);
//   a run needs its missing nights if it has at least one night with nothing but missing rows and no more than half its nights are detections at least mindepth fainter than B. Then
//     outside the run there must be at least OUTMIN deep enough camera-nights with no more than OUTMAX of them missed, all cameras pooled, and
//     chance rule: K ln(K/E) - K + E >= G for K missed and E expected camera-nights;
//   second camera: plates without the most-used camera (each in turn if tied) have median - B >= depth/2, a missed plate counting as infinitely faint; if missed nights are needed, at least 2 of them agree.
// Returns the deepest run that passes all of these (ties: more nights, then earlier).
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
static int cmpd(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
static double med(double*v,int n){qsort(v,n,sizeof(double),cmpd);return n%2?v[n/2]:.5*(v[n/2-1]+v[n/2]);}
static int kth(const int*T,int L,int k){int p=0;for(int s=L;s;s>>=1)if(T[p+s]<k){p+=s;k-=T[p];}return p;} // 0-based rank of k-th smallest (k from 1)
static void add(int*T,int n,int i,int d){for(i++;i<=n;i+=i&-i)T[i]+=d;}
typedef struct{double*s;int*T;int L;}Q;
static double tmed(const int*T,int L,const double*s,int n){return n%2?s[kth(T,L,n/2+1)]:.5*(s[kth(T,L,n/2)]+s[kth(T,L,n/2+1)]);}
#define OUTMAX .10
#define OUTMIN 20
typedef struct{int n,nc;const double*jd,*m;const u64*ser;const char*miss;const int*PN,*PK,*ps,*pc;const double*pv;double G,mindepth;int two;}D3;
static double qmed(double*v,int n);
static double chance(const D3*d,int i,int j,double*Kout,double*Eout,int*often){ // camera-nights with a deep enough plate; PN, PK are running totals by camera, nc rows of n+1
  int n=d->n;double Na=0,Ka=0,K=0,E=0;for(int c=0;c<d->nc;c++){const int*p=d->PN+c*(n+1),*k=d->PK+c*(n+1);Na+=p[n]-(p[j+1]-p[i]);Ka+=k[n]-(k[j+1]-k[i]);}
  double all=Na>0?Ka/Na:0;*often=Na<OUTMIN||Ka>OUTMAX*Na+1e-9;
  for(int c=0;c<d->nc;c++){const int*p=d->PN+c*(n+1),*k=d->PK+c*(n+1);double ni=p[j+1]-p[i],ki=k[j+1]-k[i],no=p[n]-ni,r=no>=20?(k[n]-ki)/no:all;if(r<.02)r=.02;K+=ki;E+=ni*r;}
  *Kout=K;*Eout=E;return K>E?K*log(K/E)-K+E:0;}
static int second(const D3*d,int i,int j,double B,double depth,int need,double*v,int*cnt){
  int a=d->ps[i],b=d->ps[j+1],mx=0;memset(cnt,0,d->nc*4);for(int k=a;k<b;k++)if(++cnt[d->pc[k]]>mx)mx=cnt[d->pc[k]];
  for(int c=0;c<d->nc;c++)if(cnt[c]==mx){int k=0,g=0;for(int q=a;q<b;q++)if(d->pc[q]!=c){v[k++]=d->pv[q];g+=d->pv[q]-B>=.5*depth;}if(!k||(need&&g<d->two)||qmed(v,k)-B<.5*depth)return 0;}
  return 1;}
int fade3(int n,const double*jd,const double*m,const u64*ser,const char*miss,const char*mask,double mindepth,double mind,double maxd,double G,int two,int nc,const int*PN,const int*PK,const int*ps,const int*pc,const double*pv,double*out){
  if(n<15)return 0; D3 d3={n,nc,jd,m,ser,miss,PN,PK,ps,pc,pv,G,mindepth,two}; int N=1;while(N<n+1)N<<=1;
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
      int cd=0,nm=0;for(int a=i;a<=j;a++){nm+=miss[a];cd+=!miss[a]&&m[a]-B>=mindepth;} int need=nm>0&&2*cd<=c,often; double K,E,g=chance(&d3,i,j,&K,&E,&often); if(need&&(often||g<G))continue;
      int k=0;for(int a=0;a<n;a++)if(a<i||a>j)w[k++]=fabs(m[a]-B); double sc=1.4826*qmed(w,k); if(depth<3*sc)continue;
      if(!second(&d3,i,j,B,depth,need,v,cc))continue;
      best=depth;found=1;out[0]=i;out[1]=j;out[2]=depth;out[3]=c;out[4]=B;out[5]=sc;out[6]=bq-B;out[7]=g;out[8]=K;out[9]=E;out[10]=need;}}
  free(s);free(w);free(bf);free(af);free(v);free(r);free(I);free(O);free(O0);free(cc);return found;}
// Median by selection; the same value as med(), faster.
static double qmed(double*v,int n){int k=n/2,l=0,h=n-1;while(l<h){double p=v[(l+h)/2];int i=l,j=h;while(i<=j){while(v[i]<p)i++;while(v[j]>p)j--;if(i<=j){double t=v[i];v[i]=v[j];v[j]=t;i++;j--;}}if(k<=j)h=j;else if(k>=i)l=i;else break;}
  if(n%2)return v[k];double b=v[0];for(int i=1;i<k;i++)if(v[i]>b)b=v[i];return .5*(b+v[k]);}
// Camera zero points from overlaps (README, 'corrected again'). Plates in date order, cameras numbered alphabetically. The camera with the most plates is the reference.
// The others, most plates first, are shifted by the median of plate minus median of its neighbors (other cameras, within w days, at least 5), magnitudes as they stand; 5 passes.
// out[c] = total shift to subtract; good[c] = plates that count (under 20: not shifted; -1: reference or absent).
void shifts(int n,const double*jd,const double*mag,const int*cam,int nc,double w,double*out,int*good){
  double*m=malloc(n*8),*q=malloc(n*8),*v=malloc(n*8);int*A=malloc(n*4),*B=malloc(n*4),*cnt=calloc(nc,4),*ord=malloc(nc*4),no=0,a=0,b=0;memcpy(m,mag,n*8);
  for(int i=0;i<n;i++){cnt[cam[i]]++;while(jd[a]<jd[i]-w)a++;while(b<n&&jd[b]<=jd[i]+w)b++;A[i]=a;B[i]=b;}
  for(int c=0;c<nc;c++){out[c]=0;good[c]=-1;if(!cnt[c])continue;int k=no++;while(k>0&&cnt[ord[k-1]]<cnt[c]){ord[k]=ord[k-1];k--;}ord[k]=c;}
  for(int p=0;p<5;p++)for(int o=1;o<no;o++){int c=ord[o],g=0;if(p&&good[c]<20)continue;
    for(int i=0;i<n;i++)if(cam[i]==c){int k=0;for(int j=A[i];j<B[i];j++)if(cam[j]!=c)v[k++]=m[j];if(k>=5)q[g++]=m[i]-qmed(v,k);}
    good[c]=g;if(g<20)continue;double d=qmed(q,g);out[c]+=d;for(int i=0;i<n;i++)if(cam[i]==c)m[i]-=d;}
  free(m);free(q);free(v);free(A);free(B);free(cnt);free(ord);}
