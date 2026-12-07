import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"];H={"content-type":"application/json"}
F="abcdefgh"
N=[];M=[[0]*32 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;n=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;n.append(a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1)
  a2,b2=r+2*dr,f+2*df
  if 0<=a2<8 and 0<=b2<8:M[i][a2*4+(b2-a2%2)//2]=n[-1]
 N.append(tuple(n))
PM=[];PK=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 PM.append(r*3+(0,2,4,6,6,4,2,0)[f]+8*(r==0))
 PK.append(max(0,8-int(abs(f-3.5)+abs(r-3.5))))
DR=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def jp(b,w,i,p,pa,out):
 f=0
 for d in DR[p]:
  o=N[i][d]
  if o>=0:
   q=b[o]
   if q and (q<3)!=(w==0):
    l=N[o][d]
    if l>=0 and not b[l]:
     f=1;c=b[:];c[o]=0;c[i]=0
     if (p==1 and l>27) or (p==3 and l<4):out.append(pa+[l])
     else:c[l]=p;jp(c,w,l,p,pa+[l],out)
 if not f and len(pa)>1:out.append(pa)
def gen(b,w):
 c=[];s=[]
 for i,p in enumerate(b):
  if p and (p<3)==(w==0):
   f=0
   for d in DR[p]:
    o=N[i][d]
    if o>=0:
     q=b[o]
     if q and (q<3)!=(w==0):
      l=N[o][d]
      if l>=0 and not b[l]:f=1;break
   if f:jp(b,w,i,p,[i],c)
   else:
    for d in DR[p]:
     o=N[i][d]
     if o>=0 and not b[o]:s.append([i,o])
 return (c,1) if c else (s,0)
def ev(b,w):
 s=0;n=32-b.count(0)
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i]
  elif p==2:s+=175+PK[i]
  elif p==3:s-=100+PM[31-i]
  elif p==4:s-=175+PK[31-i]
 s+=s*(24-n)//32
 return s if w==0 else -s
def ok(m,b,k=()):
 j=abs(m[1]//4-m[0]//4)==2
 cr=(b[m[0]]==1 and m[-1]>27) or (b[m[0]]==3 and m[-1]<4)
 return (0 if j else 1 if m in k else 2,-len(m),-cr)
def ap(b,w,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for i in range(1,len(m)):
  if abs(m[i]//4-m[i-1]//4)==2:c[M[m[i-1]][m[i]]]=0
 if p==1 and m[-1]>27:p=2
 if p==3 and m[-1]<4:p=4
 c[m[-1]]=p;return c
T={};ND=0;BG=32000;K=[[]for _ in range(15)]
class X(Exception):pass
def sr(b,w,d,a,be,nc):
 global ND;ND+=1
 if ND>BG:raise X
 if nc>=40:return 0
 k=(bytes(b),w,nc);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv,cp=gen(b,w)
 if not mv:return d-10000
 if d<=0:return qs(b,w,a,be,mv,cp)
 a0=a;bv=-1e9;bm=None
 mv.sort(key=lambda m:ok(m,b,K[d]))
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 for m in mv:
  v=-sr(ap(b,w,m),1-w,d-1,-be,-a,0 if cp else nc+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cp and m not in K[d]:K[d].insert(0,m);del K[d][2:]
   break
 fl=2 if bv<=a0 else 1 if bv>=be else 0
 if len(T)>150000:T.clear()
 T[k]=(d,bv,fl,bm)
 return bv
def qs(b,w,a,be,mv,cp):
 global ND;ND+=1
 if ND>BG:raise X
 if not cp:return ev(b,w)
 mv.sort(key=lambda m:-len(m))
 for m in mv:
  c=ap(b,w,m);m2,c2=gen(c,1-w)
  if not m2:v=9999
  elif not c2:v=-ev(c,1-w)
  else:v=-qs(c,1-w,-be,-a,m2,c2)
  if v>a:a=v
  if a>=be:break
 return a
def sq(s):r=int(s[1])-1;return r*4+((ord(s[0])-97)-r%2)//2
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def choose(b,w,legal,nc):
 global ND
 if len(legal)==1:return legal[0]
 ms=[[sq(s[i:i+2]) for i in range(0,len(s),2)] for s in legal]
 ms.sort(key=lambda m:ok(m,b))
 bm=ms[0];ND=0
 try:
  for d in range(1,15):
   a=-1e9;be=1e9;bv=-1e9;cur=bm
   for m in ms:
    cp=len(m)>2 or abs(m[1]//4-m[0]//4)==2
    v=-sr(ap(b,w,m),1-w,d-1,-be,-a,0 if cp else nc+1)
    if v>bv:bv=v;cur=m
    if v>a:a=v
   bm=cur;ms.remove(bm);ms.insert(0,bm)
 except X:pass
 return "".join(nm(i) for i in bm)
def post(p,y):
 try:return json.load(urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(y).encode(),headers=H)))
 except Exception:sys.exit(p)
def pb(s):
 f=s.split();b=[0]*32
 for i,ch in enumerate(f[0]):b[i]="bBwW".find(ch)+1
 return b,f[1]!="b",int(f[2])
def main():
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,w,nc=pb(g["position"])
   g=post("/move",{"game":g["game"],"move":choose(b,w,g["legal_moves"],nc)})
 print("done:",g.get('wins'),g.get('draws'),g.get('losses'),g.get('clock_left_ms'),file=sys.stderr)
if __name__=="__main__":main()
