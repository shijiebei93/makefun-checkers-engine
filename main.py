import json,os,sys
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL","")
F="abcdefgh"
R=(1,1,-1,-1);D=(-1,1,-1,1)
S=[-1]*128;J=[-1]*128
for q in range(32):
 for d in range(4):
  a=q//4+R[d];b=(q&3)*2+(q//4&1)+D[d]
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+b//2
  c=a+R[d];e=b+D[d]
  if 0<=c<8 and 0<=e<8:J[q*4+d]=c*4+e//2
A=(0,0,2,4,7,11,16,0);Q=[0]*32;P=[0]*32
for q in range(32):
 r=q//4;f=(q&3)*2+(r&1);m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 Q[q]=m;P[q]=3*(min(f,7-f)+min(r,7-r))-6
N=[30000];C=[0];T={};Z=[0]
def B(s):return 1<<s
def L(m):return(m&-m).bit_length()-1
def j(q,k,f,l,o,t,a,p,z):
 y=0
 for d in range(f,l+1):
  v=J[q*4+d]
  if v<0 or o>>v&1:continue
  w=S[q*4+d]
  if not t>>w&1:continue
  y=1;u=a|B(w)
  if not k and(v<4 if f>1 else v>27):
   z.append((p+(v,),u,1))
  else:j(v,k,f,l,o&~B(w),t&~B(w),u,p+(v,),z)
 if not y and a:z.append((p,a,0))
def g(b,w,G,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;f=0 if s==0 else 2;c=[]
 m=u
 while m:
  q=L(m);m&=m-1;k=G>>q&1
  j(q,k,0 if k else f,3 if k else f+1,o&~B(q),t,0,(q,),c)
 if c:
  d={}
  for x in c:
   e=(x[0][0],x[0][-1],x[1])
   if e not in d:d[e]=x
  return list(d.values())
 z=[]
 m=u
 while m:
  q=L(m);m&=m-1;k=G>>q&1
  for d in range(0 if k else f,4 if k else f+2):
   v=S[q*4+d]
   if v>=0 and not o>>v&1:z.append(((q,v),0,0 if k else v>27 if s==0 else v<4))
 return z
def a(b,w,G,s,v):
 p,c,r=v;f=p[0];t=p[-1];k=G>>f&1
 if s==0:
  w&=~c;b=b&~B(f)|B(t);G=G&~B(f)&~c|(B(t) if k or r else 0)
 else:
  b&=~c;w=w&~B(f)|B(t);G=G&~B(f)&~c|(B(t) if k or r else 0)
 return b,w,G
def e(b,w,G,s):
 m=0;p=0;v=b
 while v:
  q=L(v);v&=v-1
  if G>>q&1:m+=300;p+=P[q]
  else:m+=100;p+=Q[q]
 v=w
 while v:
  q=L(v);v&=v-1;x=31-q
  if G>>q&1:m-=300;p-=P[x]
  else:m-=100;p-=Q[x]
 n=bin(b).count("1")+bin(w).count("1")
 y=m+p+m*(24-n)//96
 return y if s==0 else-y
class X(Exception):pass
def s(b,w,G,i,d,A_,B_,p,q):
 C[0]+=1
 if C[0]>=N[0]:raise X
 if q>=40:return 0
 y=b|w<<32|G<<64|i<<96;v=T.get(y);V=None
 if v and v[0]>=d:
  c,F,V=v[1],v[2],v[3]
  if abs(c)<99800:
   if F==0:return c
   if F==1 and c>=B_:return c
   if F==2 and c<=A_:return c
 z=g(b,w,G,i)
 if not z:return-100000+p
 if d<=0:
  c=[x for x in z if x[1]]
  if not c:return e(b,w,G,i)
  z=c
 if V in z:z=[V]+[x for x in z if x!=V]
 elif z and z[0][1]:
  def K_(x):
   u=0;c=x[1]
   while c:
    i=L(c);c&=c-1;u+=300 if G>>i&1 else 100
   return-u-(200 if x[2] else 0)
  z=sorted(z,key=K_)
 h=-100001;H=None;A0=A_
 for v in z:
  b2,w2,k2=a(b,w,G,i,v)
  x=-s(b2,w2,k2,i^1,d-1,-B_,-A_,p+1,0 if v[1] else q+1)
  if x>h:h=x;H=v
  if x>A_:A_=x
  if A_>=B_:break
 T[y]=(d,h,2 if h<=A0 else 1 if h>=B_ else 0,H)
 return h
def r(b,w,G,u,q,l):
 z=g(b,w,G,u);Y={}
 for v in z:Y["".join(F[(x&3)*2+(x//4&1)]+str(x//4+1) for x in v[0])]=v
 O=[]
 for t in l:
  v=Y.get(t)
  O.append((t,v))
 if len(O)==1:return O[0][0]
 O.sort(key=lambda i:-bin(i[1][1]).count("1") if i[1] else 0)
 t=O[0][0];d=1;C[0]=0;N[0]=min(30000,max(3000,(550000-Z[0])//20))
 while 1:
  try:
   A_=-100001;S_=[]
   for t_,v in O:
    if v is None:S_.append((t_,-100000));continue
    b2,w2,k2=a(b,w,G,u,v)
    x=-s(b2,w2,k2,u^1,d-1,-100001,-A_,1,0 if v[1] else q+1)
    S_.append((t_,x))
    if x>A_:A_=x
   S_.sort(key=lambda i:-i[1]);t=S_[0][0]
   O=[(i,Y.get(i)) for i,_ in S_]
   if S_[0][1]>=99800:break
   d+=1
   if d>64:break
  except X:break
 Z[0]+=C[0]
 return t
def h(p,y):
 try:
  q=Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
  with urlopen(q) as z:return json.load(z)
 except Exception as z:sys.exit(str(z))
while 1:
 g_=h("/game",{})
 if g_["status"]=="done":break
 T={};Z[0]=0
 while g_["status"]=="your_move":
  o=g_["position"].split();b=w=G=0
  for i,c in enumerate(o[0]):
   if c=="b":b|=B(i)
   elif c=="B":b|=B(i);G|=B(i)
   elif c=="w":w|=B(i)
   elif c=="W":w|=B(i);G|=B(i)
  g_=h("/move",{"game":g_["game"],"move":r(b,w,G,0 if o[1]=="b" else 1,int(o[2]),g_["legal_moves"])})
