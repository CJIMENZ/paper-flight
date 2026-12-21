import wave, math, random, array
from math import sin,pi,exp,tanh
random.seed(87)
sr=24000
samples=[0.0]*(60*sr)
def mix(t,clip,vol):
    start=round(t*sr)
    for i,value in enumerate(clip[:max(0,len(samples)-start)]):
        samples[start+i]+=vol*value
def make(seconds,fn):
    return [fn(i/sr) for i in range(round(sr*seconds))]
def hz(m):return 440*2**((m-69)/12)
def note(m,seconds,attack,decay,detune):
    omega=2*pi*hz(m)
    return make(seconds,lambda t:min(1,t/attack,(seconds-t)/.18)*exp(-t*decay)*(sin(omega*t)+.46*sin((omega+detune)*t)+.24*sin(2*omega*t)+.08*sin(3*omega*t)))
kick=make(.32,lambda t:sin(2*pi*(49*t+1.8*(1-exp(-45*t))))*exp(-14*t))
def impact(f,rate):
    state=0
    out=[]
    for i in range(5200):
        t=i/sr
        state+=rate*(random.uniform(-1,1)-state)
        out.append(state*exp(-29*t)+.35*sin(2*pi*f*t)*exp(-44*t))
    return out
steps=[impact(f,r) for f,r in [(480,.7),(184,.23),(102,.9),(128,.32),(750,.8),(292,.17)]]
hat=impact(3900,.93)
for i in range(180):
    t=i/3
    mix(t+.035,steps[(i//15)%6],.32 if i%2 else .43)
    if i%3!=2:mix(t,kick,.34)
    if i>13:mix(t+1/6,hat,.068)
    if i%6==3:mix(t,hat,.19)
    root=[38,34,41,36,31,33,38,41,34,36,31,38][i//15]
    if i%15==0:
        for k in [0,7,12,19]:
            mix(t,note(root+k,5.4,1.1,.15,k*.21),.073)
    if i%3==0:mix(t,note(root,.87,.009,2.8,1),.27)
    tune=[62,69,72,74,77,76,69,65,60,62,69,72,81,79,76]
    if i%3==0 or (i>42 and i%3==2) or 90<=i<165:
        voice=note(tune[i%15]+(12 if 60<=i<90 else 0),1.35,.007,3.4,3)
        mix(t,voice,.12)
        mix(t+.5,voice,.043)
        mix(t+.99,voice,.019)
out=array.array('h',(int(30500*tanh(v)*min(1,i/900,(len(samples)-i)/28000)) for i,v in enumerate(samples)))
with wave.open('Run.wav','wb') as w:
    w.setparams((1,2,sr,0,'NONE','NONE'))
    w.writeframes(out.tobytes())
