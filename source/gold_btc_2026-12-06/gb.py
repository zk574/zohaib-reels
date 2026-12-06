import math,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
CREAM=(247,241,232);OR=(233,120,66);INK=(27,26,23);SOFT=(234,223,207);RED=(216,64,47);GRN=(46,158,91);GRY=(150,140,128);WH=(255,255,255)
FD='/usr/share/fonts/truetype/google-fonts/ofl/'
_f={}
def F(size):
    if size not in _f:
        f=ImageFont.truetype(FD+'montserrat/Montserrat[wght].ttf',size); f.set_variation_by_axes([800]); _f[size]=f
    return _f[size]
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def back(x):
    x=min(max(x,0),1); c=1.70158; return 1+(c+1)*(x-1)**3+c*(x-1)**2
_tc={}
def TL(s,size,fill):
    k=(s,size,fill)
    if k not in _tc:
        f=F(size); b=f.getbbox(s); im=Image.new('RGBA',(b[2]+30,int(size*1.6)),(0,0,0,0))
        ImageDraw.Draw(im).text((15,int(size*0.2)),s,font=f,fill=fill+(255,)); _tc[k]=im.crop(im.getbbox())
    return _tc[k]
def place(img,lay,cx,cy,s=1,a=1):
    if s<=0.01 or a<=0: return
    if s!=1: lay=lay.resize((max(1,int(lay.width*s)),max(1,int(lay.height*s))),Image.BILINEAR)
    if a<1:
        lay=lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a)))
    img.alpha_composite(lay,(int(cx-lay.width/2),int(cy-lay.height/2)))
def tx(img,t,t0,s,size,cx,cy,fill=INK,t1=None,maxw=None):
    d=t-t0
    if d<0: return
    a=ease(d/0.25); sc=0.8+0.2*back(d/0.4)
    if t1 is not None and t>t1: a*=max(0,1-(t-t1)/0.25)
    L=TL(s,size,fill)
    if L.width>(maxw or 920): sc*=(maxw or 920)/L.width
    place(img,L,cx,cy,sc,a)
def card(img,t,t0,cx,cy,w,h,fill=SOFT,edge=OR,t1=None):
    d=t-t0
    if d<0: return False
    a=ease(d/0.25); sc=0.85+0.15*back(d/0.4)
    if t1 is not None and t>t1: a*=max(0,1-(t-t1)/0.25)
    k=2; im=Image.new('RGBA',(w*k,h*k),(0,0,0,0)); dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((0,0,w*k-1,h*k-1),radius=36*k,fill=fill+(255,))
    if edge: dr.rounded_rectangle((0,0,24*k,h*k-1),radius=12*k,fill=edge+(255,))
    place(img,im.resize((w,h),Image.LANCZOS),cx,cy,sc,a); return True
def arrow(img,t,t0,cx,cy,up,col,size=90):
    d=t-t0
    if d<0: return
    a=ease(d/0.25); sc=0.7+0.3*back(d/0.4)
    k=2; im=Image.new('RGBA',(size*k,size*k),(0,0,0,0)); dr=ImageDraw.Draw(im); u=size*k
    pts=[(u*.5,u*.08),(u*.92,u*.5),(u*.65,u*.5),(u*.65,u*.92),(u*.35,u*.92),(u*.35,u*.5),(u*.08,u*.5)]
    if not up: pts=[(x,u-y) for x,y in pts]
    dr.polygon(pts,fill=col+(255,)); place(img,im.resize((size,size),Image.LANCZOS),cx,cy,sc,a)
