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
# ---------- Day 27 Rejection Block ----------
SER=[[50.0,50.8,49.8,50.6],[50.6,51.6,50.4,51.4],[51.4,52.3,51.2,52.1],[52.1,53.2,52.0,53.0],[53.0,54.0,52.8,53.8],[53.8,54.8,53.6,54.6],[54.6,57.6,54.4,55.0],[55.0,55.2,53.4,53.6],[53.6,53.9,52.2,52.4],[52.4,52.7,51.0,51.2],[51.2,52.8,51.1,52.6],[52.6,54.4,52.5,54.2],[54.2,56.0,54.0,55.7],[55.7,57.0,55.5,55.9],[55.9,56.0,53.9,54.1],[54.1,54.2,52.0,52.2]]
def vchart(img,t,n): return chart(img,t,SER,n,49,59,'H4')
def zr(img,ch,i0,i1,top,bot,rgba,u=1):
    X,Y=ch.X,ch.Y; x0=X(i0)-ch.cw*.5; x1=(X(i1)+ch.cw*.5) if i1 is not None else ch.box[2]
    zone(img,x0,x0+(x1-x0)*u,Y(top),Y(bot),rgba)
ZO=(233,120,66,80)
def sA(img,t):
    tx(img,t,0,'Kabhi dekha hai?',80,540,250)
    tx(img,t,3,'price ne level se reject kiya',46,540,335,OR,'s')
    n=kp(t,[(A(0),0),(A(3),6),(A(9),6),(A(9)+0.7,7),(A(13),7),(A(13)+0.7,8)])
    ch=vchart(img,t,n)
    if t>A(9)+0.5: tag(img,t,9,'LAMBI WICK',ch.X(6)+130,ch.Y(57.6),OR,WH,26)
    if t>A(13)+0.4: tag(img,t,13,'WAPAS',ch.X(8)+110,ch.Y(52.0),RED,WH,26)
def sB(img,t):
    tx(img,t,19,'Ye hai',80,540,250)
    tx(img,t,21,'REJECTION BLOCK',70,540,335,OR,'s')
    ch=vchart(img,t,8)
    if t>A(21): zr(img,ch,6,6,57.6,55.0,ZO,ease((t-A(21))/0.4))
    if t>A(22): tag(img,t,22,'BLOCK',ch.X(6)+110,ch.Y(56.3),OR,WH,26)
def sC(img,t):
    tx(img,t,28,'Lambi wick wala',76,540,250)
    tx(img,t,34,'hissa = Block',76,540,335,OR,'s')
    ch=vchart(img,t,8); zr(img,ch,6,6,57.6,55.0,ZO)
    if t>A(48): pill(img,t,48,'BADE PLAYERS',ch.X(6)+230,ch.Y(58.2),INK,WH,28)
    if t>A(53):
        p=ease((t-A(53))/0.4); ImageDraw.Draw(img)
        arrow(img,ch.X(6)+230,ch.Y(57.5)+0,False,RED,int(90*p),14)
def sD(img,t):
    tx(img,t,58,'Ye zone',80,540,250)
    tx(img,t,60,'yaad rakho',80,540,335,OR,'s')
    ch=vchart(img,t,8); zr(img,ch,6,None,57.6,55.0,ZO,ease((t-A(58))/0.6) if t>A(58) else 0)
    if t>A(60): tag(img,t,60,'YAAD RAKHO',ch.X(10),ch.Y(58.3),OR,WH,26)
def sE(img,t):
    tx(img,t,63,'Price dobara zone tak',62,540,250)
    tx(img,t,72,'wahin se REJECT',70,540,335,OR,'s')
    n=kp(t,[(A(63),8),(A(63)+1.0,12),(A(67),12),(A(67)+0.6,13),(A(70),13),(A(70)+0.6,14),(A(76),14),(A(76)+0.6,15),(A(79),15),(A(79)+0.6,16)])
    ch=vchart(img,t,n); zr(img,ch,6,None,57.6,55.0,ZO)
    if t>A(76): tag(img,t,76,'REJECT',ch.X(14)+110,ch.Y(56.4),RED,WH,26)
    if t>A(77):
        p=ease((t-A(77))/0.4); arrow(img,ch.X(14),ch.Y(55.8),False,RED,int(80*p),14)
def sF(img,t):
    tx(img,t,81,'Isi liye',80,540,250)
    tx(img,t,84,'entry ke liye',76,540,335,OR,'s')
    ch=vchart(img,t,16); zr(img,ch,6,None,57.6,55.0,ZO)
    if t>A(87): pill(img,t,87,'ENTRY ZONE',ch.X(12)+40,ch.Y(58.4),GRN,WH,30)
def sG(img,t):
    tx(img,t,90,'Entry kaise?',90,540,250,OR,'s')
    steps=[(92,'1','Higher TF pe lambi wick dhoondo'),(99,'2','Wick ka zone mark karo'),(105,'3','Chhote TF pe confirmation'),(116,'4','Stop loss wick ke bahar')]
    for k,(i,n,s_) in enumerate(steps):
        y=420+k*165
        if card(img,t,i,900,130,540,y)>0:
            tx(img,t,i,n,70,160,y,OR,'m')
            tx(img,t,i,s_,42,590,y,INK)
def sH(img,t):
    tx(img,t,123,'Dhyan rahe',84,540,250)
    tx(img,t,125,'har wick Block nahi hoti',52,540,335,OR,'s')
    ch=vchart(img,t,16); zr(img,ch,6,None,57.6,55.0,ZO)
    if t>A(131):
        u=ease((t-A(131))/0.4); hline(img,ch.Y(57.6),ch.box[0]+30,ch.box[0]+30+(ch.box[2]-ch.box[0]-30)*u,BLUE,4)
    if t>A(133): tag(img,t,133,'IMPORTANT LEVEL',ch.box[0]+250,ch.Y(58.4),BLUE,WH,26)
def sI(img,t):
    tx(img,t,144,'Samajh aaya?',90,540,300)
    tx(img,t,146,'Comment mein likho',60,540,430)
    tx(img,t,150,'REJECTION',110,540,570,OR,'s')
def sJ(img,t):
    tx(img,t,151,'Follow karo',84,540,680)
    tx(img,t,153,'Chart Bender FX',66,540,800,OR,'s')
SC=[(0,sA,'u'),(19,sB,'l'),(28,sC,'r'),(58,sD,'u'),(63,sE,'r'),(81,sF,'l'),(90,sG,'u'),(123,sH,'r'),(144,sI,'u'),(151,sJ,'l')]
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
