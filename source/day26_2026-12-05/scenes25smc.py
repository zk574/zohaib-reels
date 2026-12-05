import random
BLUE=(70,130,190)
def tx(img,t,i,s,size,cx,cy,fill=INK,kind='m',rot=0,sc=1):
    p=P(t,i)
    if p<=0: return
    place(img,TL(s,size,fill,kind),cx,cy,p*sc,min(1,p*2),rot)
def ic(img,t,i,lay,cx,cy,sc=1,rot=0,dy=0):
    p=P(t,i)
    if p<=0: return
    place(img,lay,cx,cy+dy,p*sc,min(1,p*2),rot)
def wob(t,f=1.5,a=8): return math.sin(2*math.pi*f*t)*a
def hd(img,t,i1,s1,i2,s2):
    tx(img,t,i1,s1,84,540,225)
    tx(img,t,i2,s2,100,540,335,OR,'s')
def mk(closes,o0,seed,wick=(0.5,1.6)):
    r=random.Random(seed);out=[];o=o0
    for c in closes:
        out.append([o,max(o,c)+r.uniform(*wick),min(o,c)-r.uniform(*wick),c]);o=c
    return out
CX,CY,CW,CH=540,700,940,640
def kp(t,pts):
    if t<=pts[0][0]: return pts[0][1]
    for (a,x),(b,y) in zip(pts,pts[1:]):
        if t<=b: return x+(y-x)*(t-a)/(b-a)
    return pts[-1][1]
class Ch: pass
def chart(img,t,series,nvis,lo,hi,tf):
    x0,y0=CX-CW//2,CY-CH//2
    card=icon('rr',CW,CH,40,WH,SOFT,3); img.alpha_composite(card,(x0,y0))
    d=ImageDraw.Draw(img)
    d.ellipse([x0+34,y0+30,x0+48,y0+44],fill=OR)
    d.text((x0+64,y0+22),'XAUUSD  ·  '+tf,font=F('m',28),fill=GRY)
    d.line([(x0,y0+78),(x0+CW,y0+78)],fill=SOFT,width=2)
    px0,px1=x0+40,x0+CW-90; py0,py1=y0+110,y0+CH-40
    N=len(series); cw=(px1-px0)/N
    for g in range(5):
        yy=py0+(py1-py0)*g/4; d.line([(px0,yy),(px1,yy)],fill=(240,233,222),width=2)
    ch=Ch(); ch.X=lambda i:px0+(i+0.5)*cw; ch.Y=lambda p:py1-(p-lo)/(hi-lo)*(py1-py0); ch.cw=cw; ch.box=(px0,py0,px1,py1)
    ch.d=d
    for i,(o,h,l,c) in enumerate(series):
        v=min(1,max(0,nvis-i))
        if v<=0: continue
        cc=o+(c-o)*v; hh=o+(h-o)*v if h>o else h; ll=l
        hh=max(max(o,cc),o+(h-o)*v); ll=min(min(o,cc),o-(o-l)*v)
        col=GRN if cc>=o else RED
        x=ch.X(i); d.line([(x,ch.Y(hh)),(x,ch.Y(ll))],fill=col,width=4)
        d.rounded_rectangle([x-cw*.28,ch.Y(max(o,cc)),x+cw*.28,max(ch.Y(min(o,cc)),ch.Y(max(o,cc))+4)],4,fill=col)
    return ch
def zone(img,x1,x2,y1,y2,rgba):
    if x2<=x1 or y2<=y1: return
    tmp=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(tmp).rectangle([x1,y1,x2,y2],fill=rgba); img.alpha_composite(tmp)
def hline(img,y,x1,x2,col,w=4,dash=14):
    d=ImageDraw.Draw(img); x=x1
    while x<x2:
        d.line([(x,y),(min(x+dash,x2),y)],fill=col,width=w); x+=dash*1.8
