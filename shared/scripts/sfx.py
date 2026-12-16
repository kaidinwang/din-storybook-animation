# Din 繪本動畫｜程式合成的小音效（不用下載音效檔，沒有版權問題）
# 頁面翻動 swoosh、亮晶晶 sparkle、鈴聲 bell、跳一下 pop、叫聲 chirp、小火車 toot、呼吸 breath
import numpy as np, wave
SR=44100
rng=np.random.default_rng(7)
def nf(n):
    names={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
    return 440*2**((names[n[0]]+12*(int(n[-1])+1)-69)/12)
def env(n,a=0.004,tau=0.6):
    t=np.arange(n)/SR; e=np.exp(-t/tau); k=int(a*SR); e[:k]*=np.linspace(0,1,k); return e
def musicbox(f,dur):
    n=int((dur+1.2)*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*f*t)*env(n,tau=0.7)+0.35*np.sin(2*np.pi*2*f*t)*env(n,tau=0.25)+0.12*np.sin(2*np.pi*4.17*f*t)*env(n,tau=0.08)
    return y
def pluck(f,dur,tau=0.35):
    n=int((dur+0.4)*SR); t=np.arange(n)/SR
    y=sum(np.sin(2*np.pi*f*h*t)/h**1.6 for h in (1,2,3,4))*env(n,a=0.006,tau=tau); return y
def add(buf,y,t0,g=1.0,pan=0.0):
    i=int(t0*SR); j=min(len(buf),i+len(y))
    if j<=i: return
    l=np.sqrt(0.5*(1-pan)); r=np.sqrt(0.5*(1+pan))
    buf[i:j,0]+=y[:j-i]*g*l; buf[i:j,1]+=y[:j-i]*g*r
# ---------- sfx ----------
def sweep(f0,f1,dur,tau=None):
    n=int(dur*SR); t=np.arange(n)/SR; f=np.geomspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    e=env(n,a=0.003,tau=tau or dur/3); return np.sin(ph)*e
def bell(f,dur=1.2,tau=0.5):
    n=int(dur*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/0.12))*env(n,a=0.002,tau=tau)
def chirp():
    y=np.zeros(int(0.5*SR))
    for k,s in enumerate((0,0.17)):
        c=sweep(2300,3600,0.1,0.05); c*= (0.6+0.4*np.sin(2*np.pi*45*np.arange(len(c))/SR))
        i=int(s*SR); y[i:i+len(c)]+=c
    return y
def pop():
    return sweep(950,260,0.12,0.05)
def sparkle(notes=('C7','E7','G7','C8'),gap=0.07):
    y=np.zeros(int((gap*len(notes)+1.0)*SR))
    for k,n in enumerate(notes):
        b=bell(nf(n),0.9,0.3); i=int(k*gap*SR); y[i:i+len(b)]+=b*(0.9-0.12*k)
    return y
def swoosh(dur=0.7):
    n=int(dur*SR); s=rng.standard_normal(n)
    # crude band sweep by moving-average lowpass with varying width + highpass diff
    out=np.zeros(n); a=0.0
    for i in range(n):
        cut=0.02+0.25*np.sin(np.pi*i/n); a+=cut*(s[i]-a); out[i]=a
    out=np.diff(np.concatenate([[0],out]))*3
    return out*np.sin(np.pi*np.arange(n)/n)**1.5
def toot(f=392):
    y=np.zeros(int(0.7*SR))
    for s in (0,0.28):
        n=int(0.22*SR); t=np.arange(n)/SR
        z=(np.sign(np.sin(2*np.pi*f*t))*0.3+np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*1.5*f*t))*np.minimum(1,t/0.02)*np.minimum(1,(0.22-t)/0.05)
        i=int(s*SR); y[i:i+n]+=z*0.5
    return y
def breath(dur):
    n=int(dur*SR); s=rng.standard_normal(n); out=np.zeros(n); a=0.0
    for i in range(n): a+=0.04*(s[i]-a); out[i]=a
    t=np.arange(n)/SR; e=np.clip(np.sin(2*np.pi*t/3.2),0,1)**2   # slow in-out every 3.2s
    return out*e*3
def write(path,buf):
    m=np.max(np.abs(buf))+1e-9
    y=(np.clip(buf,-1,1)*32767).astype(np.int16)
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
    print(path,'peak',round(m,3))
