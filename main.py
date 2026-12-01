import json,os,urllib.request as U
I=9999;M=0xFFFFFFFF;D=0x707070;E=0xE0E0E00;F=0x81818181;G=0x666600;B=int.bit_count
NB=[-1]*128;NJ=[-1]*128;SQ=[]
for s in range(32):
 r=s>>2;f=2*(s&3)+(r&1);SQ+=[chr(97+f)+str(r+1)]
 for d in range(4):
  a=1-2*(d>>1);b=1-2*(d&1);r1=r+a;f1=f+b;r2=r+2*a;f2=f+2*b
  if 0<=r1<8>f1>=0:NB[s*4+d]=r1*4+(f1>>1)
  if 0<=r2<8>f2>=0:NJ[s*4+d]=r2*4+(f2>>1)
TT={};KL=[0]*64;S=[0]*4
def st(u,k,e,s):
 f=u&k if s else u;g=u if s else u&k
 return((f&(M>>4))<<4|(f&D)<<5|(f&(E|14))<<3|(g&~15)>>4|(g&(D|7<<28))>>3|(g&E)>>5)&e
def cp(u,v,k,e,s):
 f=u&k if s else u;g=u if s else u&k;t=(e>>4)&v;z=(e<<4)&v
 return(((t&D)>>3|(t&E)>>5|(((e>>5)&v&D)|((e>>3)&v&E))>>4)&f)|(((z&E)<<3|(z&D)<<5|(((e<<5)&v&E)|((e<<3)&v&D))<<4)&g)
def df(q,ds,ik,vc,ec,cm,p,s,o):
 aj=0
 for d in ds:
  m=NB[q*4+d];l=NJ[q*4+d]
  if l>=0 and vc>>m&1 and ec>>l&1:
   aj=1;mm=1<<m
   if not ik and(l<4 if s else l>27):o+=[(p+(l,),cm|mm,1)]
   else:df(l,ds,ik,vc^mm,ec,cm|mm,p+(l,),s,o)
 if not aj and cm:o+=[(p,cm,0)]
def gm(u,v,k,s,c=-1):
 e=(u|v)^M;c=cp(u,v,k,e,s)if c<0 else c;o=[];d0=(2,3)if s else(0,1)
 if c:
  while c:lb=c&-c;i=lb.bit_length()-1;c^=lb;ik=k>>i&1;df(i,(0,1,2,3)if ik else d0,ik,v,e|lb,0,(i,),s,o)
  return o,1
 while u:
  lb=u&-u;i=lb.bit_length()-1;u^=lb;ik=k>>i&1
  for d in((0,1,2,3)if ik else d0):
   t=NB[i*4+d]
   if t>=0 and e>>t&1:o+=[((i,t),0,not ik and(t<4 if s else t>27))]
 return o,0
def ev(u,v,k,s):
 b,w=(v,u)if s else(u,v);bk=b&k;bm=b^bk;wk=w&k;wm=w^wk;nb,nw,nk,nl=B(bm),B(wm),B(bk),B(wk);mt=100*(nb-nw)+145*(nk-nl)
 sc=mt+12*(B(bm&255<<20)-B(wm&0xFF0))+6*(B(bm&15<<24)-B(wm&0xF0))+4*(B(bm&15<<16)-B(wm&15<<12))
 if nw and nl<2:sc+=2*B(bm&15)+4*(bm&10==10)
 if nb and nk<2:sc-=2*B(wm&15<<28)+4*(wm&5<<28==5<<28)
 sc+=3*(B(bm&G)-B(wm&G)+3*(B(bk&G)-B(wk&G)-B(bk&F)+B(wk&F)))-2*(B(bm&F)-B(wm&F));e=(b|w)^M
 sc+=2*(B(st(b,0,bm,0))-B(st(w,0,wm,1))+B(st(b,k,e,0))-B(st(w,k,e,1)))
 if mt:
  sc+=mt*(24-nb-nw-nk-nl)//72
  if nb+nw<5 and abs(mt)>34:
   ak,dk=(bk,w)if mt>0 else(wk,b)
   if ak and dk:i=ak.bit_length()-1;j=dk.bit_length()-1;sc-=(4 if mt>0 else-4)*(abs((i>>2)-(j>>2))+abs((i&3)-(j&3))*2)
 return(-sc if s else sc)+2
def ab(u,v,k,s,q,p,g,d,a,b):
 S[0]+=1
 if S[0]>S[2]:S[1]=1;return 0
 if q>39:return 0
 e=(u|v)^M;c=cp(u,v,k,e,s)
 if d<1 and not c:return(-I+p)if not st(u,k,e,s)else(0 if g>399 else ev(u,v,k,s))
 tm=td=0;oa=a;ut=d and g<388;ky=(u,v,k,s,q if q>25 else 0)
 if ut and ky in TT:
  td,tf,tv,tm=TT[ky]
  if p and td>=d and(tf<1 or tf==1 and tv>=b or tf==2 and tv<=a):return tv
 ms,ic=gm(u,v,k,s,c)
 if not ms:return-I+p
 if g>399:return 0
 nd=d-1+(ic and len(ms)<2 and p<24)if d else 0
 if len(ms)>1:ms.sort(key=lambda m:-(m[0]==tm)*1e7-B(m[1])*1e6-m[2]*4e5-(m[0]==KL[p])*3e5)
 bm=-I-99;bp=ms[0][0];np=p+1;ng=g+1;ns=s^1;q2=0 if ic else q+1
 for x,m in enumerate(ms):
  pt,cm,cr=m;f=pt[0];t=pt[-1];mm=1<<f^1<<t;k2=k&~cm
  if k>>f&1:k2^=mm
  elif cr:k2|=1<<t
  sc=-ab(v^cm,u^mm,k2,ns,q2,np,ng,nd,-a-1 if x else-b,-a)
  if x and a<sc<b and not S[1]:sc=-ab(v^cm,u^mm,k2,ns,q2,np,ng,nd,-b,-a)
  if S[1]:return 0
  if sc>bm:bm=sc;bp=pt
  if sc>a:
   a=sc
   if a>=b:
    if d and not ic:KL[p]=pt
    break
 if p<1:S[3]=bp
 if ut and not S[1] and d>=td:
  if len(TT)>2e5:TT.clear()
  TT[ky]=(d,2 if bm<=oa else bm>=b,bm,bp)
 return bm
def ch(pos,gp,lg):
 if len(lg)<2:return lg[0]
 bd,sd,qs=pos.split();b=w=k=0
 for i,c in enumerate(bd):b|=(c in"bB")<<i;w|=(c in"wW")<<i;k|=(c in"BW")<<i
 s=sd=="w";u,v=(w,b)if s else(b,w);q=int(qs);S[2]=15e3 if q>33 or B(b|w)<4 and k==b|w else 58e3;S[0]=S[1]=0;bp=(0,)
 for d in range(1,22):
  if S[0]>S[2]//2:break
  sc=ab(u,v,k,s,q,0,gp,d,-I-99,I+99)
  if S[1]:break
  bp=S[3]
  if sc>=I-100:break
 m="".join(SQ[x]for x in bp);return m if m in lg else lg[0]
U_=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 with U.urlopen(U.Request(U_+p,json.dumps(b).encode(),{"content-type":"application/json"}))as x:return json.load(x)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":ch(g["position"],g["plies"],g["legal_moves"])})