def tag(img,t,i,s,cx,cy,fill,txtc=WH,size=34,w=None):
    p=P(t,i,0.35)
    if p<=0: return
    tl=TL(s,size,txtc); bw=tl.width+44
    place(img,icon('rr',bw,size+30,(size+30)//2,fill),cx,cy,p,min(1,p*2))
    place(img,tl,cx,cy,p,min(1,p*2))
def arrow(img,x,y,up,col,L=90,w=14):
    d=ImageDraw.Draw(img); s=-1 if up else 1
    d.line([(x,y),(x,y+s*L)],fill=col,width=w); 
    d.polygon([(x-30,y+s*L),(x+30,y+s*L),(x,y+s*(L+44))],fill=col)
# --- scenes ---
def mk_heart(s,col):
    def f(d,k):
        r=s*k*0.27
        c=s*k*.5; y0=s*k*.14
        d.ellipse([c-1.85*r,y0,c+0.15*r,y0+2*r],fill=col)
        d.ellipse([c-0.15*r,y0,c+1.85*r,y0+2*r],fill=col)
        d.polygon([(c-1.8*r,y0+1.25*r),(c+1.8*r,y0+1.25*r),(c,s*k*.9)],fill=col)
        d.rectangle([c-0.5*r,y0+0.6*r,c+0.5*r,y0+1.4*r],fill=col)
    return SS(s,s,f)
def xmark(img,cx,cy,s,p=1,col=RED):
    if p<=0: return
    place(img,SS(s,s,lambda d,k:(d.line([(s*.15*k,s*.15*k),(s*.85*k,s*.85*k)],fill=col,width=int(s*.13*k)),d.line([(s*.85*k,s*.15*k),(s*.15*k,s*.85*k)],fill=col,width=int(s*.13*k)))),cx,cy,p,min(1,p*2))
def zig(w,h):
    def f(d,k):
        pts=[(0,.85),(.2,.5),(.35,.65),(.55,.3),(.7,.45),(1,.05)]
        d.line([(x*w*k,y*h*k) for x,y in pts],fill=GRN,width=10*k,joint='curve')
        for x,y in pts[1:-1]: d.ellipse([x*w*k-9*k,y*h*k-9*k,x*w*k+9*k,y*h*k+9*k],fill=INK)
    return SS(w,h,f)
def card(img,t,i,w,h,cx,cy,fill=WH,ol=SOFT):
    p=P(t,i,0.4)
    if p>0: place(img,icon('rr',w,h,40,fill,ol,3),cx,cy,p,min(1,p*2))
    return p
def pill(img,t,i,s,cx,cy,fill,txt=WH,size=50,w=None,rot=0):
    p=P(t,i,0.4)
    if p<=0: return
    tl=TL(s,size,txt); bw=w or tl.width+70; bh=int(size*1.9)
    place(img,icon('rr',bw,bh,bh//2,fill),cx,cy,p,min(1,p*2),rot); place(img,tl,cx,cy,p,min(1,p*2),rot)
# ---------- Day 26 CISD ----------
SER=[[50.0,50.8,49.8,50.6],[50.6,51.4,50.4,51.2],[51.2,52.0,51.0,51.8],[51.8,52.5,51.5,52.2],[52.2,52.4,51.0,51.2],[51.2,51.4,50.2,50.4],[50.4,50.9,50.1,50.7],[50.7,51.0,50.5,50.8],[50.8,53.6,50.7,53.2],[53.9,54.5,52.6,53.1],[53.1,55.5,53.0,55.2],[55.2,57.0,55.0,56.7]]
def vchart(img,t,n): return chart(img,t,SER,n,49,58,'M15')
def zbox(img,ch,i0,top,bot,rgba,u=1):
    X,Y=ch.X,ch.Y; x0=X(i0)-ch.cw*.5; x1=ch.box[2]
    zone(img,x0,x0+(x1-x0)*u,Y(top),Y(bot),rgba)
def sA(img,t):
    tx(img,t,0,'CISD',160,540,250)
    tx(img,t,2,'Change in State',66,540,400,OR,'s')
    tx(img,t,5,'of Delivery',70,540,520)
def sB(img,t):
    tx(img,t,7,'Jab market',76,540,250)
    tx(img,t,10,'direction mein',62,540,330,OR,'s')
    vchart(img,t,kp(t,[(A(7),0),(A(13),5)]))
def sC(img,t):
    tx(img,t,22,'Jab wo state',76,540,250)
    tx(img,t,25,'badalta hai',70,540,330,OR,'s')
    ch=vchart(img,t,8)
    if t>A(22): zbox(img,ch,4,52.4,50.1,(70,130,190,70),ease((t-A(22))/0.5))
def sD(img,t):
    tx(img,t,31,'Kaise pehchanein?',60,540,250)
    tx(img,t,33,'Pehle dekho',70,540,330,OR,'s')
    ch=vchart(img,t,8); zbox(img,ch,4,52.4,50.1,(70,130,190,70))
    if t>A(36): tag(img,t,36,'PULLBACK',ch.X(5),ch.Y(49.6),BLUE,WH,24)
def sE(img,t):
    tx(img,t,40,'Phir ek candle',66,540,250)
    ch=vchart(img,t,9); zbox(img,ch,4,52.4,50.1,(70,130,190,50))
    if t>A(42): tag(img,t,42,'CISD',ch.X(8),ch.Y(53.6)-40,OR,WH,30)
def sF(img,t):
    tx(img,t,47,'Pullback todta',66,540,250)
    tx(img,t,53,'opposite side',66,540,330,OR,'s')
    ch=vchart(img,t,9); zbox(img,ch,8,53.2,50.8,(233,120,66,90))
def sG(img,t):
    tx(img,t,58,'Yahi hai CISD',70,540,250)
    ch=vchart(img,t,10); zbox(img,ch,8,53.2,50.8,(233,120,66,70))
def sH(img,t):
    tx(img,t,61,'Entry',110,540,250,OR,'s')
    tx(img,t,66,'retrace par',66,540,350)
    ch=vchart(img,t,10); zbox(img,ch,9,53.9,52.6,(46,158,91,90))
    if t>A(62): tag(img,t,62,'ENTRY',ch.X(9),ch.Y(52.0)+10,GRN,WH,26)
def sI(img,t):
    tx(img,t,75,'Stop loss',80,540,250)
    tx(img,t,79,'pullback ke doosri taraf',44,540,330,OR,'s')
    ch=vchart(img,t,11)
    if t>A(76):
        u=ease((t-A(76))/0.4); hline(img,ch.Y(49.9),ch.box[0]+60,ch.box[0]+60+(ch.box[2]-ch.box[0]-60)*u,RED,4); tag(img,t,76,'SL',ch.box[0]+160,ch.Y(49.9)-28,RED,WH,24)
def sJ(img,t):
    tx(img,t,82,'Target',90,540,250,OR,'s')
    tx(img,t,84,'agla liquidity',66,540,350)
    ch=vchart(img,t,12)
    if t>A(83):
        u=ease((t-A(83))/0.4); hline(img,ch.Y(57.0),ch.box[0]+60,ch.box[0]+60+(ch.box[2]-ch.box[0]-60)*u,GRN,4); tag(img,t,83,'TARGET',ch.box[0]+200,ch.Y(57.0)-28,GRN,WH,24)
def sK(img,t):
    tx(img,t,87,'Silver Bullet',76,540,250)
    tx(img,t,90,'Judas swing',70,540,330,OR,'s')
    vchart(img,t,12)
    pill(img,t,93,'BAHUT STRONG SETUP',540,1040,GRN,WH,40)
def sL(img,t):
    tx(img,t,99,'Comment mein likho',66,540,300)
    tx(img,t,102,'CISD',130,540,460,OR,'s')
def sM(img,t):
    tx(img,t,103,'Follow karo',80,540,680)
    tx(img,t,105,'kal milte hain',70,540,800,OR,'s')
SC=[(0,sA,'u'),(7,sB,'l'),(22,sC,'r'),(31,sD,'u'),(40,sE,'r'),(47,sF,'l'),(58,sG,'r'),(61,sH,'u'),(75,sI,'l'),(82,sJ,'r'),(87,sK,'u'),(98,sL,'l'),(103,sM,'r')]
def draw_scenes(img,t):
    n=len(SC)
    for k,(i0,fn,ent) in enumerate(SC):
        s=0 if k==0 else ST[i0]-0.2
        e=END+1 if k==n-1 else ST[SC[k+1][0]]-0.2
        if not(s<=t<e+0.2): continue
        lay=Image.new('RGBA',(W,H),(0,0,0,0))
        fn(lay,t)
        u=ease((t-s)/0.3) if k else 1
        a=1.0
        if t>e: a=max(0,1-(t-e)/0.2)
        dx=dy=0
        if ent=='u': dy=(1-u)*120
        elif ent=='l': dx=-(1-u)*160
        elif ent=='r': dx=(1-u)*160
        a*=min(1,u*1.5) if k else 1
        if dx or dy: lay=lay.transform((W,H),Image.AFFINE,(1,0,-dx,0,1,-dy))
        if a<1:
            al=lay.getchannel('A').point(lambda v:int(v*a)); lay.putalpha(al)
        img.alpha_composite(lay)
