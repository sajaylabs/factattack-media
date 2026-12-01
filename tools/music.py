import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR=44100; T=float(sys.argv[2]) if len(sys.argv)>2 else 25.2; out=sys.argv[1]
n=int(SR*T); t=np.arange(n)/SR; mix=np.zeros(n)
def lp(x,f): b,a=butter(2,f/(SR/2)); return lfilter(b,a,x)
def env_at(start,dur,shape):
    e=np.zeros(n); i0=int(start*SR); i1=min(n,i0+int(dur*SR)); k=np.arange(i1-i0)/SR; e[i0:i1]=shape(k); return e
# drone: D minor (D2, A2, D3, F3) saw-ish, slow swell
for f,a in [(73.42,.5),(110,.35),(146.83,.25),(174.61,.15)]:
    w=sum(np.sin(2*np.pi*f*h*t+h)/h for h in range(1,7))
    mix+=a*lp(w,900)*np.clip(t/3,0,1)
# string pad movement: Dm - Bb - F - C every ~3.15s
chords=[[146.83,174.61,220],[116.54,146.83,174.61],[174.61,220,261.63],[130.81,164.81,196]]
NS=int(T//3.2)
seg=T/NS
for k in range(NS):
    for f in chords[k%4]:
        e=env_at(k*seg,seg+0.4,lambda x:np.sin(np.pi*np.clip(x/(seg+0.4),0,1))**1.5)
        mix+=0.12*e*sum(np.sin(2*np.pi*f*h*t*(1+0.002*np.sin(2*np.pi*5*t)))/h**1.3 for h in range(1,5))
# war drums at 96 bpm
bpm=96; beat=60/bpm
def drum(st,vol,f0=110,f1=42,d=0.55):
    i0=int(st*SR); L=min(int(d*SR),n-i0)
    if L<=0: return
    k=np.arange(L)/SR; ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-k*18))/SR
    s=np.sin(ph)*np.exp(-k*6)+0.25*lp(np.random.randn(L),2500)*np.exp(-k*30)
    mix[i0:i0+L]+=vol*s
b=0; 
while b*beat<T-0.5:
    pos=b%8
    if pos in (0,3,4,6,7) and b*beat>1.0: drum(b*beat, 0.9 if pos in (0,4) else 0.55)
    b+=1
# impacts at slide changes
import os, itertools
_d=[float(x) for x in os.environ.get("DUR","2.2,4,4,4,4,4,3").split(",")]
for st in list(itertools.accumulate(_d))[:-1]:
    drum(st-0.02,1.6,140,35,1.4)
    i0=int((st-0.5)*SR); L=int(0.5*SR); k=np.arange(L)/SR
    mix[i0:i0+L]+=0.25*lp(np.random.randn(L),4000)*(k/0.5)**3  # riser whoosh
drum(0.05,1.6,140,35,1.6)
mix*=np.clip((T-t)/1.5,0,1)  # fade out
mix=mix/np.max(np.abs(mix))*0.6
st=np.stack([mix,np.roll(mix,180)],1)
wavfile.write(out,SR,(st*32767).astype(np.int16))
print("ok")
