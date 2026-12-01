import os,json
from urllib.parse import urlparse
from http.client import HTTPConnection
N=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);q=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+d,f+e;q.append(a*4+b//2 if 0<=a<8 and 0<=b<8 and not(a+b)&1 else -1)
 N.append(tuple(q))
R=(0,3,7,12,18,25,34,60)
PM=[0]*32;PK=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 PM[i]=R[r]+3-abs(2*f-7)//2
 PK[i]=8-abs(2*r-7)//2-abs(2*f-7)//2
PW=[PM[(7-(i>>2))*4+(i&3)] for i in range(32)]
KW=[PK[(7-(i>>2))*4+(i&3)] for i in range(32)]
def W(x,t):return(x>0 and t>27)or(x<0 and t<4)
def jump(b,s,i,p,c,o):
 n=0
 for k in range(4):
  if abs(b[i])==1 and(k>1)==(s>0):continue
  m=N[i][k]
  if m<0:continue
  w=b[m]
  if w*s>=0:continue
  t=N[m][k]
  if t<0 or b[t]:continue
  v=b[i];b[i]=0;b[m]=0;b[t]=v;n+=1
  if abs(v)==1 and W(v,t):o.append((tuple(p+[t]),tuple(c+[m])))
  else:jump(b,s,t,p+[t],c+[m],o)
  b[i]=v;b[m]=w;b[t]=0
 if not n and len(p)>1:o.append((tuple(p),tuple(c)))
def gen(b,s):
 o=[];t=[]
 for i,x in enumerate(b):
  if x*s>0:
   jump(b,s,i,[i],[],o)
   d=(0,1) if s>0 else(2,3)
   if abs(x)==2:d=(0,1,2,3)
   for k in d:
    u=N[i][k]
    if u>=0 and not b[u]:t.append(((i,u),()))
 return o or t
def apl(b,m,s):
 p,c=m;v=b[p[0]];n=b[:];n[p[0]]=0
 for x in c:n[x]=0
 if abs(v)==1 and W(v,p[-1]):v*=2
 n[p[-1]]=v
 return n
def ev(b,s):
 t=n=0
 for i,x in enumerate(b):
  if x:
   n+=1
   if x>0:t+=100+PM[i] if x==1 else 130+PK[i]
   else:t-=100+PW[i] if x==-1 else 130+KW[i]
 return(t+t*(24-n)//24)*s
T={};K={};H={};C=[0];L=24000
class E(Exception):pass
def ordm(b,g,tm,p):
 kl=K.get(p,())
 def ky(m):
  v=H.get((m[0][0],m[0][-1]),0)
  if m==tm:v+=100000
  if m[1]:v+=1000+sum(100 if abs(b[x])==1 else 130 for x in m[1])
  elif abs(b[m[0][0]])==1 and W(b[m[0][0]],m[0][-1]):v+=500
  if(m[0][0],m[0][-1])in kl:v+=400
  return -v
 return sorted(g,key=ky)
def q(b,s,a,be,p):
 C[0]+=1
 if C[0]>L:raise E
 g=gen(b,s)
 if not g:return-9999+p
 c=[m for m in g if m[1]]
 v=ev(b,s)
 if not c:return v
 if v>=be:return be
 if v>a:a=v
 c.sort(key=lambda m:-sum(100 if abs(b[x])==1 else 130 for x in m[1]))
 for m in c:
  v=-q(apl(b,m,s),-s,-be,-a,p+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,p):
 C[0]+=1
 if C[0]>L:raise E
 if d<=0:return q(b,s,a,be,p)
 k=(tuple(b),s);e=T.get(k)
 if e and e[0]>=d:
  v=e[1]+p if e[1]<-9000 else e[1]-p if e[1]>9000 else e[1]
  if e[2]==0:return v
  if e[2]==1 and v>=be:return v
  if e[2]==2 and v<=a:return v
 g=gen(b,s)
 if not g:return-9999+p
 o=ordm(b,g,e[3] if e else None,p)
 a0=a;bm=None
 for m in o:
  v=-sr(apl(b,m,s),-s,d-1,-be,-a,p+1)
  if v>a:a=v;bm=m
  if a>=be:break
 if bm and not bm[1] and a>=be:
  kl=K.setdefault(p,[])
  if(bm[0][0],bm[0][-1])not in kl:kl[:]=[(bm[0][0],bm[0][-1])]+kl[:1]
  H[(bm[0][0],bm[0][-1])]=H.get((bm[0][0],bm[0][-1]),0)+d*d
 if len(T)>300000:T.clear()
 w=a-p if a<-9000 else a+p if a>9000 else a
 T[k]=(d,w,0 if a0<a<be else 1 if a>=be else 2,bm)
 return a
def best(b,s):
 global L
 L=9000+1100*sum(map(bool,b))
 g=gen(b,s)
 if len(g)==1:return g[0]
 C[0]=0;bm=g[0];ps=0
 for d in range(1,50):
  try:
   e=T.get((tuple(b),s))
   o=ordm(b,g,e[3] if e else None,0)
   for A,B in((ps-40,ps+40),(-10**9,10**9)):
    a=A;bb=bm
    for m in o:
     v=-sr(apl(b,m,s),-s,d-1,-B,-a,1)
     if v>a:a=v;bb=m
    if A<a<B:break
   bm=bb;ps=a
  except E:break
 return bm
def nm(i):return chr(97+(i&3)*2+((i>>2)&1))+str((i>>2)+1)
def ps(s):
 p=s.split();b=[0]*32
 for i,ch in enumerate(p[0]):b[i]=1 if ch=='b' else 2 if ch=='B' else-1 if ch=='w' else-2 if ch=='W' else 0
 return b,1 if p[1]=='b' else-1
u=urlparse(os.environ['MAKEFUN_ENV_URL'])
c=HTTPConnection(u.hostname,u.port or 80)
def post(p,o):
 c.request('POST',u.path+p,json.dumps(o),{'Content-Type':'application/json'})
 r=c.getresponse();d=r.read()
 return json.loads(d) if d else{}
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 lg=g.get('legal_moves')or[]
 if not lg:continue
 b,s=ps(g['position'])
 m=best(b,s)
 ms=''.join(nm(i) for i in m[0])
 if ms not in lg:ms=lg[0]
 post('/move',{'game':g['game'],'move':ms})
