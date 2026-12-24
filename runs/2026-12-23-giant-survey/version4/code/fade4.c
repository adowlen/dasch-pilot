// Version 4 of the fade search (version4 design.md, items 5 to 7). Same runs, depth, flank, brightest-quarter, scatter and second-camera rules as version 3 (fade3.c). What changed is how missing nights are judged:
// they arrive already checked against neighbors on the same plate, and the number of misses to expect no longer comes from the star's own missing share outside the run.
//   a run needs its missing nights if it has at least one night with nothing but missing rows and no more than half its nights are detections at least mindepth fainter than B. Then
//     chance rule: K ln(K/E) - K + E >= G for K missed and E expected camera-nights in the run. E adds up, camera-night by camera-night, what a normal star would miss plus this star's own quiet rate, measured outside the run;
//     second camera: at least two plates of other cameras that reach half the depth. A missing plate reaches its own limit and no more (item 7; review R7).
//   a run that doesn't need them is judged without the chance rule, and no level is given for it (review R18).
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
typedef struct{int nc;const int*ps,*pc;const double*pv;int two;}D4;
static double qmed(double*v,int n);
// The star's own quiet missing rate for each camera, on top of what a normal star would miss (v4/design.md, item 6). Camera-nights in time order: cam, year, miss (0 or 1), q (expected for a normal star).
// Those from a up to b (the run being judged) are left out. A camera's camera-nights are cut into blocks of whole calendar years with at least BLK of them; each block's value is
// (misses - expected) / camera-nights; the camera's rate is the middle block, blocks weighted by their camera-nights (the upper of two if they tie), never under 0.
// A camera with fewer than 3 blocks left gets the same number worked out for all cameras together.
// The run being judged cuts the record in two (review R8): the block in progress is closed there, and each side is cut into blocks on its own. Camera-nights left over at the end of a side, fewer than BLK,
// join the last block of that side; a side with fewer than BLK in all makes no block. If there is no block at all, everything left is one block.
#define BLK 5
typedef struct{double v,w;}VW;
static int cmpv(const void*a,const void*b){double x=((VW*)a)->v,y=((VW*)b)->v;return (x>y)-(x<y);}
static int blocks(int n,const int*cam,const int*year,const double*miss,const double*q,int c,int a,int b,VW*o){
  int no=0,first=0,y=-99999;double k=0,e=0,w=0,tk=0,te=0,tw=0; // first: first block of this side
  for(int i=0;i<=n;i++){
    int cut=i==a&&b>a;
    if(cut||i==n){ // end of a side
      if(w>=BLK){o[no].v=(k-e)/w;o[no++].w=w;}else if(w>0&&no>first){VW*l=o+no-1;l->v=(l->v*l->w+k-e)/(l->w+w);l->w+=w;}
      if(i==n)break; first=no;y=-99999;k=e=w=0;i=b-1;continue;}
    if(c>=0&&cam[i]!=c)continue;
    if(year[i]!=y&&w>=BLK){o[no].v=(k-e)/w;o[no++].w=w;k=e=w=0;}
    y=year[i];k+=miss[i];e+=q[i];w+=1;tk+=miss[i];te+=q[i];tw+=1;}
  if(!no&&tw>0){o[0].v=(tk-te)/tw;o[0].w=tw;no=1;}
  return no;}
static double middle(VW*o,int n){double t=0,s=0;if(!n)return 0;for(int i=0;i<n;i++)t+=o[i].w;qsort(o,n,sizeof(VW),cmpv);for(int i=0;i<n;i++){s+=o[i].w;if(s>.5*t+1e-9)return o[i].v>0?o[i].v:0;}return o[n-1].v>0?o[n-1].v:0;}
void quiet(int n,const int*cam,const int*year,const double*miss,const double*q,int nc,int a,int b,double*out){
  VW*o=malloc((n+1)*sizeof(VW));double all=middle(o,blocks(n,cam,year,miss,q,-1,a,b,o));for(int c=0;c<nc;c++){int k=blocks(n,cam,year,miss,q,c,a,b,o);out[c]=k>=3?middle(o,k):all;}free(o);}
