import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 try:
  q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  with urllib.request.urlopen(q,timeout=9) as r: return json.load(r)
 except Exception: return None
F="abcdefgh"
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 NB.append(tuple(-1 if r+dr<0 or r+dr>7 or f+df<0 or f+df>7 else (r+dr)*4+((f+df)-((r+dr)%2))//2 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1))))
M=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 M.append(100+4*r+(6 if r<2 else 0)+(4 if 2<=f<=5 and 2<=r<=5 else 0))
def jmp(b,s,i,p,pa,ca,out):
 f=0
 for d in range(4):
  if p*p<4 and (d<2)==(s>0): continue
  j=NB[i][d]
  if j<0 or b[j]*s>=0: continue
  l=NB[j][d]
  if l<0 or b[l]: continue
  f=1;t=b[j];b[j]=0;b[i]=0;b[l]=p;r=l//4
  if p*p==1 and (r==7 if s>0 else r==0):
   b[l]=p*2;out.append((pa+(l,),ca+(j,)));b[l]=0
  else: jmp(b,s,l,p,pa+(l,),ca+(j,),out)
  b[j]=t;b[i]=p;b[l]=0
 if not f and len(pa)>1: out.append((pa,ca))
def gen(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p*s<=0: continue
  k=p*p==4
  for d in range(4):
   if not k and (d<2)==(s>0): continue
   j=NB[i][d]
   if j<0: continue
   if b[j]==0: q.append(((i,j),()))
   elif b[j]*s<0:
    l=NB[j][d]
    if l>=0 and not b[l]:
     t=b[j];b[j]=0;b[i]=0;b[l]=p;r=l//4
     if p*p==1 and (r==7 if s>0 else r==0):
      b[l]=p*2;c.append(((i,l),(j,)));b[l]=0
     else: jmp(b,s,l,p,(i,l),(j,),c)
     b[j]=t;b[i]=p;b[l]=0
 return c or q
def do(b,m):
 a,z=m[0][0],m[0][-1];q=b[a];b[a]=0;c=[];p=q
 for j in m[1]: c.append((j,b[j]));b[j]=0
 if p*p==1 and (z//4==7 if p>0 else z//4==0): p*=2
 b[z]=p;return q,c
def un(b,m,q,c):
 a,z=m[0][0],m[0][-1];b[z]=0;b[a]=q
 for j,v in c: b[j]=v
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1: s+=M[i]
  elif p==-1: s-=M[31-i]
  elif p==2: s+=175
  elif p==-2: s-=175
 return s
TT={};N=[0];MX=25000
class X(Exception): pass
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>MX: raise X
 if len(TT)>200000: TT.clear()
 ms=gen(b,s)
 if not ms: return -10000+pl
 if d<=0 and not ms[0][1]: return ev(b)*s
 e=None
 if d>=2:
  key=(tuple(b),s)
  e=TT.get(key)
  if e is not None:
   if e[0]>=d:
    v,f,mv=e[1],e[2],e[3]
    if f==0: return v
    if f==1 and v>=be: return v
    if f==2 and v<=a: return v
   mv=e[3]
   if mv in ms: ms=[mv]+[m for m in ms if m!=mv]
   elif ms[0][1]: ms.sort(key=lambda m:-len(m[1]))
  elif ms[0][1]: ms.sort(key=lambda m:-len(m[1]))
 elif ms[0][1]: ms.sort(key=lambda m:-len(m[1]))
 ao=a;bv=-10**9;bm=ms[0]
 for m in ms:
  q,c=do(b,m)
  try: v=-sr(b,-s,d-1,-be,-a,pl+1)
  except X: un(b,m,q,c);raise
  un(b,m,q,c)
  if v>bv: bv=v;bm=m
  if bv>a: a=bv
  if a>=be: break
 if d>=2: TT[key]=(d,bv,1 if a>=be else 0 if bv>ao else 2,bm)
 return bv
def think(b,s):
 ms=gen(b,s)
 if len(ms)==1: return ms[0]
 n=sum(1 for p in b if p)
 D=12 if n<=10 else 9 if n<=16 else 8 if n<=20 else 7
 bm=ms[0]
 N[0]=0
 for d in range(1,D+1):
  try:
   ms=[bm]+[m for m in ms if m!=bm]
   bv=-10**9
   for m in ms:
    q,c=do(b,m)
    try: v=-sr(b,-s,d-1,-10**9,10**9,1)
    except X: un(b,m,q,c);raise
    un(b,m,q,c)
    if v>bv: bv=v;bm=m
  except X: break
 return bm
def parse(t):
 f=t.split();b=[0]*32
 mp={"b":1,"B":2,"w":-1,"W":-2}
 for i,ch in enumerate(f[0]):
  if ch in mp: b[i]=mp[ch]
 return b,1 if f[1]=="b" else -1
def alg(m):
 return "".join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in m[0])
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if not g or g.get("status")=="done": break
  while g.get("status")=="your_move":
   b,s=parse(g["position"])
   try: mv=alg(think(b,s))
   except Exception: mv=g["legal_moves"][0]
   h=post("/move",{"game":g["game"],"move":mv})
   if not h: h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if not h: sys.exit("move failed")
   g=h
  TT.clear()
  print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
 print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
