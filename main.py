import json,os,urllib.request
D=((-1,-1),(-1,1),(1,-1),(1,1))
def R(s):
 r=s//4;return r,(s%4)*2+r%2
def Q(r,c):
 if r<0 or r>7 or c<0 or c>7 or(r+c)%2:return -1
 return r*4+(c-r%2)//2
ST=[];JP=[]
for s in range(32):
 r,c=R(s);ST.append([Q(r+dr,c+dc)for dr,dc in D]);JP.append([Q(r+2*dr,c+2*dc)for dr,dc in D])
AB=(0,3,5,8,12,17,24,0);I=10**7;TT={};ND=[0];BUD=[8000]
def EV(b):
 s=0
 for q,p in enumerate(b):
  if p:
   g=1 if p<3 else -1;v=100 if p&1 else 300;r=q//4
   if q in(13,14,17,18):v+=3 if p&1 else 5
   if p&1:v+=AB[r if g>0 else 7-r]+(4 if q%4 in(1,2)else 0)+(7 if q in((1,2)if g>0 else(29,30))else 0)
   s+=g*v
 return s
def GC(b,sd):
 mv=[];kr=7 if sd==1 else 0
 for s in range(32):
  p=b[s]
  if p not in(sd,sd+1):continue
  stk=[(s,(s,),b)]
  while stk:
   cu,pa,bd=stk.pop();ex=0
   for d in(range(4)if p%2==0 else((2,3)if sd==1 else(0,1))):
    md=ST[cu][d];ln=JP[cu][d]
    if md<0 or ln<0:continue
    if bd[md]in(4-sd,5-sd)and bd[ln]==0:
     nb=bd[:];nb[cu]=0;nb[md]=0
     if p&1 and ln//4==kr:nb[ln]=p+1;mv.append(pa+(ln,))
     else:nb[ln]=p;stk.append((ln,pa+(ln,),nb))
     ex=1
   if not ex and len(pa)>1:mv.append(pa)
 return mv
def GQ(b,sd):
 mv=[]
 for s in range(32):
  p=b[s]
  if p not in(sd,sd+1):continue
  for d in(range(4)if p%2==0 else((2,3)if sd==1 else(0,1))):
   n=ST[s][d]
   if n>=0 and b[n]==0:mv.append((s,n))
 return mv
def GM(b,sd):
 c=GC(b,sd);return c if c else GQ(b,sd)
def MD(a,z):
 if abs(z//4-a//4)==2:
  ra,ca=R(a);rz,cz=R(z);return Q((ra+rz)//2,(ca+cz)//2)
 return -1
def AP(b,m,sd):
 nb=b[:];p=nb[m[0]];nb[m[0]]=0
 for a,z in zip(m,m[1:]):
  x=MD(a,z)
  if x>=0:nb[x]=0
 e=m[-1]
 if p&1 and e//4==(7 if sd==1 else 0):p+=1
 nb[e]=p;return nb
def CG(b,m):
 g=0
 for a,z in zip(m,m[1:]):
  x=MD(a,z)
  if x>=0:g+=300 if b[x]%2==0 else 100
 return g
def QS(b,sd,al,be,pl):
 ND[0]+=1
 if ND[0]>BUD[0]:raise TimeoutError
 cp=GC(b,sd)
 if not cp:
  if not GQ(b,sd):return -I+pl
  e=EV(b);return e if sd==1 else -e
 bs=-I
 for m in sorted(cp,key=lambda m:-CG(b,m)):
  sc=-QS(AP(b,m,sd),4-sd,-be,-al,pl+1)
  if sc>bs:bs=sc
  if bs>al:al=bs
  if al>=be:break
 return bs
def SE(b,sd,dp,al,be,pl):
 ND[0]+=1
 if ND[0]>BUD[0]:raise TimeoutError
 if dp==0:return QS(b,sd,al,be,pl),None
 k=(bytes(b),sd);en=TT.get(k);tm=None
 if en and en[0]>=dp:
  vl,fl,tm=en[1:]
  if fl==0:return vl,tm
  if fl==1 and vl>al:al=vl
  elif fl==2 and vl<be:be=vl
  if al>=be:return vl,tm
 mv=GM(b,sd)
 if not mv:return -I+pl,None
 if len(mv)>1:mv.sort(key=lambda m:-(CG(b,m)+(1000 if m==tm else 0)))
 bs=-I;bm=None;a0=al
 for m in mv:
  sc,_=SE(AP(b,m,sd),4-sd,dp-1,-be,-al,pl+1);sc=-sc
  if sc>bs:bs,bm=sc,m
  if bs>al:al=bs
  if al>=be:break
 TT[k]=(dp,bs,2 if bs<=a0 else(1 if bs>=be else 0),bm);return bs,bm
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 rq=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(rq))
def NM(s):
 return chr(97+(s%4)*2+(s//4)%2)+str(s//4+1)
def IX(t):
 r=int(t[1])-1;c=ord(t[0])-97;return r*4+(c-r%2)//2
def choose(g):
 f=g["position"].split();b=[{".":0,"b":1,"B":2,"w":3,"W":4}[ch]for ch in f[0]];sd=1 if f[1]=="b" else 3
 legal=g["legal_moves"]
 if len(legal)==1:return legal[0]
 ND[0]=0;BUD[0]=1600*sum(1 for p in b if p)+15000
 if len(TT)>400000:TT.clear()
 bm=None;dp=2
 try:
  while dp<=30:
   _,m=SE(b,sd,dp,-I,I,0)
   if m:bm=m
   dp+=1
 except TimeoutError:pass
 if bm:
  nm="".join(NM(s)for s in bm)
  if nm in legal:return nm
 bs=-I;bm=legal[0]
 for ms in legal:
  pa=tuple(IX(ms[i:i+2])for i in range(0,len(ms),2));e=EV(AP(b,pa,sd));sc=e if sd==1 else -e
  if sc>bs:bs,bm=sc,ms
 return bm
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":choose(g)})
