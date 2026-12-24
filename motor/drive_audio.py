# 003 music: 120 bpm road-trip synth groove. Wind and low end thin out as the air does, near silence at the top.
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from lines import L
SR=48000;rng=np.random.default_rng(33);T0=L['drive']['T0'];dur=T0+81.3;N=int(dur*SR);t=np.arange(N)/SR;ct=t-T0
f_=lambda x,a,k='low',o=2:sosfilt(butter(o,a,k,fs=SR,output='sos'),x)
dr=np.zeros(N);bs=np.zeros(N);ld=np.zeros(N);fx=np.zeros(N)
def add(m,at,y,g=1):
  p=int(at*SR);q=min(N,p+len(y))
  if 0<=p<N:m[p:q]+=g*y[:q-p]
u=lambda d:np.arange(int(d*SR))/SR
saw=lambda f,v:sum(np.sin(2*np.pi*f*k*v)/k for k in range(1,9))
ch=[(57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)];hz=lambda n:440*2**((n-69)/12)  # Am F C G
b=.5
v=u(.3);kick=np.sin(2*np.pi*(50*v+5*(1-np.exp(-v*35))))*np.exp(-v*11);v=u(.2);clap=f_(rng.normal(size=len(v)),[900,5000],'band')*np.exp(-v*22);v=u(.05);hat=f_(rng.normal(size=len(v)),7000,'high')*np.exp(-v*80)
for i in range(120):
  at=T0+i*b;c=ch[(i//4)%4];lv=1 if i<96 else .8
  brk=60<=i<64 or i>=116
  if not brk:add(dr,at,kick,.85*lv)
  if i%2 and not brk and i>=8:add(dr,at,clap,.35)
  for h in(0,.25):add(dr,at+h,hat,.16 if h else .08)
  for k in range(2):v=u(.24);add(bs,at+k*.25,saw(hz(c[0]-24),v)*np.exp(-v*5)*np.clip(v/.005,0,1),.30)
  for k in range(4):v=u(.4);n=c[[0,2,3,1][k]]+12*(1+(i%8>=6 and k%2));f=hz(n);add(ld,at+k*.125,np.sin(2*np.pi*f*v+1.2*np.sin(2*np.pi*2*f*v)*np.exp(-v*12))*np.exp(-v*9),.10+.07*i/120)
for i in range(int(dur/2)+1):
  at=i*2.+T0%2-2 if False else i*2.+(T0%2)-2;j=int(round((at-T0)/2))
  if at+2>T0+77.4 and at<T0+77.4+0:pass
  c=ch[j%4];v=u(2.4);e=np.clip(v/.25,0,1)*np.clip((2.4-v)/.4,0,1);g=.05 if at<T0 or at>=T0+60 else .035
  if at>=0:
    for n in c:add(ld,at,e*(saw(hz(n)*1.003,v)+saw(hz(n)*.997,v))*.5,g)
ld=f_(ld,3800)
# seconds tick
for i in range(61):v=u(.06);add(fx,T0+i,np.sin(2*np.pi*(1500 if i%10 else 1000)*v)*np.exp(-v*80),.10 if i<50 else .24)
# air: wind fades with altitude, engine idle before the start
w=f_(rng.normal(size=N),[180,1400],'band');h=np.clip(ct,0,60)*100/60;air=np.where(ct>0,np.exp(-h/22),0)*np.clip(ct/.4,0,1);fx+=w*air*.55
eng=sum(np.sin(2*np.pi*(38*k*t)+.6*np.sin(2*np.pi*9.5*t+k))/k for k in(1,2,3,4));fx+=f_(eng,300)*np.clip(-ct/.6,0,1)*np.clip(t/.3,0,1)*.10
def sweep(at,d,a,z,g):v=u(d);y=rng.normal(size=len(v));add(fx,at,f_(y,[a,z],'band')*np.sin(np.pi*v/d)**2,g)
v=u(1.3);add(fx,T0-1.3,f_(saw(60*1.0,v*(1+v*.9)),1200)*np.clip(v/.2,0,1),.16)
sweep(T0-1,1.6,300,3000,.7)
for a in(4.5,9.1,14.4,20.2,29.5,37.9,46.6,53.6,67.3):sweep(T0+a-.25,.55,500,4000,.32)
v=u(4);add(fx,T0+53,np.sin(2*np.pi*(160*v+22*v*v))*np.linspace(0,1,len(v))**2,.0)
v=u(7);add(fx,T0+53,f_(rng.normal(size=len(v)),[600,6000],'band')*(v/7)**3,.4)
v=u(3);add(fx,T0+60,np.sin(2*np.pi*(38*v+7*(1-np.exp(-v*9))))*np.exp(-v*1.8),.9)
for k,n in enumerate((69,72,76,81)):v=u(2.5);add(ld,T0+60.1+k*.09,np.sin(2*np.pi*hz(n)*v)*np.exp(-v*2),.14)
# slide whistle for the fall
v=u(1.7);fr=1500*np.exp(-v*1.0);add(fx,T0+79.35,np.sin(2*np.pi*np.cumsum(fr)/SR)*np.clip(v/.05,0,1)*np.clip((1.7-v)/.5,0,1),.16)
music=dr*.55+bs*.55+ld
end=np.where(ct>77.4,np.clip(1-(ct-77.4)/.35,0,1),1);music*=end
ir=rng.normal(size=int(1.3*SR))*np.exp(-np.arange(int(1.3*SR))/SR*4.5);ir/=np.sqrt((ir**2).sum());m=music+.16*fftconvolve(ld*end,ir)[:N]+fx
vo,_=sf.read('drive_vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo/=abs(vo).max()
env=f_(np.clip(abs(vo)*6,0,1),4);m/=np.percentile(abs(m),99.8);out=vo*.85+m*.42*(1-.62*np.clip(env*1.6,0,1));out*=np.clip((dur-t)/.4,0,1)
sf.write('drive_mix.wav',np.tanh(out*1.1)*.9,SR)
def rms(x):return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
s=abs(vo)>.05;bed=m*.42*(1-.62*np.clip(env*1.6,0,1));print('voice',rms(vo[s]*.85),'bed under voice',rms(bed[s]),'bed peak',abs(m*.42).max())
