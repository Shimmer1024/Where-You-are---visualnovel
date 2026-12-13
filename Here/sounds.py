"""Synthesize the effects locally. Python 3, numpy, scipy."""
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io.wavfile import write
dest=Path(__file__).parent/'game'/'fx'
dest.mkdir(exist_ok=True)
rng=np.random.default_rng(13)
rate=44100
def begin(seconds):
    global mix
    mix=np.zeros((round(seconds*rate),2))
def put(start, length, freq, strength, *, end=None, pan=0, attack=.004, decay=5, band=None, trem=0):
    k=int(start*rate)
    t=np.arange(min(len(mix)-k,int(length*rate)))/rate
    if band:
        wave=sosfilt(butter(3,band,btype='bandpass',fs=rate,output='sos'),rng.normal(size=len(t)))
        wave/=max(np.std(wave),.00001)
    else:
        wave=np.sin(2*np.pi*(t*freq+(.5*((end or freq)-freq)/length)*t*t))
    env=(1-np.exp(-t/attack))*np.exp(-decay*t/length)*np.minimum(1,(length-t)/.018)
    if trem:
        env*=1+.27*np.sin(trem*t*2*np.pi)
    mix[k:k+len(t)]+=np.outer(wave*strength*env,np.sqrt([1-pan,1+pan]))
def save(name,peak=.32):
    buf=mix/np.max(np.abs(mix))*peak
    write(dest/(name+'.wav'),rate,np.round(buf*32767).astype('<i2'))
def ring(at,freq,gain=1,pan=0):
    for partial,amp in [(1,1),(2.013,.22),(2.98,.09),(4.13,.035)]:
        put(at,1.3/partial,freq*partial,amp*gain,pan=pan)
begin(.16)
put(0,.12,750,.9,end=430)
put(.018,.09,1290,.25)
put(0,.04,0,.13,band=(800,4300))
save('tap',.19)
begin(1.6)
ring(.01,880,.72,-.25)
ring(.15,1318,.52,.25)
save('notify',.19)
begin(1.9)
for i,f in enumerate((659,830,987,1318)):
    ring(i*.145,f,.54,-.35+.23*i)
save('finish',.24)
begin(1.7)
for k in [0,.29]:
    put(k,.135,230,.51,end=75,attack=.001)
    put(k,.09,0,.25,band=(400,3400))
    put(k+.028,.1,1330,.08,end=720)
ring(.37,1480,.28,.26)
save('cat')
begin(1.45)
for i in range(23):
    put(.05+i*.036,.034,0,.2,band=(780,3200),decay=2,pan=-.3+i*.025)
put(.02,.87,290,.1,end=375,trem=28,decay=.6)
put(.91,.28,0,.15,band=(950,6300),attack=.05)
put(1.04,.09,140,.31,end=94)
save('paper')
begin(3.9)
for i in range(4):
    put(0,3.8,0,1,band=(80+i*140,730+i*530),attack=.6,decay=2.5,pan=(-1)**i*.56)
for i in range(220):
    put(rng.uniform(.03,3.5),.085,rng.uniform(720,2900),rng.uniform(.2,1.3),end=440,pan=rng.uniform(-1,1))
save('rain',.23)
begin(4.7)
for t in (0,1.67):
    put(t,2.95,0,.18,band=(60,530),attack=.43,decay=3.5,pan=-.45+t*.5)
    put(t+.45,2.28,0,.09,band=(670,4400),attack=.35,decay=4,pan=.4-t*.46)
save('surf',.28)
begin(3.8)
for f,g in [(138,.7),(184,.39),(276,.19),(414,.13),(552,.07)]:
    put(.25,2.31,f,g,end=f*.98,attack=.22,decay=1.6,trem=3)
    put(1,2.7,f,.09,end=f*.98,pan=.6,attack=.38)
put(0,3.7,0,.1,band=(80,330),attack=.4)
save('port',.26)
begin(2.4)
for i in range(16):
    put(i*.14,.17,78,.8,end=40,pan=.4-.05*i)
    put(i*.14,.13,0,.19,band=(90,460))
put(0,2.4,193,.09,end=168,trem=14,decay=.5)
save('rotor',.27)
begin(2.6)
for k,f in enumerate([523,659,784,523]):
    ring(.37*k,f,.66,.15*k-.3)
save('bell',.2)
begin(1.6)
for i in range(5):
    at=i*.31
    put(at,.24,140,.56,end=77,pan=(-1)**i*.43)
    put(at+.05,.16,0,.19,band=(250,2200),pan=(-1)**i*.43)
save('steps',.25)
begin(2.8)
put(0,2.8,0,.04,band=(130,4300),attack=.23,decay=1.8)
for i in range(38):
    put(rng.uniform(.1,2.5),.012,0,rng.uniform(.05,.27),band=(90,5400),attack=.0003,pan=rng.uniform(-1,1))
for i in range(3):
    put(i*.78,.09,190,.27,end=86)
save('vinyl',.23)
begin(1.95)
for i in range(15):
    at=.04+i*.048+.0028*i*i
    f=rng.uniform(1020,2400)
    for partial in (1,1.42,2.31):
        put(at,.42,f*partial,.27/partial,pan=.7-i*.095,attack=.0006,decay=7)
    put(at,.033,0,.17,band=(1300,5500))
save('coins',.22)
begin(2.64)
for step in range(16):
    at=step*.15
    if step%4==0:
        put(at,.26,160,.86,end=34,decay=6)
        put(at,.086,55,.34,end=48)
    if step in (4,12,14,15):
        put(at,.20,0,.11,band=(620,5200),pan=-.19)
        put(at,.12,223,.39,end=140)
    if step%2==0 or step in (7,15):
        put(at,.13,0,.054,band=(6200,14500),pan=.26)
put(2.42,.21,130,.77,end=55)
save('drums',.31)
begin(1.45)
for i in (0,.42):
    put(i,.32,126,.46,end=114,attack=.037,decay=1.9,trem=19)
    put(i,.32,251,.14,end=230,attack=.037,decay=2,trem=19)
    put(i,.27,0,.066,band=(135,410),attack=.056)
save('buzz',.27)
begin(1.52)
for k in range(9):
    t=k*.11+rng.uniform(0,.04)
    for p in [0,.037]:
        put(t+p,.048,0,.21,band=(680,3600),pan=.3-k*.075)
        put(t+p,.058,380+200*rng.random(),.35,end=180)
save('keys',.2)

