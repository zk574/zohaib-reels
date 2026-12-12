T="""Price 0.0 .32;ko .4 .48;pichle .56 .88;20, 1.04 1.52;40 1.68 2.16;aur 2.32 2.56;60 2.72 2.96;din 3.04 3.12;ka 3.2 3.28;data 3.48 3.68;yaad 3.92 4.08;hota 4.16 4.32;hai? 4.4 4.72;~ 4.76 5.5;Ye 5.52 5.68;hai 5.76 5.92;ICT 6.08 6.56;ka 6.64 6.8;IPDA 6.96 7.6;Data 7.92 8.16;Range. 8.24 8.72;IPDA 8.88 9.36;matlab 9.44 9.76;Interbank 10.08 10.64;Price 10.8 11.12;Delivery 11.2 11.6;Algorithm. 11.68 12.48;ICT 12.64 13.0;ke 13.04 13.12;mutabiq 13.2 13.68;price 13.84 14.16;apne 14.24 14.48;pichle 14.56 14.88;20, 15.04 15.6;40 15.64 16.08;aur 16.24 16.48;60 16.52 16.72;dinon 16.8 17.04;ke 17.12 17.2;highs 17.36 17.68;aur 17.84 17.92;lows 18.08 18.32;ko 18.4 18.48;target 18.64 18.96;karti 19.0 19.2;hai. 19.28 19.68;Matlab? 19.76 20.2;Chart 20.32 20.56;pe 20.64 20.8;pichle 20.96 21.28;20 21.44 21.6;din 21.68 21.84;ka 21.92 22.0;sab 22.24 22.4;se 22.48 22.56;bada 22.72 22.96;high 23.04 23.28;aur 23.44 23.52;low 23.68 23.84;mark 23.96 24.08;karo. 24.12 24.48;Phir 24.52 24.64;40 24.72 25.067;din 25.12 25.2;ka, 25.28 25.56;aur 25.68 25.8;phir 25.84 26.16;60 26.24 26.4;din 26.48 26.6;ka. 26.64 26.96;Ye 27.12 27.2;levels 27.28 27.68;bade 27.92 28.16;liquidity 28.24 28.72;pools 28.8 29.04;hote 29.12 29.32;hain. 29.36 29.6;Price 29.68 30.0;aksar 30.08 30.56;inme 30.72 31.0;se 31.04 31.12;kisi 31.2 31.44;ek 31.6 31.76;ki 31.84 31.92;taraf 32.0 32.16;jaati 32.24 32.48;hai. 32.56 32.72;Use 32.96 33.12;kaise 33.2 33.48;karein? 33.52 34.0;Daily 34.04 34.32;chart 34.4 34.64;kholo, 34.68 35.12;teeno 35.16 35.36;ranges 35.44 35.84;ke 35.92 36.0;highs 36.08 36.4;aur 36.56 36.72;lows 36.8 37.04;mark 37.12 37.28;karo. 37.36 37.76;Dekho 37.8 38.08;price 38.24 38.56;kis 38.72 38.88;level 38.96 39.2;ke 39.28 39.36;sab 39.52 39.68;se 39.76 39.84;kareeb 39.88 40.16;hai. 40.24 40.56;Daily 40.72 40.88;bias 40.96 41.36;usi 41.48 41.6;taraf 41.68 41.92;rakho, 41.96 42.4;aur 42.44 42.48;entry 42.64 43.04;chhote 43.28 43.52;timeframe 43.6 44.0;pe 44.08 44.16;lo. 44.24 44.48;Yaad 44.56 44.72;rakho, 44.8 45.28;ye 45.36 45.44;bias 45.6 45.92;dene 45.96 46.16;ka 46.2 46.24;tool 46.32 46.48;hai, 46.56 46.88;entry 47.04 47.2;ka 47.28 47.36;signal 47.52 47.84;nahi. 47.92 48.32;~ 48.36 48.94;Samajh 48.96 49.24;aaya? 49.28 49.68;Comment 49.8 49.92;mein 50.0 50.12;likho, 50.16 50.64;IPDA. 50.72 51.68;Follow 51.84 52.0;karo, 52.04 52.48;Chart 52.6 52.72;Bender 52.8 53.12;FX. 53.28 53.92"""
rows=[r.split(' ') for r in T.split(';')]
ROM=[r[0] for r in rows]; ST=[float(r[1]) for r in rows]; EN=[float(r[2]) for r in rows]
PH=["Price ko pichle 20, 40 aur 60 din ka data yaad hota hai?","~","Ye hai ICT ka IPDA Data Range.","IPDA matlab Interbank Price Delivery Algorithm.","ICT ke mutabiq price apne pichle 20, 40 aur 60 dinon ke highs aur lows ko target karti hai.","Matlab?","Chart pe pichle 20 din ka sab se bada high aur low mark karo.","Phir 40 din ka,","aur phir 60 din ka.","Ye levels bade liquidity pools hote hain.","Price aksar inme se kisi ek ki taraf jaati hai.","Use kaise karein?","Daily chart kholo, teeno ranges ke highs aur lows mark karo.","Dekho price kis level ke sab se kareeb hai.","Daily bias usi taraf rakho,","aur entry chhote timeframe pe lo.","Yaad rakho, ye bias dene ka tool hai,","entry ka signal nahi.","~","Samajh aaya?","Comment mein likho, IPDA.","Follow karo,","Chart Bender FX."]
PHS=[];n=0
for p in PH:
    PHS.append(n); n+=len(p.split())
assert n==len(ROM),(n,len(ROM))
for p,i in zip(PH,PHS): assert ' '.join(ROM[i:i+len(p.split())])==p,(p,ROM[i:i+3])
laugh=[i for i,w in enumerate(ROM) if w=='~']
starts=[0]+[PHS[k] for k in (3,5,9,11,16,19,21)]
open('cfg.py','w').write(f"""TEMPO=1.15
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
print(len(ROM),PHS,laugh)
