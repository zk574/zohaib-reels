import re,itertools,subprocess,json
PH=["Weekend ke baad chart khula, aur price ne gap chhod diya?","~","Ye hai New Week Opening Gap.","NWOG kya hota hai?","Ye Friday ke close aur naye hafte ke open ke beech ka gap hota hai.","Is gap ke teen level yaad rakho.","Upar ka kinara,","neeche ka kinara,","aur beech ka hissa, jise 50 percent kehte hain.","Price aksar hafte ke dauran is gap par wapas aati hai","aur reaction deti hai.","Use kaise karein?","Pehle Friday ka close aur Sunday ka open mark karo.","Phir dekho price gap ke upar hai ya neeche.","Agar price gap ke 50 percent par reject ho,","to wahan entry ke liye confirmation dekho,","aur stop loss gap ke bahar rakho.","Yaad rakho, har gap kaam nahi karta,","bade level ke saath ho to behtar hai.","~","Samajh aaya?","Comment mein likho, NWOG.","Follow karo,","Chart Bender FX."]
import subprocess as _sp
DUR=float(_sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice.mp3'],capture_output=True,text=True).stdout)
out=subprocess.run(['ffmpeg','-i','voice.mp3','-af','silencedetect=noise=-28dB:d=0.1','-f','null','-'],capture_output=True,text=True).stderr
nums=[float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)',out)]
sil=list(zip(nums[0::2],nums[1::2]))
import numpy as np
n=len(PH)
def wt(p): return 14 if p=='~' else sum(len(w)+1.5 for w in p.split())
W=[wt(p) for p in PH]
g=0.05; T=int(DUR/g)+1
ins=np.zeros(T,bool)
for a_,b_ in sil:
    ins[int(round(a_/g)):int(round(b_/g))+1]=True
r=(DUR-0.22*(n-1))/sum(W)
INF=1e18
f=np.full((n,T),INF); bp=np.zeros((n,T),int)
tt=np.arange(T)*g
for j in range(T):
    pred=W[0]*r
    f[0,j]=(tt[j]-pred)**2/(pred+0.3)+(0 if ins[j] else 1.5)
for k in range(1,n-1):
    pred=W[k]*r
    for j in range(1,T):
        d=tt[j]-tt[:j]-0.22
        c=f[k-1,:j]+(d-pred)**2/(pred+0.3)
        c=np.where(d>0.05,c,INF)
        i=int(np.argmin(c)); f[k,j]=c[i]+(0 if ins[j] else 1.5); bp[k,j]=i
best=INF;bj=0
for j in range(T):
    d=DUR-tt[j]-0.22; pred=W[n-1]*r
    if d<=0.05: continue
    c=f[n-2,j]+(d-pred)**2/(pred+0.3)
    if c<best: best=c;bj=j
bounds=[bj]
for k in range(n-2,0,-1): bounds.append(int(bp[k,bounds[-1]]))
bounds=bounds[::-1]
bt=[tt[j] for j in bounds]
segs=[]; prev=0.0
for k in range(n):
    e=bt[k] if k<n-1 else DUR
    segs.append((prev,e)); prev=e+0.22
ST=[];EN=[];ROM=[];PHS=[]
for p,(s,e) in zip(PH,segs):
    ws=p.split(); PHS.append(len(ROM))
    ww=[len(w)+1.5 for w in ws]; tot=sum(ww); t=s
    for w,x in zip(ws,ww):
        d=(e-s)*x/tot; ST.append(round(float(t),3)); EN.append(round(float(t+d*0.92),3)); ROM.append(w); t+=d
print(len(ROM),[ (p[:12],round(s,2),round(e,2)) for p,(s,e) in zip(PH,segs)])
laugh=[i for i,w in enumerate(ROM) if w=='~']
starts=[0]+[PHS[k] for k in (3,5,9,11,17,20,22)]
open('cfg.py','w').write(f"""import json
TEMPO=1.15
FPS=30
W,H=1080,1920
_st={ST}
_en={EN}
ST=[x/TEMPO for x in _st]
EN=[x/TEMPO for x in _en]
ROM={ROM!r}
PHS={PHS}
LAUGH={laugh}
SCENE_STARTS={starts}
END=EN[-1]+0.7
""")
