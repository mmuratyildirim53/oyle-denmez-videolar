import numpy as np,soundfile as sf,json,sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from lines import L
SR=48000;rng=np.random.default_rng(1)
def mk(n,dur):
  T0=L[n]['T0'];N=int(dur*SR);t=np.arange(N)/SR;m=np.zeros(N);ct=t-T0
  lo=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x)
  roots=[55,43.65,65.41,49] if n=='light' else [49,38.89,46.25,36.71]
  bar=8.
  for i in range(int(dur/bar)+1):
    s=slice(int(i*bar*SR),min(N,int((i+1)*bar*SR+SR)));u=t[s]-i*bar
    if not len(u):continue
    e=np.clip(u/1.2,0,1)*np.clip((bar+1-u)/1.2,0,1);r=roots[i%4]
    for k,g in((1,.5),(2,.3),(3,.16),(4,.12),(4.76 if n=='light' else 4.8,.08)):m[s]+=e*g*np.sin(2*np.pi*r*k*u+.7*np.sin(.5*u+k))*.28
  def add(at,y,g=1):
    p=int(at*SR);q=min(N,p+len(y))
    if 0<=p<N:m[p:q]+=g*y[:q-p]
  u=np.arange(int(.5*SR))/SR
  # arpeggio builds as the clock runs
  mel=[4,6,8,9.51,8,6,4.76,6] if n=='light' else [4,4.8,6,8,6,4.8,7.13,6]
  for i in range(int(60/.25)):
    at=T0+i*.25;r=roots[int(at//bar)%4];f=r*mel[i%8];add(at,np.sin(2*np.pi*f*u+.6*np.sin(4*np.pi*f*u))*np.exp(-u*(9 if n=='light' else 6))*np.clip(u/.004,0,1),.035+.075*(i/240))
  for i in range(61):
    tk=np.sin(2*np.pi*(1900 if i%5 else 1250)*u)*np.exp(-u*90);add(T0+i,tk,.10 if i<50 else .2)
    if i>=30 or n=='light':add(T0+i,np.sin(2*np.pi*(48*u+3*(1-np.exp(-u*30))))*np.exp(-u*9),.16 if i<50 else .34)
  def boom(at,g):
    v=np.arange(int(3*SR))/SR;add(at,np.sin(2*np.pi*(34*v+6*(1-np.exp(-v*9))))*np.exp(-v*1.7)+.25*lo(rng.normal(size=len(v)),500)*np.exp(-v*4)*3,g)
  def whoosh(at,d,g):
    v=np.arange(int(d*SR))/SR;x=rng.normal(size=len(v));y=sosfilt(butter(2,[300,2600],'band',fs=SR,output='sos'),x)*np.sin(np.pi*v/d)**2;add(at,y,g)
  boom(T0,.75);whoosh(T0-.7,1.5,.45)
  for a in ([12,19.6,30.6,37.6,45] if n=='light' else [4.6,15.3,20.4,30,37,43.3,48.2]):whoosh(T0+a-.35,.9,.22);boom(T0+a,.22)
  v=np.arange(int(9*SR))/SR;add(T0+51,sosfilt(butter(2,[500,5000],'band',fs=SR,output='sos'),rng.normal(size=len(v)))*(v/9)**3,.35);add(T0+51,np.sin(2*np.pi*(110*v+12*v*v))*(v/9)**2,.10)
  boom(T0+60,1.0)
  w=lo(rng.normal(size=N),420 if n=='light' else 260);m+=w/abs(w).max()*(.16 if n=='light' else .24)*(.5+.5*np.sin(.7*t)**2)
  ir=rng.normal(size=int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*3.6);ir/=np.sqrt((ir**2).sum());m=m*.8+.28*fftconvolve(m,ir)[:N]
  vo,_=sf.read(n+'_vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo=vo/abs(vo).max()
  env=lo(np.clip(abs(vo)*6,0,1),4);out=vo*.82+m/abs(m).max()*.50*(1-.62*np.clip(env*1.6,0,1));out*=np.clip((dur-t)/.5,0,1)
  out=np.tanh(out*1.15)*.9;sf.write(n+'_mix.wav',out,SR)
mk('light',86.2);mk('ocean',76.2)
