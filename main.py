import os,json,urllib.request as u
NB=[]
for i in range(32):
 r=i>>2;p=r&1
 NB.append([j if j<32 and j>>2==r+1 else-1 for j in(i+3+p,i+4+p)]+[j if j>=0 and j>>2==r-1 else-1 for j in(i-5+p,i-4+p)])
A1=(0xFFFF0000,0xFFFF);A2=(0xFF000000,0xFF);CE=0x66000
def nm(i):return"acegbdfh"[i%8]+str(i//4+1)
def ev(a,b,c,d,q):
 v=100*(a.bit_count()-c.bit_count())+300*(b.bit_count()-d.bit_count())
 v+=6*((a&A1[q]).bit_count()-(c&A1[q^1]).bit_count())+12*((a&A2[q]).bit_count()-(c&A2[q^1]).bit_count())
 v+=4*(((a|b)&CE).bit_count()-((c|d)&CE).bit_count())+4
 return v
def J(a,b,c,d,q,k,s,cap,ph,out,o):
 f=0
 for e in((0,1,2,3)if k else((0,1)if q==0 else(2,3))):
  j=NB[s][e]
  if j>=0 and(c|d)>>j&1:
   l=NB[j][e]
   if l>=0 and not(a|b|c|d)>>l&1:
    f=1;nc=cap|1<<j;nc2=c&~(1<<j);nd=d&~(1<<j)
    if k:na=a;nb=(b&~(1<<s))|1<<l
    elif(l>>2)==7-7*q:out.append((o,l,nc,ph+(l,)));continue
    else:na=(a&~(1<<s))|1<<l;nb=b
    J(na,nb,nc2,nd,q,k,l,nc,ph+(l,),out,o)
 if not f and cap:out.append((o,s,cap,ph))
def G(a,b,c,d,q,w=0):
 o=[];s=[];occ=a|b|c|d
 for x,k in((a,0),(b,1)):
  y=x
  while y:
   i=y.bit_length()-1;y^=1<<i
   J(a,b,c,d,q,k,i,0,(i,),o,i)
   if not o and not w:
    for e in((0,1,2,3)if k else((0,1)if q==0 else(2,3))):
     j=NB[i][e]
     if j>=0 and not occ>>j&1:s.append((i,j,0,(i,j)))
 return o if o else s
def AP(a,b,c,d,q,f,t,cap):
 c&=~cap;d&=~cap;m=1<<f;n=1<<t
 if a&m:
  a&=~m
  if(t>>2)==7-7*q:b|=n
  else:a|=n
 else:b&=~m;b|=n
 return a,b,c,d
class T(Exception):pass
TT={};K=[[0,0]for _ in range(128)];N=[0];BG=[0]
def S(a,b,c,d,q,e,f,g,h,cn):
 N[0]+=1
 if N[0]>BG[0]:raise T
 if e<=0:
  v=ev(a,b,c,d,q)
  if v>=g:return g
  if v>f:f=v
  mv=G(a,b,c,d,q,1)
  if not mv:return f
  for f2,t2,cp2,ph in mv:
   u1,u2,u3,u4=AP(a,b,c,d,q,f2,t2,cp2)
   sc=-S(u3,u4,u1,u2,q^1,0,-g,-f,h+1,1)
   if sc>f:f=sc
   if f>=g:break
  return f
 y=a|b<<32|c<<64|d<<96|q<<128;t=TT.get(y)
 if t and t[1]>=e:
  if t[2]==0:return t[0]
  if t[2]==1 and t[0]>=g:return t[0]
  if t[2]==2 and t[0]<=f:return t[0]
 mv=G(a,b,c,d,q)
 if not mv:return-99999+h
 cp=mv[0][2]!=0
 v=ev(a,b,c,d,q)
 if cn and e>=3 and not cp and v>=g+80:
  if-S(c,d,a,b,q^1,e-3,-g,-g+1,h+1,0)>=g:return g
 om=t[3]if t else 0
 mv.sort(key=lambda m:((x:=m[0]|m[1]<<5|m[2]<<10)==om)*1000000+m[2].bit_count()*1000+(x==K[h][0])*9000,reverse=True)
 ao=f;bs=-1000000;bm=0
 for ix,(f2,t2,cp2,ph) in enumerate(mv):
  u1,u2,u3,u4=AP(a,b,c,d,q,f2,t2,cp2)
  if ix==0:sc=-S(u3,u4,u1,u2,q^1,e-1,-g,-f,h+1,1)
  else:
   rd=e-1-(ix>2 and e>2 and cp2==0)
   sc=-S(u3,u4,u1,u2,q^1,rd,-f-1,-f,h+1,1)
   if sc>f:
    sc=-S(u3,u4,u1,u2,q^1,e-1,-f-1,-f,h+1,1)
    if sc>f:sc=-S(u3,u4,u1,u2,q^1,e-1,-g,-f,h+1,1)
  if sc>bs:bs=sc;bm=f2|t2<<5|cp2<<10
  if sc>f:f=sc
  if f>=g:
   if cp2==0 and K[h][0]!=bm:K[h][1]=K[h][0];K[h][0]=bm
   break
 if not t or e>=t[1]:TT[y]=(bs,e,(bs<=ao)*2+(bs>=g),bm)
 return bs
def CH(st):
 p=st["position"].split(" ");q=p[1]=="w"
 BD=[0,0,0,0]
 for i,ch in enumerate(p[0]):
  k="bBwW".find(ch)
  if k>=0:BD[k]|=1<<i
 om,ok,em,ek=BD if not q else BD[2:]+BD[:2]
 mv=G(om,ok,em,ek,q)
 md={"".join(map(nm,m[3])):m for m in mv}
 lm=st.get("legal_moves")or list(md)
 if len(lm)==1:return lm[0]
 rm=[md[m]for m in lm if m in md]
 if not rm:return lm[0]
 BG[0]=7000+1000*(om|ok|em|ek).bit_count()
 TT.clear();N[0]=0
 best=lm[0]
 try:
  for e in range(1,64):
   nb=rm[0];lo=-1000000
   for ix,(f2,t2,cp2,ph) in enumerate(rm):
    u1,u2,u3,u4=AP(om,ok,em,ek,q,f2,t2,cp2)
    if ix==0:sc=-S(u3,u4,u1,u2,q^1,e-1,-1000000,-lo,1,1)
    else:
     sc=-S(u3,u4,u1,u2,q^1,e-1,-lo-1,-lo,1,1)
     if sc>lo:sc=-S(u3,u4,u1,u2,q^1,e-1,-1000000,-lo,1,1)
    if sc>lo:lo=sc;nb=(f2,t2,cp2,ph)
   best="".join(map(nm,nb[3]));rm.remove(nb);rm.insert(0,nb)
 except Exception:pass
 return best
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(r)as z:return json.load(z)
if __name__=="__main__":
 while 1:
  st=P("/game",{})
  if st["status"]=="done":break
  while st["status"]=="your_move":
   st=P("/move",{"game":st["game"],"move":CH(st)})
