from json import*
import os,sys
import urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def P(p,b):
 try:
  with U.urlopen(U.Request(E+p,data=dumps(b).encode(),headers={"content-type":"application/json"}))as s:return loads(s.read())
 except:sys.exit(9)
def N(i,d):
 r=i>>2;j=i+(3,4,-5,-4)[d]+(r&1)
 return j if 0<=j<32 and(j>>2)==r+1-2*(d>1)else-1
def SN(i):return"acegbdfh"[i%8]+str(i//4+1)
CM=0x66000
T={};H={};KL=[[0,0]for _ in range(128)]
ND=0;BG=0
class X(Exception):pass
def G(m,k,e,f,u,c):
 out=[]
 def J(i,mm,kk,ee,ff,path,cap):
  K=(kk>>i)&1;ds=(0,1,2,3)if K else(2-2*u,3-2*u);fn=0
  for d in ds:
   j=N(i,d)
   if j>=0 and((ee|ff)>>j)&1:
    l=N(j,d)
    if l>=0 and not((mm|kk|ee|ff)>>l)&1:
     fn=1;ne=ee&~(1<<j);nf=ff&~(1<<j)
     if K:J(l,mm,kk^(1<<i)|(1<<l),ne,nf,path+(l,),cap|(1<<j))
     elif l>>2==7*u:out.append((path+(l,),cap|(1<<j)))
     else:J(l,mm^(1<<i)|(1<<l),kk,ne,nf,path+(l,),cap|(1<<j))
  if not fn and len(path)>1:out.append((path,cap))
 b=m|k
 while b:
  i=(b&-b).bit_length()-1;b&=b-1;J(i,m,k,e,f,(i,),0)
 if out or c:return out
 b=m|k
 while b:
  i=(b&-b).bit_length()-1;b&=b-1
  K=(k>>i)&1;ds=(0,1,2,3)if K else(2-2*u,3-2*u)
  for d in ds:
   j=N(i,d)
   if j>=0 and not((m|k|e|f)>>j)&1:out.append(((i,j),0))
 return out
def C(m,k,e,f,u):
 n=0;o=m|k|e|f;b=m|k
 while b:
  i=(b&-b).bit_length()-1;b&=b-1
  K=(k>>i)&1;ds=(0,1,2,3)if K else(2-2*u,3-2*u)
  for d in ds:
   j=N(i,d)
   if j>=0:
    if not(o>>j)&1:n+=1
    elif((e|f)>>j)&1:
     l=N(j,d)
     if l>=0 and not(o>>l)&1:n+=1
 return n
def V(m,k,e,f,u):
 s=100*(m.bit_count()-e.bit_count())+300*(k.bit_count()-f.bit_count())+4
 for mn,kg,up,sg in((m,k,u,1),(e,f,1-u,-1)):
  b=mn|kg
  while b:
   i=(b&-b).bit_length()-1;b&=b-1;r=i>>2
   if(mn>>i)&1:s+=sg*(6*(r if up else 7-r)+3*(r==7*(1-up)))
   if(CM>>i)&1:s+=sg*4
 s+=3*(C(m,k,e,f,u)-C(e,f,m,k,1-u))
 return s
def A(m,k,e,f,u,x):
 p,c=x;i=p[0];j=p[-1]
 if(k>>i)&1:nm,nk=m,k^(1<<i)|(1<<j)
 else:
  nm=m^(1<<i)
  if j>>2==7*u:nk=k|(1<<j)
  else:nm|=1<<j;nk=k
 return e&~c,f&~c,nm,nk,not u
def Q(m,k,e,f,u,a,b):
 global ND
 ND+=1
 if ND>BG:raise X
 s=V(m,k,e,f,u)
 if s>=b:return s
 if s>a:a=s
 for x in G(m,k,e,f,u,1):
  s=-Q(*A(m,k,e,f,u,x),-b,-a)
  if s>=b:return s
  if s>a:a=s
 return a
def S(m,k,e,f,u,d,a,b,p):
 global ND
 ND+=1
 if ND>BG:raise X
 ky=m|k<<32|e<<64|f<<96|u<<128
 te=T.get(ky);bm=None
 if te and te[0]>=d:
  bm=te[3]
  if te[1]==0 or te[1]==1 and te[2]>=b or te[1]==2 and te[2]<=a:return te[2]
 a0=a
 if d<=0:return Q(m,k,e,f,u,a,b)
 mv=G(m,k,e,f,u,0)
 if not mv:return-9999+p
 ol=[]
 for x in mv:
  q,c=x;v=1000000 if bm and x==bm else 16*(100*(c&e).bit_count()+300*(c&f).bit_count())
  if not v:
   mk=(q[0]<<5)|q[-1];v=9000 if mk==KL[p][0]else 8000 if mk==KL[p][1]else H.get(mk,0)
  ol.append((-v,x))
 ol.sort()
 best=-99999;bb=None
 for ii,(_,x) in enumerate(ol):
  q,c=x
  if ii==0:sc=-S(*A(m,k,e,f,u,x),d-1,-b,-a,p+1)
  else:
   rd=d-2 if ii>=3 and d>=3 and c==0 else d-1
   sc=-S(*A(m,k,e,f,u,x),rd,-a-1,-a,p+1)
   if a<sc<b:sc=-S(*A(m,k,e,f,u,x),d-1,-b,-a,p+1)
  if sc>best:best=sc;bb=x
  if sc>a:a=sc
  if a>=b:
   if c==0:
    mk=(q[0]<<5)|q[-1]
    if mk!=KL[p][0]:KL[p][1]=KL[p][0];KL[p][0]=mk
    H[mk]=H.get(mk,0)+d*d
   break
 T[ky]=(d,0 if a0<best<b else 1 if best>=b else 2,best,bb)
 return best
def R(pos,legal):
 s=pos.split();t=s[0];W=[0,0,0,0]
 for i,ch in enumerate(t):
  j="bBwW".find(ch);W[j]|=1<<i if j>=0 else 0
 m,k,e,f=W;u=s[1]=='b'
 if not u:m,k,e,f=e,f,m,k
 mv=[x for x in G(m,k,e,f,u,0)if"".join(map(SN,x[0]))in legal]
 if not mv:return legal.pop()
 global BG,ND
 BG=6000+900*(m.bit_count()+k.bit_count())
 best=mv[0];ND=0
 for d in range(1,13):
  try:
   bs=-9999;bb=None
   for ii,x in enumerate(mv):
    if ii==0:sc=-S(*A(m,k,e,f,u,x),d-1,-9999,9999,1)
    else:
     sc=-S(*A(m,k,e,f,u,x),d-1,-bs-1,-bs,1)
     if sc>bs:sc=-S(*A(m,k,e,f,u,x),d-1,-9999,9999,1)
    if sc>bs:bs=sc;bb=x
   best=bb;mv.sort(key=lambda x:x!=best)
  except X:break
 return"".join(map(SN,best[0]))
def main():
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":R(g["position"],set(g["legal_moves"]))})
if __name__=="__main__":main()
