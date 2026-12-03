import json as j,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 N.append([((r+y)*4+(f+x-(r+y)%2)//2)if 0<=f+x<8 and 0<=r+y<8 else-1 for x,y in((1,1),(-1,1),(1,-1),(-1,-1))])
B=30000
C=[0];T={};K={};H={}
PM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
class A(Exception):pass
def D(p,s):return(0,1,2,3)if abs(p)==2 else((0,1)if s>0 else(2,3))
def V(b,s,q,p,pa,ca,o):
 for d in D(p,s):
  m=N[q][d]
  l=N[m][d]if m>=0 else-1
  if m<0 or l<0 or b[l] or b[m]*s>=0:continue
  c=b[m];b[m]=0;b[q]=0
  w=abs(p)==1 and l//4==7*(s>0)
  pa.append(l);ca.append(m)
  if w:o.append((tuple(pa),tuple(ca)))
  else:
   b[l]=p;n=len(o);V(b,s,l,p,pa,ca,o)
   if len(o)==n:o.append((tuple(pa),tuple(ca)))
   b[l]=0
  pa.pop();ca.pop();b[m]=c;b[q]=p
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:V(b,s,i,p,[i],[],o)
 if o:return o
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D(p,s):
    k=N[i][d]
    if k>=0 and not b[k]:m.append(((i,k),()))
 return m
def d(b,m):
 p,c=m;o=b[p[0]];v=[b[x] for x in c]
 for x in c:b[x]=0
 b[p[0]]=0;q=o
 if abs(q)==1 and p[-1]//4==7*(q>0):q*=2
 b[p[-1]]=q
 return o,v
def U(b,m,s):
 p,c=m;o,v=s;b[p[-1]]=0;b[p[0]]=o
 for x,y in zip(c,v):b[x]=y
def e(b):
 m=p=n=0
 for i,x in enumerate(b):
  if x:
   n+=1
   if x==1:m+=100;p+=PM[i]
   elif x==-1:m-=100;p-=PM[31-i]
   elif x==2:m+=130;p+=PK[i]
   else:m-=130;p-=PK[i]
 return m+p+int(m*(24-n)/96)
def Q(b,s,a,z,y,n):
 C[0]+=1
 if C[0]>B:raise A
 if n>=40:return 0
 o=[]
 for i,p in enumerate(b):
  if p*s>0:V(b,s,i,p,[i],[],o)
 if o:
  for m in o:
   t=d(b,m);v=-Q(b,-s,-z,-a,y+1,0);U(b,m,t)
   if v>=z:return z
   if v>a:a=v
  return a
 for i,p in enumerate(b):
  if p*s>0:
   for j in D(p,s):
    k=N[i][j]
    if k>=0 and not b[k]:break
   else:continue
   break
 else:return-(100000-y)
 v=e(b)*s
 return a if a>v else v
def S(b,s,dd,a,z,y,n):
 C[0]+=1
 if C[0]>B:raise A
 if n>=40:return 0
 if dd<=0:return Q(b,s,a,z,y,n)
 k=(tuple(b),s,n);t=T.get(k);g=t[3]if t else 0
 if t and t[0]>=dd:
  _,w,v,_=t
  if v>90000:v-=y
  elif v<-90000:v+=y
  if w==0:return v
  if w==1 and v>a:a=v
  if w==2 and v<z:z=v
  if a>=z:return v
 m=G(b,s)
 if not m:return-(100000-y)
 if g and g in m:m.remove(g);m.insert(0,g)
 else:m.sort(key=lambda x:(0,-sum(100 if abs(b[q])==1 else 130 for q in x[1]),0)if x[1] else(1,0,-H.get(x[0],0)))
 for q in K.get(y,()):
  if q in m:m.remove(q);m.insert(1 if g else 0,q)
 a0,z0=a,z;w=-9**9;bm=m[0]
 for x in m:
  t=d(b,x);v=-S(b,-s,dd-1,-z,-a,y+1,0 if x[1] else n+1);U(b,x,t)
  if v>w:w=v;bm=x
  if v>a:a=v
  if a>=z:
   if not x[1]:
    kk=K.setdefault(y,[])
    if x not in kk:kk.insert(0,x);del kk[2:]
    H[x[0]]=H.get(x[0],0)+dd*dd
   break
 fl=2 if w<=a0 else(1 if w>=z0 else 0)
 v=w
 if v>90000:v+=y
 elif v<-90000:v-=y
 T[k]=(dd,fl,v,bm)
 return w
def P(o):
 t,s,n=o.split();b=[0]*32
 for i,ch in enumerate(t):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b,1 if s=="b" else-1,int(n)
def W(m):
 o=[]
 for k in range(0,len(m),2):
  x="abcdefgh".index(m[k]);r=int(m[k+1])-1;o.append(r*4+(x-r%2)//2)
 return tuple(o)
def Y(o,l):
 if len(l)==1:return l[0]
 b,s,n=P(o);L=[W(x) for x in l];I=[]
 for p in L:
  c=[]
  for a,z in zip(p,p[1:]):
   for j in range(4):
    m=N[a][j]
    if m>=0 and N[m][j]==z:c.append(m)
  I.append((p,tuple(c)))
 C[0]=0;T.clear();r=l[0]
 for dd in range(2,19):
  try:
   cb=0;cs=-9**9;a=-9**9
   for m,x in zip(I,l):
    t=d(b,m);v=-S(b,-s,dd-1,-9**9,-a,1,0 if m[1] else n+1);U(b,m,t)
    if v>cs:cs=v;cb=x
    if v>a:a=v
   if cb:
    r=cb;j=l.index(cb);l.insert(0,l.pop(j));I.insert(0,I.pop(j))
  except A:break
  if C[0]>B:break
 return r
def O(p,y):
 q=u.Request(E+p,data=j.dumps(y).encode())
 try:
  with u.urlopen(q)as r:return j.load(r)
 except:sys.exit(1)
if __name__=="__main__":
 while 1:
  g=O("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=O("/move",{"game":g["game"],"move":Y(g["position"],g["legal_moves"])})
