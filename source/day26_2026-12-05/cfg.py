import json
TEMPO=1.15
FPS=30
W,H=1080,1920
_st=[0.0,1.12,1.68,2.4,2.64,2.96,3.12,3.92,4.28,4.64,4.88,5.28,5.44,5.64,5.92,6.32,6.44,6.72,7.04,7.24,7.36,7.68,8.08,8.24,8.4,8.8,9.2,9.68,10.12,10.4,10.68,11.36,11.64,12.373,12.64,13.12,13.52,13.68,14.0,14.4,15.04,15.44,15.68,16.04,16.32,16.64,16.8,17.04,17.48,17.76,18.16,18.52,18.72,19.12,19.36,19.6,19.88,20.16,20.6,20.96,21.28,22.6,22.96,23.2,23.52,23.76,24.32,24.76,25.08,25.52,26.0,26.16,26.48,26.72,26.96,27.52,27.76,28.16,28.4,28.88,29.12,29.44,30.16,30.56,30.88,31.44,32.0,32.24,32.56,33.04,33.28,33.72,33.92,34.08,34.48,34.72,35.04,35.36,35.76,36.44,36.64,36.8,37.28,38.52,38.72,39.28,39.44,39.733]
_en=[1.0,1.627,2.32,2.48,2.88,3.04,3.76,4.08,4.48,4.8,5.2,5.4,5.6,5.84,6.24,6.4,6.48,6.88,7.2,7.32,7.6,7.92,8.16,8.32,8.72,9.12,9.6,9.92,10.32,10.64,11.12,11.6,12.32,12.56,12.96,13.44,13.6,13.84,14.32,14.96,15.2,15.6,16.0,16.24,16.48,16.72,16.88,17.44,17.52,18.08,18.4,18.64,19.04,19.28,19.44,19.84,20.08,20.56,20.88,21.04,22.4,22.8,23.12,23.44,23.68,24.24,24.64,24.88,25.28,25.92,26.08,26.4,26.56,26.88,27.36,27.68,28.0,28.32,28.8,28.96,29.36,29.92,30.4,30.8,31.36,31.92,32.08,32.48,32.96,33.12,33.6,33.84,34.0,34.4,34.64,34.96,35.28,35.68,36.32,36.56,36.72,37.04,38.4,38.64,39.2,39.36,39.68,40.08]
assert len(_st)==len(_en)==108,(len(_st),len(_en))
ST=[x/TEMPO for x in _st]
EN=[x/TEMPO for x in _en]
ROM="""CISD matlab Change in State of Delivery. Jab market ek direction mein chal raha ho to wo ek state mein hota hai. Jab wo state badalta hai wahi signal hai. ~ Kaise pehchanein? Pehle dekho price ne ek pullback banaya. Phir ek candle aata hai jo us pullback ko todta hai aur opposite side par close karta hai. Yahi hai CISD. Entry us candle ke retrace par jab price wapas us open ko touch kare. Stop loss us pullback ke doosri taraf. Target agla liquidity pool. Ye Silver Bullet aur Judas swing ke saath bahut strong hota hai. ~ Comment mein likho CISD. Follow karo kal milte hain.""".split()
assert len(ROM)==108,len(ROM)
LAUGH=[30,98]
SCENE_STARTS=[0,7,22,31,40,47,58,61,75,82,87,98,103]
END=EN[-1]+0.7
