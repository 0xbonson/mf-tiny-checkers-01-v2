import json,os,sys,urllib.request,urllib.error
M=100000
R=(1,1,-1,-1);F=(-1,1,-1,1)
ST=[-1]*128;JU=[-1]*128
for s in range(32):
 rr=s>>2;f=(rr&1)+2*(s&3)
 for d in range(4):
  r1=rr+R[d];f1=f+F[d]
  if 0<=r1<8 and 0<=f1<8:
   ST[s*4+d]=(r1<<2)+(f1-(r1&1))//2
   r2=rr+2*R[d];f2=f+2*F[d]
   if 0<=r2<8 and 0<=f2<8:JU[s*4+d]=(r2<<2)+(f2-(r2&1))//2
LIM=[50000];AB=[0];NO=[0]
def n(x):r=x>>2;return chr(97+(r&1)+2*(x&3))+str(r+1)
def cr(pc,i):return pc=='b' and i>27 or pc=='w' and i<4
def dr(pc):return range(4) if pc.isupper() else (range(0,2) if pc=='b' else range(2,4))
def jn(p,i,pc):
 out=[]
 for d in dr(pc):
  m=ST[i*4+d];l=JU[i*4+d]
  if m<0 or l<0:continue
  t=p[m]
  if t=='.' or t.lower()==pc.lower() or p[l]!='.':continue
  q=p[:];q[m]='.';q[l]=pc
  if cr(pc,l):out.append((i,l))
  else:
   sub=jn(q,l,pc)
   out+=[(i,)+x for x in sub] if sub else out.append((i,l))
 return out
def mo(p,s):
 js=[];ms=[]
 for i in range(32):
  pc=p[i]
  if pc=='.' or pc.lower()!=s:continue
  q=jn(p,i,pc)
  if q:js+=q
  elif not js:
   for d in dr(pc):
    t=ST[i*4+d]
    if t>=0 and p[t]=='.':ms.append((i,t))
 return js if js else ms
def mi(a,b):
 ra=a>>2;rb=b>>2;fa=(ra&1)+2*(a&3);fb=(rb&1)+2*(b&3)
 rm=(ra+rb)//2;fm=(fa+fb)//2;return (rm<<2)+(fm-(rm&1))//2
def ap(p,m,q0):
 q=p[:];pc=q[m[0]];q[m[0]]='.'
 caps=len(m)>2 or abs(m[1]-m[0])>5
 if caps:
  for k in range(len(m)-1):q[mi(m[k],m[k+1])]='.'
 t=m[-1];q[t]=pc
 if cr(pc,t):q[t]=pc.upper()
 return q,(0 if caps else q0+1)
def ev(p,s):
 sc=0
 for i in range(32):
  pc=p[i]
  if pc=='.':continue
  b=pc in 'bB';r=i>>2;f=(r&1)+2*(i&3)
  rr=r if b else 7-r;ff=f
  if pc.isupper():v=320+2*(min(ff,7-ff)+min(rr,7-rr))
  else:
   v=100+5*rr
   if rr==6:v+=12
   if 2<=rr<=5 and 2<=ff<=5:v+=4
   if ff in(0,7):v-=3
   if rr==0:v+=6 if ff in(2,6) else 2
  sc+=v if b else -v
 return sc if s=='b' else -sc
def ab(p,s,quiet,d,a,b):
 NO[0]+=1
 if NO[0]>LIM[0]:AB[0]=1;return 0
 if quiet>=40:return 0
 ms=mo(p,s)
 if not ms:return -M-d
 if d<=0:return ev(p,s)
 ms.sort(key=len,reverse=True)
 for m in ms:
  q,q2=ap(p,m,quiet)
  v=-ab(q,'w' if s=='b' else 'b',q2,d-1,-b,-a)
  if AB[0]:return 0
  if v>a:a=v
  if a>=b:break
 return a
def ch(p,s,quiet):
 ms=mo(p,s)
 if not ms:return None
 ms.sort(key=len,reverse=True)
 best=ms[0]
 for d in range(1,20):
  AB[0]=0;NO[0]=0
  if best in ms:ms.remove(best);ms.insert(0,best)
  a=-M-1;bm=best
  for m in ms:
   q,q2=ap(p,m,quiet)
   v=-ab(q,'w' if s=='b' else 'b',q2,d-1,-M-1,-a)
   if AB[0]:break
   if v>a:a=v;bm=m
  if not AB[0]:best=bm
  if AB[0] or d>=12:break
 return best
def post(p,b):
 req=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(req) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: {e.code} {e.read().decode()}")
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
mv=lambda m:''.join(n(x) for x in m)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  q=g["position"].split()
  m=ch(list(q[0]),q[1],int(q[2]))
  g=post("/move",{"game":g["game"],"move":mv(m)})
