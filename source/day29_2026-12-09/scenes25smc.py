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
# ---------- Day 29 BSL / SSL ----------
P_=PHS
SER=[[53.0,54.0,52.6,53.6],[53.6,55.6,53.4,55.2],[55.2,55.4,53.6,53.8],[53.8,54.0,51.4,51.6],[51.6,53.4,51.2,53.0],[53.0,55.8,52.8,55.4],[55.4,55.7,54.0,54.2],[54.2,54.4,52.6,52.8],[52.8,54.4,52.6,54.2],[54.2,54.6,53.6,54.0],[54.0,57.0,53.8,55.0],[55.0,55.2,52.8,53.0],[53.0,53.2,51.0,51.4],[51.4,51.6,49.8,50.2],[50.2,52.6,50.0,52.4]]
BSL,SSL=55.8,51.2
def vchart(img,t,n): return chart(img,t,SER,n,49,59,'H1')
def line(img,ch,t,i,y,col,txt,tx_,ty_):
    if t<=A(i): return
    u=ease((t-A(i))/0.5); hline(img,ch.Y(y),ch.box[0]+20,ch.box[0]+20+(ch.box[2]-ch.box[0]-20)*u,col,4)
    tag(img,t,i,txt,tx_,ch.Y(y)+ty_,col,WH,24)
def sA(img,t):
    tx(img,t,P_[0],'Price ko kahan jana hai?',66,540,250)
    n=kp(t,[(A(P_[0]),0),(A(P_[3]),10)])
    ch=vchart(img,t,n)
    if t>A(P_[2]): tx(img,t,P_[2],'Liquidity ki taraf',70,540,335,OR,'s')
def sB(img,t):
    tx(img,t,P_[4],'Buy-side',84,540,250); tx(img,t,P_[4]+1,'Liquidity',84,540,335,OR,'s')
    ch=vchart(img,t,10); line(img,ch,t,P_[5],BSL,OR,'BUY-SIDE: highs ke upar',ch.box[0]+240,-30)
def sC(img,t):
    tx(img,t,P_[6],'Sell-side',84,540,250); tx(img,t,P_[6]+1,'Liquidity',84,540,335,BLUE,'s')
    ch=vchart(img,t,10); line(img,ch,t,P_[5],BSL,OR,'BUY-SIDE: highs ke upar',ch.box[0]+240,-30)
    line(img,ch,t,P_[7],SSL,BLUE,'SELL-SIDE: lows ke neeche',ch.box[0]+250,30)
def sD(img,t):
    tx(img,t,P_[8],'Bade players ko',66,540,250); tx(img,t,P_[8]+4,'orders chahiye',76,540,335,OR,'s')
    n=kp(t,[(A(P_[9]),10),(A(P_[9])+0.8,11),(A(P_[11]),11),(A(P_[11])+0.6,12)])
    ch=vchart(img,t,n); line(img,ch,t,P_[5],BSL,OR,'BUY-SIDE',ch.box[0]+120,-30); line(img,ch,t,P_[7],SSL,BLUE,'SELL-SIDE',ch.box[0]+120,30)
    if t>A(P_[10]): tag(img,t,P_[10],'ORDERS UTHAYE',ch.X(10)+170,ch.Y(57.0),RED,WH,24)
    if t>A(P_[11]):
        p=ease((t-A(P_[11]))/0.4); arrow(img,ch.X(10)+10,ch.Y(55.6),False,RED,int(80*p),14)
def sE(img,t):
    tx(img,t,P_[12],'Use kaise karein?',76,540,250,OR,'s')
    steps=[(P_[13],'1','Purane highs aur lows mark karo'),(P_[14],'2','Dekho price kis taraf paas hai'),(P_[15],'3','Wahi taraf aksar pehle target')]
    for k,(i,n,s_) in enumerate(steps):
        y=440+k*180
        if card(img,t,i,900,140,540,y)>0:
            tx(img,t,i,n,70,160,y,OR,'m'); tx(img,t,i,s_,40,590,y,INK)
def sF(img,t):
    tx(img,t,P_[16],'Liquidity le li?',76,540,250); tx(img,t,P_[17],'reversal setup dhoondo',56,540,335,OR,'s')
    ch=vchart(img,t,kp(t,[(A(P_[16]),12),(A(P_[16])+1.0,14),(A(P_[17]),14),(A(P_[17])+0.8,15)]))
    line(img,ch,t,P_[5],BSL,OR,'BUY-SIDE',ch.box[0]+120,-30); line(img,ch,t,P_[7],SSL,BLUE,'SELL-SIDE',ch.box[0]+120,30)
    if t>A(P_[16])+0.8: tag(img,t,P_[16]+2,'SSL SWEEP',ch.X(13)-110,ch.Y(49.8)+10,RED,WH,24)
    if t>A(P_[18]): pill(img,t,P_[18],'CISD / ORDER BLOCK',ch.X(8),ch.Y(57.8),GRN,WH,30)
def sG(img,t):
    tx(img,t,P_[19],'Yaad rakho',84,540,300); tx(img,t,P_[20],'level todna = entry nahi',58,540,430,OR,'s')
    xmark(img,t_:=t,540,640,160,ease((t-A(P_[20]))/0.4) if t>A(P_[20]) else 0) if False else None
def sH(img,t):
    tx(img,t,P_[22],'Samajh aaya?',90,540,300); tx(img,t,P_[23],'Comment mein likho',60,540,430); tx(img,t,P_[23]+3,'LIQUIDITY',110,540,570,OR,'s')
def sI(img,t):
    tx(img,t,P_[24],'Follow karo',84,540,680); tx(img,t,P_[25],'Chart Bender FX',66,540,800,OR,'s')
SC=[(0,sA,'u'),(P_[4],sB,'l'),(P_[6],sC,'r'),(P_[8],sD,'u'),(P_[12],sE,'l'),(P_[16],sF,'r'),(P_[19],sG,'u'),(P_[22],sH,'l'),(P_[24],sI,'r')]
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