typedef struct{int n;const int*op,*cam,*year;const double*miss,*q;}CN; // camera-nights; op[i] is the first one of night i
static double chance(double K,double E){return K>E?K*log(K/E)-K+E:0;}
static double judge(const CN*t,int nc,int i,int j,double G,double*ex,double*Kout,double*Eout){
  int a=t->op[i],b=t->op[j+1];double K=0,E=0;for(int k=a;k<b;k++){K+=t->miss[k];E+=t->q[k];}*Kout=K;*Eout=E;double g=chance(K,E);if(g<G)return g; // the quiet rate can only lower it
  quiet(t->n,t->cam,t->year,t->miss,t->q,nc,a,b,ex);E=0;for(int k=a;k<b;k++){double p=t->q[k]+ex[t->cam[k]];E+=p>.95?.95:p;}*Eout=E;return chance(K,E);}
static int second(const D4*d,int i,int j,double B,double depth,int need,double*v,int*cnt){
  int a=d->ps[i],b=d->ps[j+1],mx=0;memset(cnt,0,d->nc*4);for(int k=a;k<b;k++)if(++cnt[d->pc[k]]>mx)mx=cnt[d->pc[k]];
  for(int c=0;c<d->nc;c++)if(cnt[c]==mx){int k=0,g=0;for(int q=a;q<b;q++)if(d->pc[q]!=c){v[k++]=d->pv[q];g+=d->pv[q]-B>=.5*depth;}if(!k||(need&&g<d->two)||qmed(v,k)-B<.5*depth)return 0;}
  return 1;}
int fade4(int n,const double*jd,const double*m,const u64*ser,const char*miss,const char*mask,double mindepth,double mind,double maxd,double G,int two,int nc,int nt,const int*op,const int*tcam,const int*tyear,const double*tmiss,const double*tq,const int*ps,const int*pc,const double*pv,double*out){
  if(n<15)return 0; D4 d3={nc,ps,pc,pv,two};CN t={nt,op,tcam,tyear,tmiss,tq};double*ex=malloc((nc+1)*8); int N=1;while(N<n+1)N<<=1;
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
      int cd=0,nm=0;for(int a=i;a<=j;a++){nm+=miss[a];cd+=!miss[a]&&m[a]-B>=mindepth;} int need=nm>0&&2*cd<=c; double K=0,E=0,g=0;
      int k=0;for(int a=0;a<n;a++)if(a<i||a>j)w[k++]=fabs(m[a]-B); double sc=1.4826*qmed(w,k); if(depth<3*sc)continue;
      if(!second(&d3,i,j,B,depth,need,v,cc))continue;
      if(need){g=judge(&t,nc,i,j,G,ex,&K,&E);if(g<G)continue;}else g=K=E=NAN;
      best=depth;found=1;out[0]=i;out[1]=j;out[2]=depth;out[3]=c;out[4]=B;out[5]=sc;out[6]=bq-B;out[7]=g;out[8]=K;out[9]=E;out[10]=need;}}
  free(s);free(w);free(bf);free(af);free(v);free(r);free(I);free(O);free(O0);free(cc);free(ex);return found;}
// Median by selection; the same value as med(), faster.
static double qmed(double*v,int n){int k=n/2,l=0,h=n-1;while(l<h){double p=v[(l+h)/2];int i=l,j=h;while(i<=j){while(v[i]<p)i++;while(v[j]>p)j--;if(i<=j){double t=v[i];v[i]=v[j];v[j]=t;i++;j--;}}if(k<=j)h=j;else if(k>=i)l=i;else break;}
  if(n%2)return v[k];double b=v[0];for(int i=1;i<k;i++)if(v[i]>b)b=v[i];return .5*(b+v[k]);}
