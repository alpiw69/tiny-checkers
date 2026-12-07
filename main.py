import json,os,sys,urllib.request as u
R=(1,1,-1,-1);C=(-1,1,-1,1);B=[];W=[];Y=[];V=(0,1,3,5,8,12,17,0)
def p(r,f):
 return V[r]+(4 if 2<=r<=5 and 2<=f<=5 else 0)+(6 if r==0 and f in(2,6) else 3 if r==0 and f==4 else 0)
def t(q,d):
 r,f=q>>2,(q&3)*2+(q>>2&1);a,b=r+R[d],f+C[d]
 return a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1
S=[t(q,d)for q in range(32)for d in range(4)]
J=[t(x,i%4)if x>=0 else-1 for i,x in enumerate(S)]
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 B.append(p(r,f));Y.append(3*(min(f,7-f)+min(r,7-r))-6)
W=B[::-1]
M=100000;N=0;Z=20000;A=0;T={};VL=(100,250,-100,-250);DS=((0,1),(2,3),(0,1,2,3))
def E(b,s):
 v=0;t=0;n=0;x=0;y=0
 for q in range(32):
  z=b[q]
  if z:
   n+=1;k=z%2==0;w=DS[2 if k else z>2];o=0
   for d in w:
    g=S[q*4+d]
    if g>=0 and b[g]==0:o=1;break
   v+=VL[z-1]+(B[q] if z==1 else Y[q] if z==2 else -W[q] if z==3 else -Y[q]);t+=VL[z-1];x+=o*(z<3);y+=o*(z>2)
 v+=5*(x-y)+t*(24-n)//96
 return(v if s==0 else -v)+4
def F(b,q,z,pa,ca,o,s):
 k=z%2==0;w=DS[2 if k else s];a=0
 for d in w:
  l=J[q*4+d];g=S[q*4+d]
  if l<0 or b[l]:continue
  m=b[g]
  if not m or(m-1)//2==s:continue
  a=1;b[g]=0
  if not k and(l>=28 if s==0 else l<4):o.append((pa+(l,),ca+(g,),1))
  else:F(b,l,z,pa+(l,),ca+(g,),o,s)
  b[g]=m
 if not a and ca:o.append((pa,ca,0))
def G(b,s):
 c=[];t=[]
 for q in range(32):
  z=b[q]
  if not z or(z-1)//2!=s:continue
  k=z%2==0;w=DS[2 if k else s];h=0
  for d in w:
   g=S[q*4+d]
   if g<0:continue
   m=b[g]
   if m==0:t.append(((q,g),(),(not k) and(g>=28 if s==0 else g<4)))
   elif(m-1)//2!=s:
    l=J[q*4+d]
    if l>=0 and b[l]==0:h=1;break
  if h:c.append(q)
 if not c:return t
 o=[]
 for q in c:
  z=b[q];b[q]=0;F(b,q,z,(q,),(),o,s);b[q]=z
 return o
def K(b,z):
 pa,cp,cr=z;fr,to=pa[0],pa[-1];pc=b[fr];ta=[]
 for x in cp:ta.append(b[x]);b[x]=0
 b[fr]=0;b[to]=(2 if pc==1 else 4)if cr else pc
 return fr,to,pc,ta
def U(b,z,fr,to,pc,ta):
 b[to]=0;b[fr]=pc
 for x,t in zip(z[1],ta):b[x]=t
def H(b,s,d,a,e,f,q):
 global N,A
 if A:return 0
 if q>=40:return 0
 N+=1
 if N>Z:A=1;return 0
 y=(bytes(b),s,q);n=T.get(y);v=None
 if n:
  v=n[3]
  if n[0]>=d and(n[1]==0 or(n[2]>=e if n[1]==1 else n[2]<=a)):return n[2]
 m=G(b,s)
 if not m:return -M+f
 if d<=0 and not m[0][1]:return E(b,s)
 def o(z):
  pa,cp,_=z;r=0
  if v and pa[0]==v[0] and pa[-1]==v[1]:r+=100000
  if cp:r+=1000*len(cp)
  return -r
 m.sort(key=o);a0=a;be=-M-1;bm=None
 for i,z in enumerate(m):
  fr,to,pc,ta=K(b,z);q2=0 if z[1] else q+1
  if i==0:r=-H(b,1-s,d-1,-e,-a,f+1,q2)
  else:
   r=-H(b,1-s,d-1,-a-1,-a,f+1,q2)
   if a<r<e:r=-H(b,1-s,d-1,-e,-a,f+1,q2)
  U(b,z,fr,to,pc,ta)
  if A:return 0
  if r>be:be=r;bm=z
  if r>a:a=r
  if a>=e:break
 if len(T)<500000:T[y]=(d,(be<=a0)*2+(be>=e),be,(bm[0][0],bm[0][-1])if bm else None)
 return be
def I(b,s,m,q):
 global N,A
 if len(m)==1:return 0
 N=0;A=0;o=[*range(len(m))];r=[0]*len(m);be=0;d=1
 while not A and d<64:
  a=-M-1;dn=1
  for i in o:
   z=m[i];fr,to,pc,ta=K(b,z);q2=0 if z[1] else q+1
   sc=-H(b,1-s,d-1,-M-1,-a,1,q2)
   U(b,z,fr,to,pc,ta)
   if A:dn=0;break
   r[i]=sc
   if sc>a:a=sc
  if dn:
   o.sort(key=lambda i:-r[i]);be=o[0]
   if r[be]>=M-200:break
  d+=1
 return be
def P(t):
 z=t.split();return [".bBwW".index(c)for c in z[0]],0 if z[1]=="b" else 1,int(z[2])
def Q(t,b,s):
 pa=tuple((ord(t[i+1])-49)*4+((ord(t[i])-97)>>1)for i in range(0,len(t),2));ca=[]
 for a,c in zip(pa,pa[1:]):
  ra,fa=a>>2,(a&3)*2+(a>>2&1);rc,fc=c>>2,(c&3)*2+(c>>2&1)
  if abs(rc-ra)==2:ca.append(((ra+rc)//2)*4+(((fa+fc)//2)>>1))
 z=b[pa[0]]
 return(pa,tuple(ca),z%2==1 and(pa[-1]>=28 if s==0 else pa[-1]<4))
V0=os.environ["MAKEFUN_ENV_URL"]
def O(a,y):
 r=u.Request(V0+a,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as s:return json.load(s)
 except u.HTTPError:sys.exit(1)
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,q=P(g["position"]);v=g["legal_moves"];m=[Q(x,b,s)for x in v];i=I(b,s,m,q)
  g=O("/move",{"game":g["game"],"move":v[i]})
