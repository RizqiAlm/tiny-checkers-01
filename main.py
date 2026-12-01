import json as j,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
MT=10**5;ND=8000
S=[-1]*128
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
DR=((0,1),(2,3),(0,1,2,3))
T={};N=0;L=0;AB=0;K=[[-1,-1] for _ in range(64)];H=[[0]*1024,[0]*1024]
def gen(b,w,k,s):
 us,th=(b,w)[::1-2*s];oc=b|w;out=[];q=[]
 m=us
 while m:
  bit=m&-m;sq=bit.bit_length()-1;m^=bit;kg=(k>>sq)&1;dr=DR[2*kg or s]
  for d in dr:
   md=S[sq*4+d]
   if md>=0 and(th>>md)&1:
    ld=S[md*4+d]
    if ld>=0 and not(oc>>ld)&1:
     jp(sq,sq,kg,dr,oc^bit,th,0,out,s,(sq,));break
  else:
   for d in dr:
    to=S[sq*4+d]
    if to>=0 and not(oc>>to)&1:
     q.append((sq|(to<<5)|((not kg)and(to>>2)==7-7*s)<<10,(sq,to)))
 return out if out else q
def jp(st,sq,kg,dr,oc,th,cp,out,s,p):
 an=False
 for d in dr:
  md=S[sq*4+d]
  if md<0 or not(th>>md)&1:continue
  ld=S[md*4+d]
  if ld<0 or(oc>>ld)&1:continue
  an=True;mb=1<<md
  if(not kg)and(ld>>2)==7-7*s:
   out.append((st|(ld<<5)|(1<<10)|((cp|mb)<<11),p+(ld,)))
  else:jp(st,ld,kg,dr,oc^mb,th^mb,cp|mb,out,s,p+(ld,))
 if not an and cp:out.append((st|(sq<<5)|(cp<<11),p))
def ev(b,w,k,s):
 mt=ps=0
 for m,sg in((b,1),(w,-1)):
  while m:
   bit=m&-m;sq=bit.bit_length()-1;m^=bit
   if(k>>sq)&1:mt+=130*sg
   else:mt+=100*sg;ps+=P[sq if sg>0 else 31-sq]*sg
 v=mt+ps+mt*(24-(b|w).bit_count())//64
 return v if s==0 else -v
def mk(st,mv):
 b,w,k,s,q,p=st;frm,to=mv&31,(mv>>5)&31;cr,cp=(mv>>10)&1,mv>>11
 un=(b,w,k,s,q,p);b&=~cp;w&=~cp;k&=~cp;f=1<<frm|1<<to
 b^=f*(1-s);w^=f*s
 if(k>>frm)&1:k^=f
 elif cr:k|=1<<to
 st[:]=b,w,k,s^1,(0 if cp else q+1),p+1
 return un
def sr(st,dp,al,be,pl):
 global N,AB;N+=1
 if L and N>=L:AB=1;return 0
 b,w,k,s,q,gp=st
 if q>=40:return 0
 mv=gen(b,w,k,s)
 if not mv:return -MT+pl
 if dp<=0 and not(mv[0][0]>>11):return ev(b,w,k,s)
 if dp<0:dp=0
 key=(b,w,k,s,q);sl=T.get(key);tt=-1
 if sl:
  v,d,fl,m2=sl;tt=m2
  if d>=dp and(fl==1 or(fl==2 and v>=be)or(fl==3 and v<=al)):return v
 od(mv,tt,pl,st)
 best=-MT-1;bm=mv[0][0];a0=al
 for i,(m2,_) in enumerate(mv):
  un=mk(st,m2);qt=not(m2>>11 or(m2>>10)&1)
  if i==0:v=-sr(st,dp-1,-be,-al,pl+1)
  else:
   rd=qt*(dp>2)*(i>2)
   v=-sr(st,dp-1-rd,-al-1,-al,pl+1)
   if v>al:v=-sr(st,dp-1,-be,-al,pl+1)
  st[:]=un
  if AB:return 0
  if v>best:best,bm=v,m2
  if v>al:al=v
  if al>=be:
   if qt:
    kk=K[pl]
    if kk[0]!=m2:kk[1]=kk[0];kk[0]=m2
    H[s][(m2&31)<<5|(m2>>5)&31]+=dp*dp+1
   break
 fl=3 if best<=a0 else 2 if best>=be else 1
 T[key]=(best,dp,fl,bm);return best
def od(mv,tt,pl,st):
 sc=[];kk=K[pl];hs=H[st[3]];kg=st[2]
 for m2,p in mv:
  if m2==tt:v=1<<30
  elif m2>>11:
   cp=m2>>11;v=(1<<29)+cp.bit_count()*100+(cp&kg).bit_count()*200
  elif(m2>>10)&1:v=1<<28
  elif m2==kk[0]:v=(1<<27)+1
  elif m2==kk[1]:v=1<<27
  else:v=hs[(m2&31)<<5|(m2>>5)&31]
  sc.append((-v,m2,p))
 sc.sort();mv[:]=[x[1:] for x in sc]
def rt(st,nd):
 global N,L,AB
 mv=gen(st[0],st[1],st[2],st[3])
 if len(mv)==1:return mv[0]
 o=list(mv);best=mv[0]
 for d in range(1,33):
  N=0;L=nd*(d>1);AB=0;al=-MT-1;sc=[]
  for m2,p in o:
   un=mk(st,m2);v=-sr(st,d-1,-MT-1,-al,1)
   st[:]=un
   if AB:break
   sc.append((v,(m2,p)))
   if v>al:al=v
  if AB:break
  sc.sort(key=lambda t:-t[0]);o=[x[1] for x in sc];best=o[0]
  if sc[0][0]>=MT-128:break
 return best
def post(p,body):
 r=u.Request(U+p,data=j.dumps(body).encode())
 with u.urlopen(r) as x:return j.load(x)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f,sd,qd=g["position"].split();b=w=k=0
  for sq,ch in enumerate(f):
   if ch in"bB":b|=1<<sq
   elif ch in"wW":w|=1<<sq
   if ch.isupper():k|=1<<sq
  st=[b,w,k,sd!="b",int(qd),g["plies"]];mv,p=rt(st,ND)
  g=post("/move",{"game":g["game"],"move":"".join("abcdefgh"[(x&3)*2+(x>>2&1)]+str(x//4+1) for x in p)})
