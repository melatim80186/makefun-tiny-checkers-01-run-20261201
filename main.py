import os,json,urllib.request as u
D=0xAA55AA55AA55AA55
R=[255<<(8*i) for i in range(8)]
FB=R[5]|R[6]|R[7];MD=R[3]|R[4];FW=R[0]|R[1]|R[2]
FE=0xFEFEFEFEFEFEFEFE;HF=0x7F7F7F7F7F7F7F7F;DR=((7,FE),(9,HF),(-7,HF),(-9,FE))
def M(p):return "".join("abcdefgh"[x%8]+str(x//8+1)for x in p)
def G(s):
 a=[0,0,0,0]
 for i,c in enumerate(s[:32]):
  if c!=".":
   r,k=divmod(i,4)
   a["bBwW".index(c)]|=1<<(r*8+2*k+(r&1))
 return *a,s[33]=="b"
def J(p,e,m,b,k,pa,ca,ou):
 f=0
 for sh,ms in DR:
  if not k and ((sh>0)!=b):continue
  h=(((p&ms)<<sh if sh>0 else (p&ms)>>-sh)&e)
  while h:
   x=h&-h;h^=x
   ln=(((x&ms)<<sh if sh>0 else (x&ms)>>-sh)&m)
   if not ln:continue
   z=ln.bit_length()-1
   if not k and (1<<z)&(R[7] if b else R[0]):ou.append((pa+[z],ca|x,True));f=1
   else:J(1<<z,e^x,(m|p|x)^(1<<z),b,k,pa+[z],ca|x,ou);f=1
 if not f and ca:ou.append((pa,ca,False))
def K(bm,bk,wm,wk,b):
 me,ki,en=(bm,bk,wm|wk) if b else (wm,wk,bm|bk)
 em=D&~(bm|bk|wm|wk);ou=[];p=me|ki
 while p:
  x=p&-p;p^=x;J(x,en,em,b,bool(x&ki),[x.bit_length()-1],0,ou)
 return ou
def W(bm,bk,wm,wk,b):
 me,ki=(bm,bk) if b else (wm,wk)
 em=D&~(bm|bk|wm|wk);ou=[]
 for ps,dirs,man in ((me,DR[:2] if b else DR[2:],1),(ki,DR,0)):
  for sh,ms in dirs:
   db=((ps&ms)<<sh if sh>0 else (ps&ms)>>-sh)&em
   while db:
    x=db&-db;db^=x
    z=x.bit_length()-1
    ou.append(((z-sh,z),0,bool(x&(R[7] if b else R[0])) if man else False))
 return ou
def V(bm,bk,wm,wk,b):
 c=K(bm,bk,wm,wk,b);return c or W(bm,bk,wm,wk,b)
def Y(bm,bk,wm,wk,b,mv):
 pa,ca,pr=mv
 f,t=pa[0],pa[-1];fb=1<<f;tb=1<<t
 if b:m,k,e1,e2=bm,bk,wm,wk
 else:m,k,e1,e2=wm,wk,bm,bk
 if fb&m:
  m^=fb
  if pr:k|=tb
  else:m|=tb
 else:k^=fb;k|=tb
 e1&=~ca;e2&=~ca
 return (m,k,e1,e2) if b else (e1,e2,m,k)
def E(bm,bk,wm,wk,b):
 n=lambda x:x.bit_count()
 s=100*(n(bm)-n(wm))+300*(n(bk)-n(wk))
 s+=20*(n(bm&FB)-n(wm&FW))+8*(n(bm&MD)-n(wm&MD))+8*(n(bm&R[0])-n(wm&R[7]))+(12*b-6)
 return s*(2*b-1)
I=1000000
T={};C=[0];B=[0]
def O(mv,tm,b):
 return sorted(mv,key=lambda m:-(m[1].bit_count()*1000+(100000 if m==tm else 0)))
def Q(bm,bk,wm,wk,b,a,be,pl):
 C[0]+=1
 if C[0]>B[0]:return E(bm,bk,wm,wk,b)
 st=E(bm,bk,wm,wk,b)
 if st>=be:return be
 a=max(a,st)
 cp=K(bm,bk,wm,wk,b)
 for mv in sorted(cp,key=lambda m:-m[1].bit_count()):
  nb=Y(bm,bk,wm,wk,b,mv)
  sc=-Q(*nb,not b,-be,-a,pl+1)
  if sc>=be:return be
  a=max(a,sc)
 return a
def S(bm,bk,wm,wk,b,d,a,be,pl):
 C[0]+=1
 if C[0]>B[0]:return E(bm,bk,wm,wk,b)
 if d<=0:return Q(bm,bk,wm,wk,b,a,be,pl)
 k=(bm,bk,wm,wk,b);e=T.get(k);tm=e[3] if e else None
 if e and e[1]>=d and (e[2]==0 or (e[2]==1 and e[0]>=be) or (e[2]==2 and e[0]<=a)):return e[0]
 mv=V(bm,bk,wm,wk,b)
 if not mv:return -I+pl
 mv=O(mv,tm,b);a0=a;bs=-I;al=a;bt=mv[0]
 for i,m in enumerate(mv):
  nb=Y(bm,bk,wm,wk,b,m)
  rd=d-2 if i>=4 and d>=3 and not m[1] else d-1
  sc=-S(*nb,not b,rd,-al-1,-al,pl+1) if i else -S(*nb,not b,d-1,-be,-al,pl+1)
  if i and sc>al and sc<be:sc=-S(*nb,not b,d-1,-be,-al,pl+1)
  if sc>bs:bs=sc;bt=m
  if sc>al:al=sc
  if al>=be:break
 if len(T)>2e5:T.clear()
 T[k]=(bs,d,2 if bs<=a0 else 1 if bs>=be else 0,bt)
 return bs
def Z(bm,bk,wm,wk,b,bu):
 B[0]=bu;C[0]=0
 mv=V(bm,bk,wm,wk,b)
 if not mv:return None
 mv=O(mv,None,b);best=mv[0]
 for d in range(1,41):
  cb=None;al=-I
  for m in mv:
   nb=Y(bm,bk,wm,wk,b,m)
   sc=-S(*nb,not b,d-1,-I,-al,1)
   if sc>al:al=sc;cb=m
  if C[0]>=bu:break
  if cb:best=cb;mv.remove(best);mv.insert(0,best)
 return best
def P_(l,o):
 q=u.Request(l,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(q) as r:return json.loads(r.read())
def main():
 b=os.environ["MAKEFUN_ENV_URL"]
 while 1:
  try:g=P_(b+"/game",{})
  except:return
  if g.get("status")=="done":return
  while 1:
   bm,bk,wm,wk,bl=G(g.get("position") or g.get("state") or "")
   mv=Z(bm,bk,wm,wk,bl,6000+900*(bm|bk|wm|wk).bit_count())
   if mv is None:
    try:P_(b+"/resign",{"game":g["game"]})
    except:pass
    break
   try:r=P_(b+"/move",{"game":g["game"],"move":M(mv[0])})
   except:break
   if r.get("status")=="done" or ("position" not in r and "state" not in r):break
   g=r
main()
