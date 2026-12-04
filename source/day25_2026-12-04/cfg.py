import json
TEMPO=1.15
FPS=30
W,H=1080,1920
ST=[0.0,0.48,0.8,1.04,1.227,1.48,1.84,2.24,2.56,2.76,2.92,3.44,3.6,3.92,4.2,4.56,4.827,5.04,5.52,5.84,6.16,6.56,7.28,7.96,8.72,9.36,9.68,10.0,10.48,10.8,11.04,11.44,11.68,12.0,12.24,12.68,12.907,13.28,13.68,13.92,14.2,14.44,15.04,15.28,15.6,15.92,16.12,16.48,16.72,17.2,17.44,17.92,18.24,18.64,18.76,19.0,19.28,19.52,20.08,20.32,20.72,21.04,21.36,21.6,22.08,22.44,22.76,23.04,23.2,23.44,23.68,23.92,24.32,24.48,25.0,25.76,26.12,26.48,26.8,27.04,27.44,28.16,28.48,28.8,29.12,29.6,29.76,30.267,30.56,31.12,31.28,31.6,31.92,32.187,32.72,32.96,33.36,34.04,34.24,34.48,34.72,34.96,35.56,36.48,36.72,36.88,37.44,38.2,38.36,38.88,39.04,39.333]
EN=[0.4,0.72,0.96,1.12,1.44,1.68,2.16,2.48,2.64,2.88,3.36,3.52,3.84,4.16,4.48,4.8,4.96,5.44,5.76,6.08,6.32,7.12,7.92,8.64,9.28,9.6,9.92,10.32,10.72,11.0,11.36,11.64,11.973,12.2,12.64,12.88,13.2,13.6,13.88,14.16,14.4,14.8,15.2,15.52,15.84,16.08,16.4,16.68,17.12,17.36,17.84,18.16,18.56,18.72,18.96,19.2,19.44,19.92,20.24,20.64,20.96,21.2,21.52,22.0,22.32,22.56,22.96,23.12,23.36,23.6,23.84,24.24,24.4,24.96,25.6,25.92,26.32,26.72,26.96,27.36,27.92,28.4,28.72,29.04,29.52,29.68,30.24,30.48,31.04,31.2,31.52,31.84,32.08,32.64,32.88,33.28,33.92,34.16,34.4,34.64,34.88,35.52,36.32,36.64,36.8,37.12,38.08,38.32,38.8,38.96,39.28,39.68]
ST=[x/TEMPO for x in ST]
EN=[x/TEMPO for x in EN]
ROM="""Market ne ek hi candle mein bahut tezi se move kiya aur beech mein khaali jagah chhod di Isko kehte hain Liquidity Void ~ Haan wahi khaali jagah jiske baare mein sab confuse hote hain Jab price wapas aata hai to aksar wo khaali jagah ko bharne aata hai Yani void ek magnet ki tarah kaam karta hai Smart money yahan se entry dhoondhti hai jab price us zone ko touch kare aur rejection dikhaye Stop loss void ke doosri taraf Target agla swing high ya low Dhyan rahe har void trade nahi hota Sirf strong displacement ke baad wala void dekho ~ Comment mein likho VOID Follow karo kal milte hain""".split()
assert len(ROM)==len(ST)==len(EN)==112,(len(ROM),len(ST),len(EN))
LAUGH=[23,102]
SCENE_STARTS=[0,14,35,49,58,75,87,103]
END=EN[-1]+0.7
