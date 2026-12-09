import re,itertools,subprocess,json
PH=["Price ko kahan jana hai?","~","Liquidity ki taraf.","Aaj Buy-side aur Sell-side liquidity.","Buy-side liquidity kya hai?","Ye wo stop loss aur buy orders hain jo purane highs ke upar rakhe hote hain.","Sell-side liquidity?","Ye wo orders hain jo purane lows ke neeche rakhe hote hain.","Bade players ko apni position ke liye orders chahiye hote hain.","Isi liye price aksar in levels tak jaati hai,","orders uthati hai,","aur phir palat jaati hai.","Use kaise karein?","Pehle chart pe purane highs aur lows mark karo.","Phir dekho price kis taraf zyada paas hai.","Wahi taraf aksar pehle target banti hai.","Aur jab liquidity le li jaye,","to reversal setup ka intezar karo,","jaise CISD ya order block.","Yaad rakho,","level todna akeli entry ka signal nahi hai.","~","Samajh aaya?","Comment mein likho, LIQUIDITY.","Follow karo,","Chart Bender FX."]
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
starts=[0]+[PHS[k] for k in (4,6,8,12,16,19,22,24)]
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
