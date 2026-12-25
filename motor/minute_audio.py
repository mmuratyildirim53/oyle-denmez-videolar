# 004 music: 120 bpm toy-box groove in F. Every comic panel brings its own instrument; all of them stop dead at 1:00, then a slow warm glide for the Earth reveal.
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from lines import L
SR=48000;rng=np.random.default_rng(44);T0=L['minute']['T0'];dur=T0+83.6;N=int(dur*SR);t=np.arange(N)/SR
f_=lambda x,a,k='low',o=2:sosfilt(butter(o,a,k,fs=SR,output='sos'),x)
mu=np.zeros(N);fx=np.zeros(N);wet=np.zeros(N)
def add(m,at,y,g=1):
  p=int(at*SR);q=min(N,p+len(y))
  if 0<=p<N:m[p:q]+=g*y[:q-p]
u=lambda d:np.arange(int(d*SR))/SR
hz=lambda n:440*2**((n-69)/12);S=lambda f,v:np.sin(2*np.pi*f*v);nz=lambda v:rng.normal(size=len(v))
def mar(n,d=.35):v=u(d);f=hz(n);return (S(f,v)+.35*S(3.9*f,v)*np.exp(-v*30))*np.exp(-v*11)
def glk(n):v=u(1.);f=hz(n);return (S(f,v)+.4*S(2.76*f,v)*np.exp(-v*9))*np.exp(-v*6)
def piz(n):v=u(.3);f=hz(n);return sum(S(f*k,v)/k*np.exp(-v*(9+4*k)) for k in range(1,6))
def bass(n):v=u(.42);f=hz(n);return np.tanh(1.6*(S(f,v)+.3*S(2*f,v)))*np.exp(-v*5)*np.clip(v/.006,0,1)
def brs(n,d):v=u(d);f=hz(n);return f_(sum(np.sin(2*np.pi*f*k*v+.3*np.sin(2*np.pi*5*v))/k for k in range(1,8)),2600)*np.clip(v/.03,0,1)*np.clip((d-v)/.08,0,1)
def voc(n,d=.22):v=u(d);f=hz(n)*(1+.02*np.exp(-v*30));y=sum(S(f*k,v)/k for k in range(1,12));return (f_(y,[700,1100],'band')+.6*f_(y,[1700,2300],'band'))*np.clip(v/.02,0,1)*np.clip((d-v)/.06,0,1)*2
ch=[(53,57,60),(50,53,57),(46,50,53),(48,52,55)]  # F Dm Bb C
v=u(.28);kick=np.sin(2*np.pi*(48*v+4.5*(1-np.exp(-v*32))))*np.exp(-v*11);v=u(.16);snp=f_(nz(v),[1200,5200],'band')*np.exp(-v*30);v=u(.05);shk=f_(nz(v),6000,'high')*np.exp(-v*70)
mel=[77,81,84,81,79,77,74,72,77,81,86,84,81,79,77,79]
# intro: marimba vamp, then an empty-page tick
for i in range(15):
  at=T0-7.5+i*.5;c=ch[(i//4)%4]
  for k in range(2):add(wet,at+k*.25,mar(c[(i+k)%3]+12),.20)
  if i%2==0:add(mu,at,kick,.45)
for i in range(120):
  at=T0+i*.5;s=i/2;c=ch[(i//8)%4]
  add(mu,at,kick,.75 if i%2==0 or s>16 else .0)
  if i%2:add(mu,at,snp,.30)
  if i%4 in(0,3):add(mu,at+(0 if i%4==0 else .25),bass(c[0]-12),.34)
  add(wet,at+.25,piz(c[1]+12),.12);add(wet,at+.25,piz(c[2]+12),.10)
  if s>=7:[add(mu,at+q*.125,shk,.10 if q%2 else .05) for q in range(4)]            # hummingbird shaker
  if s>=16 and i%2==0:add(wet,at+.0,glk(mel[(i//2)%16]+12),.10)                      # dust glockenspiel
  if s>=22:[add(wet,at+q*.125,mar(c[(i*4+q)%3]+24,.2),.07) for q in range(4)]        # rain
  if s>=28:add(mu,at+.25,bass(c[0]),.15)                                             # river
  if s>=33.5 and i%4==2:add(wet,at,voc(c[2]+12),.16);add(wet,at+.25,voc(c[1]+12),.12) if False else None
  if s>=39:add(wet,at+.125*(i%3),mar(mel[(i*3)%16],.25),.14)                         # cells
  if s>=47.5 and i%8 in(0,3):[add(wet,at,brs(n+12,.34),.055) for n in c]             # sun brass
for i in range(61):v=u(.05);add(fx,T0+i,S(1800 if i%2 else 1400,v)*np.exp(-v*90),.10 if i<50 else .28)
# panel slams
def slam(at,g=.55):v=u(.35);add(fx,at,f_(nz(v),[250,3500],'band')*np.exp(-v*16)+.9*S(90,v)*np.exp(-v*14),g)
def swp(at,d,a,z,g):v=u(d);add(fx,at,f_(nz(v),[a,z],'band')*np.sin(np.pi*v/d)**2,g)
for a,b in((.05,6.35),(7.,15.4),(16.05,21.2),(21.85,27.),(27.65,32.6),(33.25,38.2),(38.85,43.75),(47.4,53.4)):slam(T0+a+.05);swp(T0+b,.45,500,5000,.30)
for i in range(9):v=u(.12);add(fx,3.35+.05*i+.1,f_(nz(v),[800,5000],'band')*np.exp(-v*45),.22)
# scene sounds
for q in np.sort(rng.uniform(.3,6.3,46)):v=u(.09);add(fx,T0+q,f_(nz(v),2500,'high')*np.exp(-v*55),.16*rng.uniform(.4,1))
v=u(2.2);add(fx,T0+.15,f_(nz(v),160)*np.exp(-v*2)*2.5,.5)
for q in np.arange(7.3,13.9,.05):v=u(.03);add(fx,T0+q,S(300,v)*np.exp(-v*130),.10)
for b in(14.2,44.2):
  for d,g in((0,1),(.30,.7)):v=u(.7);add(fx,T0+b+d,np.sin(2*np.pi*(44*v+3*(1-np.exp(-v*20))))*np.exp(-v*6)+.35*S(88,v)*np.exp(-v*9),1.15*g)
for q in np.sort(rng.uniform(16.3,21.2,16)):add(wet,T0+q,glk(rng.choice([89,93,96,98])),.05)
v=u(5.4);add(fx,T0+21.9,f_(nz(v),[1500,8000],'band')*np.clip(v/.4,0,1)*np.clip((5.4-v)/.8,0,1),.13)
v=u(5.2);add(fx,T0+27.7,f_(nz(v),[200,1500],'band')*np.clip(v/.3,0,1)*np.clip((5.2-v)/.7,0,1)*(1+.4*S(1.,v)),.30)
for i in range(139,163):add(fx,T0+(i+1)/4.1828,voc(rng.choice([72,74,77,79]),.16),.10)
for q in np.sort(rng.uniform(39.,43.8,26)):v=u(.06);add(fx,T0+q,S(500+900*v/.06,v)*np.sin(np.pi*v/.06),.13)
v=u(5.8);add(fx,T0+47.5,(S(220,v)+S(277,v)+S(330,v))*np.clip(v/5.8,0,1)**1.5*np.clip((5.8-v)/.2,0,1),.035)
v=u(6);add(fx,T0+54,f_(nz(v),[700,6000],'band')*(v/6)**3,.30)
# stop dead
g=np.where((t>T0+60.0)&(t<T0+60.02),0,1.);v=u(1.6);add(fx,T0+60,S(1200,v)*np.exp(-v*5)+.6*S(2410,v)*np.exp(-v*7),.30);slam(T0+60,.8)
for i,a in enumerate((61.5,63.9,66.7)):slam(T0+a+.05,.3);[add(wet,T0+a+.1+k*.08,mar(n+12),.2) for k,n in enumerate(ch[(0,2,3)[i]])]
for i in range(16):add(mu,T0+61.5+i*.5,bass((41,46,48)[min(2,int(i*.5/2.6))]),.16)
# reveal: glide up, then slow swinging chords
v=u(1.0);add(fx,T0+69.9,np.sin(2*np.pi*np.cumsum(180+700*v**2)/SR)*np.sin(np.pi*v)**2,.14);swp(T0+69.8,1.1,300,4000,.5)
rv=T0+71.5
for i,(c,l) in enumerate((((41,53,57,60,64),3.4),((46,53,58,62,65),3.4),((48,52,55,60,67),3.0),((41,53,57,60,69),2.6))):
  at=rv+sum((3.4,3.4,3.0,2.6)[:i]);v=u(l+.9);e=np.clip(v/.35,0,1)*np.clip((l+.9-v)/.9,0,1)
  for n in c:add(wet,at,e*(S(hz(n),v)+.3*S(2*hz(n)*1.002,v)+.15*S(3*hz(n),v)),.075)
  for k in range(int(l/.5)):add(wet,at+k*.5,glk(c[1+(k*2)%4]+24),.07)
v=u(12);add(fx,T0+71,f_(nz(v),[200,900],'band')*(.7+.3*S(.35,v))*np.clip(v/1,0,1)*np.clip((12-v)/1.5,0,1),.16)
slam(T0+78.25,.35);v=u(.95);add(fx,T0+78.45,S(500,v*(1+v*.5))*np.sin(np.pi*v/.95)**2,.06);add(fx,T0+79.45,glk(89),.25);swp(T0+81.15,.4,500,5000,.25)
for k,n in enumerate((77,81,84,89)):add(wet,T0+82.6+k*.07,mar(n,.5),.2)
ir=rng.normal(size=int(1.1*SR))*np.exp(-np.arange(int(1.1*SR))/SR*5);ir/=np.sqrt((ir**2).sum());m=mu+wet+.18*fftconvolve(wet,ir)[:N]+fx
vo,_=sf.read('minute_vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo/=abs(vo).max()
env=f_(np.clip(abs(vo)*6,0,1),4);m/=np.percentile(abs(m),99.8);bed=m*.44*(1-.62*np.clip(env*1.6,0,1));out=(vo*.85+bed)*np.clip((dur-t)/.3,0,1)
sf.write('minute_mix.wav',np.tanh(out*1.1)*.9,SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);s=abs(vo)>.05;print('voice',r(vo[s]*.85),'bed under voice',r(bed[s]),'bed peak',abs(bed).max())
for a in range(0,int(dur),6):print(a,round(r(bed[a*SR:(a+6)*SR]),1),end=' | ')
