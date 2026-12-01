import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or"http://localhost:8091"
def post(p,d):
 r=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as x:return json.load(x)
D=((1,1),(-1,1),(1,-1),(-1,-1))
NB=[-1]*128;JT=[-1]*128;MD=[-1]*128
for i in range(32):
 r=i//4;f=i%4*2+(r&1)
 for d in range(4):
  x=f+D[d][0];y=r+D[d][1]
  if 0<=x<8 and 0<=y<8:
   j=y*4+(x-(y&1))//2;NB[i*4+d]=j;x+=D[d][0];y+=D[d][1]
   if 0<=x<8 and 0<=y<8:k=y*4+(x-(y&1))//2;JT[i*4+d]=k;MD[i*4+d]=j
def parse(p):
 w=p.split();b=bytearray(32)
 for i,c in enumerate(w[0]):b[i]=".bBwW".index(c)
 return b,0 if w[1]=="b" else 1,int(w[2])
DD=((0,1),(0,1,2,3),(2,3),(0,1,2,3))
def cr(v,j):return v==1 and j//4==7 or v==3 and j//4==0
def gen(b,s,c=0):
 caps=[]
 for i in range(32):
  v=b[i]
  if not v or(s==0)==(v>2):continue
  dd=DD[v-1]
  for d in dd:
   j=JT[i*4+d]
   if j>=0 and b[j]==0:
    m=MD[i*4+d];t=b[m]
    if t and(s==0)==(t>2):
     b[i]=0;b[m]=0;c=cr(v,j);b[j]=v+1 if c else v
     C(b,s,j,(i,j),(m,),caps,c)
     b[j]=0;b[m]=t;b[i]=v
 if caps:
  if len(caps)>1:caps.sort(key=lambda x:-len(x[1]))
  return caps
 if c:return caps
 q=[]
 for i in range(32):
  v=b[i]
  if not v or(s==0)==(v>2):continue
  dd=DD[v-1]
  for d in dd:
   j=NB[i*4+d]
   if j>=0 and b[j]==0:q.append(((i,j),()))
 return q
def C(b,s,i,p,t,o,z):
 if z:o.append((p,t));return
 v=b[i]
 dd=DD[v-1]
 a=0
 for d in dd:
  j=JT[i*4+d]
  if j>=0 and b[j]==0 and j not in p:
   m=MD[i*4+d];w=b[m]
   if w and(s==0)==(w>2):
    a=1;c=cr(v,j)
    b[m]=0;b[i]=0;b[j]=v+1 if c else v
    if c:o.append((p+(j,),t+(m,)))
    else:C(b,s,j,p+(j,),t+(m,),o,0)
    b[j]=0;b[i]=v;b[m]=w
 if not a and t:o.append((p,t))
def mk(b,mv):
 p,t=mv;i=p[0];v=b[i];j=p[-1]
 u=[(i,v),(j,0)]+[(m,b[m])for m in t]
 b[i]=0
 for m in t:b[m]=0
 b[j]=v+1 if cr(v,j)else v
 return u,len(t)
def um(b,u):
 for q,w in reversed(u):b[q]=w
A=[0,0,2,4,7,11,16,0]
MP=[0]*32;KP=[0]*32
for i in range(32):
 r=i//4;f=i%4*2+(r&1);m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else(4 if f==4 else 0)
 MP[i]=m;KP[i]=3*(min(f,7-f)+min(r,7-r))-6
def ev(b):
 pc=32-b.count(0)
 mt=100*(b.count(1)-b.count(3))+130*(b.count(2)-b.count(4))
 pz=0
 for i in range(32):
  v=b[i]
  if v==1:pz+=MP[i]
  elif v==3:pz-=MP[31-i]
  elif v==2:pz+=KP[i]
  elif v==4:pz-=KP[31-i]
 return mt+pz+int(mt*(24-pc)/96)
WIN=1<<20
Cut=Exception
def se(b,s,d,a,be,n):
 global nodes
 nodes+=1
 if nodes>LIM:raise Cut
 if n>=40:
  e=ev(b)*(1 if s==0 else -1)
  return 0
 if d<=0:
  g=gen(b,s,1)
  if not g:return ev(b)*(1 if s==0 else -1)
 else:
  g=gen(b,s)
  if not g:return -WIN
 best=-WIN*2
 for mv in g:
  u,t=mk(b,mv)
  try:sc=-se(b,s^1,d-1,-be,-a,0 if t else n+1)
  finally:um(b,u)
  if sc>best:best=sc
  if sc>a:
   a=sc
   if a>=be:break
 return best
def ch(b,s,nc=0,pl=0):
 budget=12000 if pl>=140 else 20000
 global nodes,LIM
 nodes=0
 g=gen(b,s)
 if len(g)==1:return g[0]
 best=g[0];b0=bytes(b)
 try:
  LIM=nodes+budget
  for d in range(1,40):
   cur=None;a=-WIN*2
   for mv in g:
    u,t=mk(b,mv)
    try:sc=-se(b,s^1,d-1,-WIN*2,-a,0 if t else nc+1)
    finally:um(b,u)
    if sc>a:
     a=sc;cur=mv
     if a>=WIN-1000:break
   if cur is None:break
   best=cur;g.remove(cur);g.insert(0,cur)
 except:b[:]=b0
 return best
def sq(mv):
 return"".join("abcdefgh"[i%4*2+(i//4&1)]+str(i//4+1)for i in mv[0])
def main():
 g=post("/game",{})
 while True:
  if g.get("status")=="done":
   print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr);return
  while g["status"]=="your_move":
   b,s,nc=parse(g["position"]);legal=g["legal_moves"]
   if len(legal)==1:mv=legal[0]
   else:
    mv=sq(ch(b,s,nc,g["plies"]))
    if mv not in legal:mv=legal[0]
   g=post("/move",{"game":g["game"],"move":mv})
  print(g["game"],g.get("outcome"),file=sys.stderr)
  g=post("/game",{})
main()