def bar(img,t,env):
    d=ImageDraw.Draw(img); d.rectangle((0,0,W,10),fill=SOFT); d.rectangle((0,0,int(W*t/DUR),10),fill=OR)
    r=int(26+30*env); cx,cy=W//2,1790
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=OR+(255,))
def pill(img,s,cy):
    f=F(34); w=int(f.getlength(s))+70; d=ImageDraw.Draw(img)
    d.rounded_rectangle((W//2-w//2,cy-34,W//2+w//2,cy+34),radius=34,fill=INK)
    d.text((W//2,cy),s,font=f,fill=CREAM,anchor='mm')
EN=np.load('env.npy'); DUR=len(EN)/FPS
def _draw(t):
    img=Image.new('RGBA',(W,H),CREAM+(255,)); d=ImageDraw.Draw(img)
    pill(img,'MARKET UPDATE  ·  GOLD + BTC',120)
    # S1
    if t<4.05:
        tx(img,t,0.1,'GOLD',230,W//2,640,OR,3.6); tx(img,t,0.6,'+',150,W//2,860,INK,3.6)
        tx(img,t,1.1,'BITCOIN',190,W//2,1070,INK,3.6); tx(img,t,2.0,'Aaj ki baat',60,W//2,1300,GRY,3.6)
        arrow(img,t,2.4,300,1500,False,RED,110); arrow(img,t,2.6,780,1500,False,RED,110)
    elif t<8.2:
        tx(img,t,4.1,'GOLD KYUN',150,W//2,450,INK,8.0); tx(img,t,4.25,'GIR RAHA HAI?',150,W//2,620,OR,8.0)
        if card(img,t,5.75,W//2,1060,900,360,t1=8.0):
            tx(img,t,5.9,'SABSE BADI WAJAH',50,W//2,960,GRY,8.0); tx(img,t,6.2,'INTEREST RATE',110,W//2,1080,INK,8.0)
        arrow(img,t,6.6,W//2,1330,True,RED,120)
    elif t<21.55:
        tx(img,t,8.1,'KAISE?',130,W//2,330,OR)
        steps=[(8.3,'Mehngai + High Rates',INK),(10.2,'Bond Yield ↑',INK),(12.0,'Dollar Mazboot ↑',INK),(14.0,'GOLD ↓',RED)]
        for i,(t0,s,c) in enumerate(steps):
            y=560+i*210
            if card(img,t,t0,W//2,y,880,150,edge=(RED if c==RED else OR)): tx(img,t,t0+0.1,s,64,W//2+10,y,c)
            if i<3: tx(img,t,t0+0.5,'▼',40,W//2,y+100,OR)
        if card(img,t,14.0,W//2,1530,900,260,t1=17.6):
            tx(img,t,14.1,'Gold sood nahi deta',66,W//2+10,1490,INK,17.6); tx(img,t,15.7,'= koi interest nahi = pressure',50,W//2+10,1580,GRY,17.6)
        if card(img,t,17.7,W//2,1530,900,260,edge=RED):
            tx(img,t,17.8,'Haal ki unchai se',66,W//2+10,1490,INK); tx(img,t,19.95,'kaafi neeche aa chuka',66,W//2+10,1580,RED)
    elif t<26.15:
        tx(img,t,21.6,'RECOVERY',170,W//2,640,INK,26.0); tx(img,t,21.7,'KAB?',230,W//2,880,OR,26.0)
        if card(img,t,23.3,W//2,1250,820,200,edge=RED,t1=26.0): tx(img,t,23.4,'Koi guarantee nahi',72,W//2+10,1250,RED,26.0)
    elif t<39.45:
        tx(img,t,26.1,'4 CONDITIONS',110,W//2,300,OR)
        cs=[(26.3,'1','Mehngai KAM ho'),(28.4,'2','Rate hike ka darr khatam'),(31.0,'3','Dollar KAMZOR ho'),(33.3,'4','Real yield GIRE')]
        for i,(t0,n,s) in enumerate(cs):
            y=520+i*220
            if card(img,t,t0,W//2,y,900,170):
                tx(img,t,t0+0.1,n,100,190,y,OR); tx(img,t,t0+0.15,s,52,W//2+80,y,INK)
        if card(img,t,35.6,W//2,1500,920,330,fill=OR,edge=INK):
            tx(img,t,35.8,'Sab EK SAATH ho to',58,W//2+10,1420,WH); tx(img,t,36.3,'GOLD wapas mazboot',74,W//2+10,1510,WH); tx(img,t,36.8,'ho sakta hai',74,W//2+10,1600,WH)
    elif t<54.9:
        tx(img,t,39.5,'BITCOIN',190,W//2,330,OR)
        tx(img,t,40.0,'bhi kaafi neeche',70,W//2,470,GRY)
        if card(img,t,42.7,W//2,780,900,300):
            tx(img,t,42.9,'4 DEC  ·  LAGBHAG',46,W//2+10,700,GRY); tx(img,t,43.1,'$51,000',170,W//2+10,830,INK)
        if card(img,t,48.2,W//2,1110,900,230,edge=RED):
            tx(img,t,48.35,'-33% in 1 mahina',80,W//2+10,1110,RED)
        if card(img,t,51.1,W//2,1380,900,260,edge=RED):
            tx(img,t,51.2,'50-din average se neeche',58,W//2+10,1330,INK); tx(img,t,53.2,'trend abhi kamzor',66,W//2+10,1430,RED)
        tx(img,t,43.5,'Source: Fortune, Journalarta',32,W//2,1600,GRY)
    elif t<60.2:
        tx(img,t,54.9,'SIRF EDUCATION',130,W//2,700,OR)
        tx(img,t,56.4,'Trading / investment',70,W//2,920,INK); tx(img,t,56.6,'advice nahi',70,W//2,1020,INK)
        tx(img,t,58.6,'Apna risk khud samjhein',56,W//2,1260,GRY)
    else:
        tx(img,t,60.25,'FOLLOW KARO',150,W//2,720,INK); tx(img,t,60.4,'CHART BENDER FX',100,W//2,930,OR)
        tx(img,t,60.8,'@chartbendfx',60,W//2,1100,GRY)
    bar(img,t,float(EN[min(int(t*FPS),len(EN)-1)]))
    return img.convert('RGB')
def frame(t):
    src=_draw(t); out=Image.new('RGB',(W,H),CREAM)
    c=src.crop((0,60,W,1860)).resize((821,1368),Image.LANCZOS); out.paste(c,(130,266))
    d=ImageDraw.Draw(out); d.rectangle((0,0,W,10),fill=SOFT); d.rectangle((0,0,int(W*t/DUR),10),fill=OR)
    return out
if __name__=='__main__':
    if sys.argv[1]=='still':
        for t in map(float,sys.argv[2:]): frame(t).save(f'st_{t}.png')
    else:
        n=int(DUR*FPS)
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice.mp3','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','gold_btc.mp4'],stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
