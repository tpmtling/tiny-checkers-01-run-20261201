import json,os,sys
import urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 try:
  with U.urlopen(U.Request(E+p,data=json.dumps(b).encode()),timeout=9)as r:return json.load(r)
 except:return None
def sq(r,f):return-1 if r<0 or r>7 or f<0 or f>7 else r*4+(f-r%2)//2
M=[103,107,107,107,105,105,105,101,106,114,114,110,115,119,119,111,116,124,124,120,125,129,129,121,132,136,136,136,135,135,135,131]
K=[234,248,248,240,240,248,248,234,242,256,256,248,248,256,256,242,242,256,256,248,248,256,256,242,234,248,248,240,240,248,248,234]
T=[[-K[31-i]for i in range(32)],[-M[31-i]for i in range(32)],[0]*32,M,K]
NB=[];EV=[0];NP=[0]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;NB.append((sq(r-1,f-1),sq(r-1,f+1),sq(r+1,f-1),sq(r+1,f+1)))
def jmp(b,s,i,p,pa,ca,out):
 f=0
 for d in range(4):
  if p*p<4 and(d<2)==(s>0):continue
  j=NB[i][d]
  if j<0 or b[j]*s>=0:continue
  l=NB[j][d]
  if l<0 or b[l]:continue
  f=1;t=b[j];b[j]=0;b[i]=0;b[l]=p;r=l//4
  if p*p==1 and(r==7 if s>0 else r==0):b[l]=p*2;out.append((pa+(l,),ca+(j,)));b[l]=0
  else:jmp(b,s,l,p,pa+(l,),ca+(j,),out)
  b[j]=t;b[i]=p;b[l]=0
 if not f and len(pa)>1:out.append((pa,ca))
def gen(b,s):
 c=[];q=[]
 for i in range(32):
  p=b[i]
  if p*s<=0:continue
  for d in range(4):
   if p*p<4 and(d<2)==(s>0):continue
   j=NB[i][d]
   if j<0:continue
   if b[j]==0:q.append(((i,j),()))
   elif b[j]*s<0:
    l=NB[j][d]
    if l>=0 and not b[l]:
     t=b[j];b[j]=0;b[i]=0;b[l]=p;r=l//4
     if p*p==1 and(r==7 if s>0 else r==0):b[l]=p*2;c.append(((i,l),(j,)));b[l]=0
     else:jmp(b,s,l,p,(i,l),(j,),c)
     b[j]=t;b[i]=p;b[l]=0
 return c or q
def do(b,m):
 a,z=m[0][0],m[0][-1];q=b[a];p=q;EV[0]-=T[q+2][a];b[a]=0;c=[]
 for j in m[1]:
  v=b[j];c.append((j,v));EV[0]-=T[v+2][j];NP[0]-=1;b[j]=0
 if p*p==1 and(z//4==7 if p>0 else z//4==0):p*=2
 b[z]=p;EV[0]+=T[p+2][z]
 return q,c
def un(b,m,q,c):
 a,z=m[0][0],m[0][-1];p=b[z];EV[0]-=T[p+2][z];b[z]=0;b[a]=q;EV[0]+=T[q+2][a]
 for j,v in c:b[j]=v;EV[0]+=T[v+2][j];NP[0]+=1
TT={};N=[0];LIM=[0];TOT=[0];POOL=26*10**6
class X(Exception):pass
def sr(b,s,d,a,be,pl,nc):
 N[0]+=1
 if N[0]>LIM[0]:raise X
 ms=gen(b,s)
 if not ms:return-100000+pl
 if d<=0 and not ms[0][1]:
  sc=EV[0]
  if NP[0]<=14 and sc:sc=sc*(40-NP[0])//26
  return sc*s
 e=None;mv=None
 if d>=1:
  key=(tuple(b),s);e=TT.get(key)
  if e is not None:
   if e[0]>=d:
    v,f=e[1],e[2]
    if f==0:return v
    if f==1 and v>=be:return v
    if f==2 and v<=a:return v
   mv=e[3]
 if not ms[0][1]and mv and len(ms)>2:ms.sort(key=lambda m:-(m==mv))
 ao=a;bv=-9**9
 for mi,m in enumerate(ms):
  q,c=do(b,m)
  try:
   if m[1]:v=-sr(b,-s,d-1,-be,-a,pl+1,0)
   elif nc+1>=40:v=0
   elif mi==0:v=-sr(b,-s,d-1,-be,-a,pl+1,nc+1)
   else:
    v=-sr(b,-s,d-1,-a-1,-a,pl+1,nc+1)
    if a<v<be:v=-sr(b,-s,d-1,-be,-a,pl+1,nc+1)
  except X:un(b,m,q,c);raise
  un(b,m,q,c)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=be:break
 if d>=1:TT[key]=(d,bv,1 if a>=be else 0 if bv>ao else 2,bm)
 return bv
def think(b,s,nc,gl):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 EV[0]=sum(T[p+2][i]for i,p in enumerate(b)if p);NP[0]=sum(1 for p in b if p)
 bm=ms[0];N[0]=0;LIM[0]=max(6000,min(48000,(POOL-TOT[0])//(gl*44+16)))
 for d in range(1,64):
  try:
   ms=[bm]+[m for m in ms if m!=bm];bv=-9**9
   for m in ms:
    q,c=do(b,m)
    try:v=0 if not m[1]and nc+1>=40 else-sr(b,-s,d-1,-9**9,9**9,1,0 if m[1]else nc+1)
    except X:un(b,m,q,c);raise
    un(b,m,q,c)
    if v>bv:bv=v;bm=m
  except X:break
 TOT[0]+=N[0];return bm
def parse(t):
 f=t.split();b=[0]*32;d={"b":1,"B":2,"w":-1,"W":-2}
 for i,ch in enumerate(f[0]):b[i]=d.get(ch,0)
 return b,1 if f[1]=="b"else-1,int(f[2])
def alg(m):return"".join("abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)for i in m[0])
while True:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,nc=parse(g["position"]);G=g["game"]
  try:mv=alg(think(b,s,nc,g["games"]-G+1))
  except:mv=g["legal_moves"][0]
  h=post("/move",{"game":G,"move":mv})or post("/move",{"game":G,"move":g["legal_moves"][0]})
  if not h:sys.exit(1)
  g=h
 TT.clear()
