import json,os,sys,urllib.request,urllib.error
M=100000
R=(1,1,-1,-1)
F=(-1,1,-1,1)
ST=[-1]*128
JU=[-1]*128
for s in range(32):
    rr=s>>2
    f=(rr&1)+2*(s&3)
    for d in range(4):
        r1=rr+R[d];f1=f+F[d]
        if 0<=r1<8 and 0<=f1<8:
            ST[s*4+d]=(r1<<2)+(f1-(r1&1))//2
            r2=rr+2*R[d];f2=f+2*F[d]
            if 0<=r2<8 and 0<=f2<8:JU[s*4+d]=(r2<<2)+(f2-(r2&1))//2
ADV=[0,0,2,4,7,11,16,0]
LIM=[3000]
AB=[0]
NO=[0]
def n(x):
    r=x>>2
    return chr(97+(r&1)+2*(x&3))+str(r+1)
def dr(pc):
    if pc.isupper():return range(4)
    return range(0,2) if pc=='b' else range(2,4)
def jn(p,i):
    pc=p[i];out=[]
    for d in dr(pc):
        m=ST[i*4+d];l=JU[i*4+d]
        if m<0 or l<0:continue
        if p[m]=='.' or p[m].lower()==pc.lower() or p[l]!='.':continue
        q=list(p);q[m]='.';q[l]=pc
        sub=jn(q,l)
        if sub:out+= [(i,)+t for t in sub]
        else:out.append((i,l))
    return out
def mo(p,s):
    ms=[];js=[]
    for i in range(32):
        pc=p[i]
        if pc=='.' or pc.lower()!=s:continue
        q=jn(p,i)
        if q:js+=q
        else:
            for d in dr(pc):
                t=ST[i*4+d]
                if t>=0 and p[t]=='.':ms.append((i,t))
    return js if js else ms
def mi(a,b):
    ra=a>>2;rb=b>>2
    fa=(ra&1)+2*(a&3);fb=(rb&1)+2*(b&3)
    rm=(ra+rb)//2;fm=(fa+fb)//2
    return (rm<<2)+(fm-(rm&1))//2
def ap(p,m,quiet):
    q=list(p);f,t=m[0],m[-1]
    caps=len(m)>2 or abs(m[1]-m[0])>5
    pc=q[f];q[f]='.'
    if caps:
        for k in range(len(m)-1):q[mi(m[k],m[k+1])]='.'
    q[t]=pc
    return q,(0 if caps else quiet+1)
def ps(pc,r,f):
    if pc.isupper():return 3*(min(f,7-f)+min(r,7-r))-6
    m_=ADV[r]
    if 2<=r<=5 and 2<=f<=5:m_+=3
    if f in(0,7):m_-=1
    if r==0:m_+=8 if f in(2,6) else(4 if f==4 else 0)
    return m_
def ev(p,s):
    sc=0
    for i in range(32):
        pc=p[i]
        if pc=='.':continue
        b=pc in 'bB'
        r=i>>2;f=(r&1)+2*(i&3)
        rr=r if b else 7-r;ff=f if b else 7-f
        v=300 if pc.isupper() else 100
        sc+=(v+ps(pc,rr,ff)) if b else -(v+ps(pc,rr,ff))
    return sc if s=='b' else -sc
def ab(p,s,quiet,d,alpha,beta):
    NO[0]+=1
    if NO[0]>LIM[0]:AB[0]=1;return 0
    ms=mo(p,s)
    if quiet>=40:return 0
    if not ms:return -M
    if d<=0:return ev(p,s)
    best=-M-1;a=alpha
    for m in ms:
        q,q2=ap(p,m,quiet)
        v=-ab(q,'w' if s=='b' else 'b',q2,d-1,-beta,-a)
        if AB[0]:return 0
        if v>best:best=v
        if best>a:a=best
        if a>=beta:break
    return best
def ch(p,s,quiet):
    global AB,NO
    bestm=None
    for d in range(1,7):
        AB=[0];NO[0]=0
        ms=mo(p,s)
        a=-M-1;sc=-M-1
        for m in ms:
            q,q2=ap(p,m,quiet)
            v=-ab(q,'w' if s=='b' else 'b',q2,d-1,-M-1,-a)
            if AB[0]:break
            if v>sc:sc=v;bestm=m
            if v>a:a=v
        if AB[0]:break
        if d>=6:break
    return bestm
def post(p,b):
    req=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r:return json.load(r)
    except urllib.error.HTTPError as e:sys.exit(f"{p}: {e.code} {e.read().decode()}")
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def mv(m):return ''.join(n(x) for x in m)
while True:
    g=post("/game",{})
    if g["status"]=="done":break
    while g["status"]=="your_move":
        q=g["position"].split()
        g=post("/move",{"game":g["game"],"move":mv(ch(list(q[0]),q[1],int(q[2])))})
