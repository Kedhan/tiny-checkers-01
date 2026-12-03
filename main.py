import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
S=[];J=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+r%2;S.append([]);J.append([])
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b;S[-1].append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x=r+2*a;y=f+2*b;J[-1].append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
D={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
N=[0];B=8000;T={};K={};H={}
class X(Exception):pass
def Jm(b,s,h):
 o=[]
 for d in D[b[s]]:
  m=S[s][d];t=J[s][d]
  if m>=0 and t>=0 and not b[t] and b[m] and(b[m]>0)!=(b[s]>0):
   p=b[s];n=b[:];n[s]=0;n[m]=0;n[t]=p
   if(p==1 and t>27)or(p==-1 and t<4):n[t]=p*2;o.append(h+(t,))
   else:
    r=Jm(n,t,h+(t,));o+=r or[h+(t,)]
 return o
def G(b,c):
 o=[]
 for s in range(32):
  p=b[s]
  if p and(p>0)==(c==0):o+=Jm(b,s,(s,))
 if o:return o
 for s in range(32):
  p=b[s]
  if p and(p>0)==(c==0):
   for d in D[p]:
    t=S[s][d]
    if t>=0 and not b[t]:o.append((s,t))
 return o
def ap(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,t in zip(m,m[1:]):
  if abs(t-a)>6:n[(a+t)//2+((a>>2)&1)]=0
 n[m[-1]]=p*2 if(p==1 and m[-1]>27)or(p==-1 and m[-1]<4)else p
 return n
def E(b,c):
 s=0;mb=0
 for i,p in enumerate(b):
  if p:
   v=100 if p*p==1 else 200
   if p*p==1:
    r=i>>2;v+=6*(r if p>0 else 7-r)+(5 if i in(13,14,17,18)else 0)+(10 if(r==0 and p>0)or(r==7 and p<0)else 0)
   else:
    r=i>>2;v+=4 if 2<r<5 else 0
   s+=v if p>0 else-v
   for d in D[p]:
    t=S[i][d]
    if t>=0 and not b[t]:mb+=1 if p>0 else-1
 s+=s//8+3*mb
 return s if c==0 else-s
def Q(b,c,a,e,n,l):
 if n>=40:return 0
 ms=G(b,c)
 if not ms:return-10000
 if l>=400:return 0
 v=E(b,c)
 if v>=e:return e
 if v>a:a=v
 for m in sorted([m for m in ms if len(m)>2 or abs(m[1]-m[0])>6],key=lambda m:-len(m)):
  N[0]+=1
  if N[0]>B:raise X
  v=-Q(ap(b,m),1-c,-e,-a,0,l+1)
  if v>=e:return e
  if v>a:a=v
 return a
def R(b,c,d,a,e,n,l):
 if n>=40:return 0
 ms=G(b,c)
 if not ms:return-10000-d
 if l>=400:return 0
 if d<=0:return Q(b,c,a,e,n,l)
 N[0]+=1
 if N[0]>B:raise X
 k=(tuple(b),c);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=e:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
 ao=a;bm=t[3] if t else None
 kl=K.get(l,())
 ms.sort(key=lambda m:(0 if m==bm else 1,0 if len(m)>2 or abs(m[1]-m[0])>6 else 1,-len(m),0 if m in kl else 1,-H.get(m,0)))
 v=-10**9
 for m in ms:
  z=0 if len(m)>2 or abs(m[1]-m[0])>6 else n+1
  s=-R(ap(b,m),1-c,d-1,-e,-a,z,l+1)
  if s>v:v=s;bm=m
  if v>a:a=v
  if a>=e:
   if len(m)==2 and abs(m[1]-m[0])<=6:K[l]=((m,)+K.get(l,())[:1]);H[m]=H.get(m,0)+d*d
   break
 T[k]=(d,v,2 if v<=ao else 1 if v>=e else 0,bm)
 return v
def P(m):return tuple((int(m[i+1])-1)*4+((ord(m[i])-97)>>1) for i in range(0,len(m),2))
def W(m):return"".join("abcdefgh"[(s&3)*2+(s>>2)%2]+str(s//4+1) for s in m)
def CH(b,c,lg,n,l):
 if len(lg)==1:return lg[0]
 ms=[P(m) for m in lg]
 ms.sort(key=lambda m:(0 if len(m)>2 or abs(m[1]-m[0])>6 else 1,-len(m)))
 N[0]=0;best=ms[0]
 for d in range(1,13):
  try:
   v=-10**9;bt=ms[0]
   for m in ms:
    z=0 if len(m)>2 or abs(m[1]-m[0])>6 else n+1
    s=-R(ap(b,m),1-c,d-1,-10**9,10**9,z,l+1)
    if s>v:v=s;bt=m
   best=bt
  except X:break
 return W(best)
def post(p,y):
 try:
  q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
  with u.urlopen(q) as x:return json.load(x)
 except Exception:return{"error":1}
def main():
 while True:
  g=post("/game",{})
  if not g or g.get("status")=="done":break
  T.clear();K.clear();H.clear()
  while g.get("status")=="your_move":
   z=g["position"].split();b=[0]*32
   for i,ch in enumerate(z[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
   c=0 if z[1]=="b" else 1
   mv=CH(b,c,g["legal_moves"],int(z[2]),g["plies"])
   h=post("/move",{"game":g["game"],"move":mv})
   if not h or"error"in h:
    h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
    if not h or"error"in h:sys.exit(2)
   g=h
  print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
if __name__=="__main__":main()
