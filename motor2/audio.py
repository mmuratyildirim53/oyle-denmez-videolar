import numpy as np,soundfile as sf,sys,json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve,sawtooth,square
from lines import L
SR=48000;DU=dict(history=80,fall=79,race=77,size=78.5,core=78.5,year=82);P2=2*np.pi
def mk(n):
  rng=np.random.default_rng(len(n)*7);T0=L[n]['T0'];dur=T0+DU[n];N=int(dur*SR);t=np.arange(N)/SR;m=np.zeros(N)
  F=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
  def add(at,y,g=1):
    p=int(at*SR);q=min(N,p+len(y))
    if 0<=p<N:m[p:q]+=g*y[:q-p]
  U=lambda d:np.arange(int(d*SR))/SR
  hz=lambda k:440*2**((k-69)/12)
  def pluck(f,d=.6,dec=7,h=.4):u=U(d);return (np.sin(P2*f*u)+h*np.sin(P2*2*f*u)*np.exp(-u*6)+.2*np.sin(P2*4*f*u)*np.exp(-u*14))*np.exp(-u*dec)*np.clip(u/.003,0,1)
  def bell(f,d=1.6):u=U(d);return sum(a*np.sin(P2*f*r*u)*np.exp(-u*k) for r,a,k in((1,1,2.4),(2.0,.5,3.5),(3.01,.25,5),(5.4,.12,9)))*np.clip(u/.002,0,1)
  def kick(f=48):u=U(.4);return np.sin(P2*(f*u+3*(1-np.exp(-u*32))))*np.exp(-u*10)
  def noi(d,k,f,dec):u=U(d);return F(rng.normal(size=len(u)),k,f)*np.exp(-u*dec)
  def boom():u=U(3);return np.sin(P2*(36*u+6*(1-np.exp(-u*9))))*np.exp(-u*1.7)+.6*F(rng.normal(size=len(u)),'low',500)*np.exp(-u*4)
  def whoosh(d=.9):u=U(d);return F(rng.normal(size=len(u)),'band',[300,2800])*np.sin(np.pi*u/d)**2
  def pad(at,d,notes,g,det=.004):
    u=U(d);e=np.clip(u/1.,0,1)*np.clip((d-u)/1.,0,1);y=sum(np.sin(P2*hz(k)*u*(1+s*det)+k) for k in notes for s in(-1,1));add(at,y*e,g)
  def tick(g=.12):
    for i in range(61):add(T0+i,pluck(1900 if i%5 else 1300,.08,70),g*(2 if i>=50 else 1))
  if n=='history':   # wooden marimba over earthy drum, grows with life
    ch=[[45,52,57,60],[41,48,53,57],[48,52,55,60],[43,50,55,59]]
    for b in range(int(dur/4.8)+1):
      c=ch[b%4];pad(b*4.8,5.6,c[:3],.035)
      for s in range(16):
        at=b*4.8+s*.3;ct=at-T0
        if at>dur-1.5:break
        lv=.3 if ct<13.7 else .55 if ct<28 else .75 if ct<36 else .35 if ct<50 else 1.
        if (s*5+b)%8<(3 if ct<28 else 5):add(at,pluck(hz(c[(s*3+b)%4]+12*(1+(s%3==2))),.5,9,.25),.17*lv)
        if s%8==0 and ct>0:add(at,kick(52),.35*lv)
        if ct>52.8 and ct<59 and s%2==0:add(at,noi(.1,'high',6000,40),.12)
    r=F(rng.normal(size=N),'low',140);m+=r/abs(r).max()*.35*np.clip((T0+10-t)/6,0,1);tick(.07);add(T0+1.7,boom(),.8);add(T0+13.75,bell(880),.18)
    r=F(rng.normal(size=N),'band',[500,2200]);m+=r/abs(r).max()*.25*np.exp(-((t-T0-51)/.7)**2);add(T0+58.3,whoosh(.9),.5);add(T0+59.13,boom(),1.4)
    for i in range(5):add(T0+53+i*.2,bell(hz(69+[0,4,7,12,16][i])),.10)
  if n=='fall':      # weightless pads, endless falling tone, rising wind
    ch=[[50,57,62,66],[47,54,59,62],[43,50,55,59],[45,52,57,61]]
    for b in range(int(dur/6)+1):
      pad(b*6,7,ch[b%4],.04)
      for s in range(12):
        at=b*6+s*.5
        if at<dur-1.5:add(at,bell(hz(ch[b%4][(s*2+b)%4]+24),1.2),.045)
    k=np.clip((t-T0)/60,0,1)*(t<T0+60.3);r=F(rng.normal(size=N),'band',[250,1800]);m+=r/abs(r).max()*.55*k**1.4
    for j in range(5):
      ph=((t*.045+j/5)%1);f=1200*2**(-4*ph);m+=.035*np.sin(P2*np.cumsum(f)/SR)*np.sin(np.pi*ph)**2*((t>T0)&(t<T0+60.3))
    for i in range(120):add(T0+i*.5,kick(50),.10+.22*(i/120))
    tick(.08);add(T0,whoosh(1.2),.5);add(T0+60.2,boom(),1.1)
    for a in(61.6,63.6,65.6,67.2,69.0):add(T0+a,pluck(300,.3,14),.25)
    add(T0+70.6,whoosh(2.2),.35);add(T0+72.8,boom(),.7)
  if n=='race':      # chiptune
    bpm=150;st=60/bpm/2;ch=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]];mel=[0,2,1,2,3,2,1,2]
    for i in range(int((dur-1)/st)):
      at=i*st;ct=at-T0;c=ch[(i//16)%4];u=U(st*.92);e=np.exp(-u*5)
      nt=(c+[c[0]+12])[mel[i%8]]+12;up=0 if ct<30 else 12 if 45<ct<60 and i%4==3 else 0
      if ct<0 and i%4:continue
      add(at,square(P2*hz(nt+up)*u,duty=.25)*e,.075);add(at,sawtooth(P2*hz(c[0]-12)*u,.5)*np.exp(-u*2),.16)
      if i%4==0:add(at,kick(60),.34)
      if i%4==2:add(at,noi(.12,'high',2500,30),.16)
      if i%2:add(at,noi(.04,'high',7000,70),.07)
    def blip(at,seq,g=.14):
      for j,k in enumerate(seq):u=U(.09);add(at+j*.08,square(P2*hz(k)*u,duty=.5),g)
    for a in(-1.6,-1.1,-.6):u=U(.18);add(T0+a,square(P2*440*u),.12)
    u=U(.5);add(T0,square(P2*880*u)*np.exp(-u*2),.14)
    for a in(16.3,20.4,24.2,33.2,40.4):blip(T0+a,[72,76,79,84])
    blip(T0+57.6,[72,76,79,84,88,91,96],.16);blip(T0+60,[84,79,84,88,91],.16)
    for j in range(9):blip(T0+[61.4,61.72][j] if j<2 else T0+64.6+j*.32 if j<8 else T0+69.6,[76+j],.10)
  if n=='size':      # pizzicato that climbs a step with every doubling
    dbl=60/41.34;sc=[0,2,4,7,9]
    for b in range(int(dur/3.2)+1):pad(b*3.2,3.9,[[48,55,64],[45,52,60],[41,48,57],[43,50,59]][b%4],.03)
    for i in range(int((dur-1)/.2)):
      at=i*.2;b=int(at/3.2)%4;c=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]][b]
      if i%16 in(0,3,6,8,11,14):add(at,pluck(hz(c[(i*3)%4]),.35,13),.17)
      if i%8==0:add(at,kick(55),.22)
      if i%4==2:add(at,noi(.05,'high',7000,60),.05)
    for k in range(1,42):
      d=k*dbl;add(T0+d,pluck(hz(48+12*((k-1)//5)*.8//1+sc[(k-1)%5]),.4,8,.5),.26);add(T0+d,noi(.05,'band',[900,2500],50),.12)
    tick(.05);add(T0+60.1,boom(),.8)
    for i in range(6):add(T0+60.2+i*.09,bell(hz(60+[0,4,7,12,16,19][i])),.12)
    add(T0+68.6,whoosh(1.2),.45);add(T0+69.6,bell(hz(84)),.16);add(T0+69.6,boom(),.5)
  if n=='core':      # brass-like stabs and machine rhythm, slowing glow inside
    ch=[[38,45,50,53],[34,41,46,50],[36,43,48,52],[33,40,45,49]]
    for b in range(int(dur/4)+1):
      c=ch[b%4];pad(b*4,4.8,[k+12 for k in c[:3]],.035)
      for s in range(16):
        at=b*4+s*.25;ct=at-T0
        if at>dur-1.5:break
        if s in(0,6,8,14):u=U(.3);add(at,F(sawtooth(P2*hz(c[0]+(12 if s==14 else 0))*u),'low',700)*np.exp(-u*7),.30)
        if 0<ct<60:add(at,noi(.09,'band',[1500,5000],45),.10 if s%2 else .16)
        if s%4==0:add(at,kick(46),.36 if ct>0 else .2)
        if s in(4,12):add(at,noi(.25,'band',[250,1400],16),.15)
        if s%4==3 and ct>27:add(at,bell(hz(c[(s+b)%4]+36),.9),.045)
    r=F(rng.normal(size=N),'low',220);e=((t>T0)&(t<T0+60))*1.;m+=r/abs(r).max()*.40*e*(.7+.3*np.sin(P2*13*t));tick(.06)
    add(T0,boom(),.8);add(T0+27.2,boom(),.8);add(T0+48.5,boom(),.7);add(T0+60.1,boom(),1.)
    m*=np.where(t>T0+60.4,.75,1)
  if n=='year':      # music-box waltz
    b3=.42;ch=[[48,55,64],[45,52,60],[41,48,57],[43,50,59]];mel=[76,79,84,83,79,76,74,76,77,81,79,74,72,76,79,72]
    for i in range(int((dur-1.5)/b3)):
      at=i*b3;ct=at-T0;c=ch[(i//6)%4];g=1 if ct>0 else .7
      if i%3==0:add(at,pluck(hz(c[0]),.9,4),.24*g)
      else:
        for k in c[1:]:add(at,pluck(hz(k+12),.4,9),.07*g)
      if (i%3==0) or (i*7)%5==1:add(at,bell(hz(mel[(i*2//3)%16]),1.5),.085*g)
      if ct>28 and i%3==1:add(at,bell(hz(mel[(i*2//3+5)%16]+12),.9),.035)
      if ct>60 and i%3==0:add(at,kick(50),.25)
    for b in range(int(dur/5.04)+1):pad(b*5.04,6,[k+12 for k in ch[(b*2)%4]],.022)
    for a in(24.7,36.7,52.8):add(T0+a,bell(hz(88),2.2),.16);add(T0+a-.5,whoosh(1.),.2)
    add(T0+60,boom(),.7)
    for i in range(14):
      a=T0+60.1+i*1.45;add(a,noi(.9,'band',[400,3500],6),.22);add(a,kick(44),.35)
      for j in range(8):add(a+.25+rng.random()*.6,noi(.03,'high',4000,90),.10)
  ir=rng.normal(size=int(1.5*SR))*np.exp(-np.arange(int(1.5*SR))/SR*4);ir/=np.sqrt((ir**2).sum());w=.08 if n=='race' else .26;m=m*.85+w*fftconvolve(m,ir)[:N]
  vo,_=sf.read(n+'_vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo/=abs(vo).max()
  m/=np.percentile(abs(m),99.7);env=F(np.clip(abs(vo)*6,0,1),'low',4);out=vo*.86+np.clip(m,-1.6,1.6)*.30*(1-.60*np.clip(env*1.6,0,1));out*=np.clip((dur-t)/.5,0,1)
  sf.write(n+'_mix.wav',np.tanh(out*1.15)*.9,SR)
for n in sys.argv[1:] or DU:mk(n)
