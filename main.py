import json,os,urllib.request as H
u=os.environ['MAKEFUN_ENV_URL']
def P(t,b):
 r=H.Request(u+t,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with H.urlopen(r) as s:return json.load(s)
D=((1,1),(1,-1),(-1,1),(-1,-1))
S=[[-1]*4 for _ in range(32)];J=[[0]*4 for _ in range(32)]
for i in range(32):
 a=i//4;f=(i%4)*2+a%2
 for d,(x,y) in enumerate(D):
  m,n=a+x,f+y
  if 0<=m<8 and 0<=n<8 and (m+n)%2==0:
   S[i][d]=m*4+n//2;X,Y=a+2*x,f+2*y
   if 0<=X<8 and 0<=Y<8:J[i][d]=(X*4+Y//2,m*4+n//2)
W=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1) for i in range(32)]
A=[0,4,8,12,18,26,36,0];K=[0,2,4,6,6,4,2,0];C=[0,2,4,4,4,4,2,0]
V=[[0]*32 for _ in range(5)]
for i in range(32):
 a=i//4;f=(i%4)*2+a%2
 V[3][i]=100+A[a]+C[f]+6*(a==0)
 V[4][i]=175+K[a]+C[f]
 V[1][i]=-(100+A[7-a]+C[f]+6*(a==7))
 V[0][i]=-(175+K[7-a]+C[f])
Y={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
def f(b,s,q,p,c,e,o,t):
 v=0
 for x in o:
  j=J[q][x]
  if j and b[j[0]]==0 and b[j[1]]*s<0:
   v=1;w=b[j[1]];b[j[1]]=0;b[q]=0;b[j[0]]=e;k=p+(j[0],);l=c+(j[1],);a=j[0]//4
   if e==s and a==(s+1)//2*7:t.append((k,l))
   else:f(b,s,j[0],k,l,e,o,t)
   b[j[0]]=0;b[j[1]]=w;b[q]=e
 if not v and c:t.append((p,c))
def G(b,s):
 t=[]
 for i,e in enumerate(b):
  if e*s<=0:continue
  o=Y[e];v=0
  for x in o:
   j=J[i][x]
   if j and b[j[0]]==0 and b[j[1]]*s<0:v=1;break
  if v:f(b,s,i,(i,),(),e,o,t)
 return t
def M(b,s):
 c=G(b,s)
 if c:return c
 t=[];o=(0,1) if s==1 else (2,3)
 for i,e in enumerate(b):
  if e*s<=0:continue
  d=(0,1,2,3) if abs(e)==2 else o
  for x in d:
   y=S[i][x]
   if y>=0 and b[y]==0:t.append(((i,y),()))
 return t
def A(b,m):
 p,c=m;e=b[p[0]];o=e;v=[]
 for x in p[1:]:b[x]=0
 b[p[0]]=0
 for x in c:v.append(b[x]);b[x]=0
 if abs(e)==1:
  a=p[-1]//4
  if a==(e+1)//2*7:e=2 if e==1 else -2
 b[p[-1]]=e
 return (p[0],p[-1],o,c,v)
def U(b,u):
 s,e,o,c,v=u;b[e]=0;b[s]=o
 for x,y in zip(c,v):b[x]=y
def E(b):
 s=0;n=0;d=0
 for i,e in enumerate(b):
  if e:s+=V[e+2][i];n+=1;d+=(100 if abs(e)==1 else 175)*(1 if e>0 else -1)
 if n<=16:s+=d*(16-n)//32
 return s
T={};L={};N=[0];B=[14000]
X=Exception
def O(m,b,s,t,y):
 z=[]
 for w in m:
  p,c=w;v=0
  if t is not None and w==t:v+=1000000
  if c:
   v+=10000+len(c)*1000
   for x in c:v+=300 if abs(b[x])==2 else 100
  e=b[p[0]];a=p[-1]//4
  if e==s and a==(s+1)//2*7:v+=5000
  k=L.get(y)
  if k==w:v+=3000
  z.append((v,w))
 z.sort(key=lambda q:-q[0])
 return [w for _,w in z]
def Q(b,s,a,c,y,p):
 N[0]+=1
 if N[0]>B[0]:raise X
 t=s*E(b)
 if t>=c:return c
 if t>a:a=t
 if not p:return a
 for m in O(p,b,s,None,y):
  u=A(b,m)
  try:v=-Q(b,-s,-c,-a,y+1,G(b,-s))
  except X:U(b,u);raise
  U(b,u)
  if v>=c:return c
  if v>a:a=v
 return a
def Z(b,s,d,a,c,y):
 N[0]+=1
 if N[0]>B[0]:raise X
 m=M(b,s)
 if not m:return -100000+y
 if d<=0:return Q(b,s,a,c,y,m[0][1] and m or None)
 k=(tuple(b),s);e=T.get(k);t=e[3] if e else None
 if e and e[0]>=d:
  _,g,v,_=e
  if g==0:return v
  if g==1 and v>=c:return v
  if g==2 and v<=a:return v
 o=O(m,b,s,t,y);v=-10**9;w=o[0];g=2
 for i,mm in enumerate(o):
  u=A(b,mm)
  try:
   if i==0:v2=-Z(b,-s,d-1,-c,-a,y+1)
   else:
    v2=-Z(b,-s,d-1,-a-1,-a,y+1)
    if a<v2<c:v2=-Z(b,-s,d-1,-c,-a,y+1)
  except X:U(b,u);raise
  U(b,u)
  if v2>v:v=v2;w=mm
  if v2>a:a=v2;g=0
  if a>=c:
   g=1;L[y]=mm
   break
 if len(T)>300000:T.clear()
 T[k]=(d,g,v,w)
 return v
def R(b,s,m):
 n=sum(1 for e in b if e)
 B[0]=28000 if n<=12 else 14000
 N[0]=0;w=m[0];d=1
 while d<=40:
  try:
   o=O(m,b,s,None,0);x=o[0];a=-10**9
   for mm in o:
    u=A(b,mm)
    try:v=-Z(b,-s,d-1,-10**9,-a,1)
    except X:U(b,u);raise
    U(b,u)
    if v>a:a=v;x=mm
   w=x;d+=1
  except X:break
 return w
if __name__=='__main__':
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   h=g['position'].split();b=[0]*32
   for i,c in enumerate(h[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
   s=1 if h[1]=='b' else -1
   m=M(b,s);w=R(b,s,m);o=''.join(W[x] for x in w[0])
   try:g=P('/move',{'game':g['game'],'move':o})
   except Exception:g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
