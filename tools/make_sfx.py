import numpy as np, wave, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "project", "game", "audio")
os.makedirs(OUT, exist_ok=True)
SR = 44100

def save(name, data):
    data = np.clip(data, -1, 1)
    pcm = (data * 32767).astype(np.int16)
    with wave.open(os.path.join(OUT, name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())

def env(n, a=0.01, d=0.2, s=0.7, r=0.3):
    total = int(n)
    e = np.ones(total)
    ai = max(1, int(total*a)); di = max(1, int(total*d)); ri = max(1, int(total*r))
    e[:ai] = np.linspace(0,1,ai)
    e[ai:ai+di] = np.linspace(1,0.7,di)
    e[-ri:] = np.linspace(e[-ri],0,ri)
    return e

# heartbeat
t = np.arange(int(SR*1.35))/SR
heart = np.zeros_like(t)
for start, amp in [(0.02,0.55),(0.34,0.38)]:
    tt = t - start
    m = tt >= 0
    thump = np.sin(2*np.pi*52*tt[m]) * np.exp(-tt[m]*13) * amp
    # low-pass-ish
    heart[m] += thump
    heart[m] += 0.18*np.sin(2*np.pi*104*tt[m]) * np.exp(-tt[m]*18)
# soft sparkle
for f, a in [(1046,0.06),(1568,0.04)]:
    heart += a*np.sin(2*np.pi*f*t)*np.exp(-t*3.5)
save("sfx_heart.wav", heart*0.8)

# click
t = np.arange(int(SR*0.08))/SR
click = np.sin(2*np.pi*1200*t)*np.exp(-t*90)*0.25
save("sfx_click.wav", click)

# school bell
t = np.arange(int(SR*1.8))/SR
bell = np.zeros_like(t)
for f, a in [(880,0.32),(1320,0.18),(1760,0.08)]:
    bell += a*np.sin(2*np.pi*f*t)*np.exp(-t*2.2)
bell *= env(len(t), 0.005, 0.1, 0.5, 0.3)
save("sfx_bell.wav", bell*0.7)

# page turn (soft noise sweep)
rng=np.random.default_rng(5)
t=np.arange(int(SR*0.35))/SR
noise=rng.normal(0,0.12,len(t))
noise*=np.exp(-((t-0.16)/0.07)**2)
save("sfx_page.wav", noise*0.6)
print("sfx done")
