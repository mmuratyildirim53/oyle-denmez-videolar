from common import *
T0=6.6;DUR=T0+79.6;R=695700.;CC=299792.458;CH=chunks('light');Y=(1,.83,.3)
rng=np.random.default_rng(4);random.seed(4)
# sun texture
def noise(n,o):
  a=np.zeros((n,n),np.float32)
  for k in range(o):
    s=6*2**k;a+=cv2.resize(rng.random((s,s),dtype=np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*(.62**k)
  a-=a.min();return a/a.max()
SN=1600;yy,xx=np.mgrid[0:SN,0:SN].astype(np.float32);rr2=np.hypot(xx-SN/2,yy-SN/2)/(SN/2-4)
z=np.sqrt(np.clip(1-rr2**2,0,1));n1=noise(SN,7);n2=np.abs(noise(SN,7)-.5)*2
v=np.clip((.45+.55*z)*(.62+.5*n1)+.22*(1-n2)**4,0,1.15)
SUN=np.zeros((SN,SN,4),np.uint8)
SUN[...,2]=np.clip(255*(v*1.25+.18),0,255);SUN[...,1]=np.clip(255*(v**1.5*.98),0,255);SUN[...,0]=np.clip(255*(v**4*.62),0,255)
ALP=(np.clip((1-rr2)*SN/4,0,1)*255).astype(np.uint8);SUN=(SUN*(ALP[...,None]/255.)).astype(np.uint8);SUN[...,3]=ALP
gy,gx=np.mgrid[0:480,0:270].astype(np.float32)*4
BG=np.zeros((H,W,4),np.uint8);BG[...,0]=np.linspace(20,9,H)[:,None];BG[...,1]=np.linspace(8,5,H)[:,None];BG[...,2]=np.linspace(10,6,H)[:,None]
for _ in range(330):
  x,y=random.randrange(W),random.randrange(H);b=random.choice([60,90,130,200]);cv2.circle(BG,(x,y),1 if b<190 else 2,(b,b,int(b*.9)),-1,cv2.LINE_AA)
P=[(random.uniform(0,6.283),random.uniform(.25,1),random.random()) for _ in range(230)]
def sun(f,x,y,r,glow=1):
  d=np.hypot(gx-x,gy-y);g=np.clip(1-(d-r)/(r*1.1+170),0,1)**3*glow
  L=np.zeros((480,270,4),np.uint8);L[...,2]=235*g;L[...,1]=120*g;L[...,0]=28*g
  cv2.add(f.a,cv2.resize(L,(W,H),interpolation=cv2.INTER_LINEAR),dst=f.a)
  s=r/(SN/2)
  if r<3:cv2.circle(f.a,(int(x),int(y)),max(1,int(r)),(200,240,255),-1,cv2.LINE_AA);return
  x0,x1=max(0,int(x-r)-1),min(W,int(x+r)+2);y0,y1=max(0,int(y-r)-1),min(H,int(y+r)+2)
  if x0>=x1 or y0>=y1:return
  tex=SUN
  if s<.5:
    m=max(8,int(SN*s*2));tex=cv2.resize(SUN,(m,m),interpolation=cv2.INTER_AREA);s=r/(m/2)
  M=np.float32([[s,0,x-r-x0],[0,s,y-r-y0]])
  t=cv2.warpAffine(tex,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);ro=f.a[y0:y1,x0:x1];ia=cv2.cvtColor(255-t[...,3],cv2.COLOR_GRAY2BGRA)
  f.a[y0:y1,x0:x1]=cv2.add(cv2.multiply(ro,ia,scale=1/255.),t)
def globe(c,x,y,r,a=1):
  rad(c,x,y,r*1.35,[(0,(.3,.6,1,.55*a)),(.72,(.3,.6,1,.4*a)),(1,(.3,.6,1,0))]);c.save();c.arc(x,y,r,0,7);c.clip()
  g=C.RadialGradient(x-r*.4,y-r*.4,r*.1,x,y,r*1.1);g.add_color_stop_rgba(0,.32,.66,1,a);g.add_color_stop_rgba(1,.03,.13,.4,a);c.set_source(g);c.paint()
  c.set_source_rgba(.32,.7,.38,a)
  for bl in ([(-.75,-.5),(-.2,-.75),(.1,-.45),(-.1,-.1),(-.35,.0),(-.6,-.2)],[(-.25,.12),(.1,.2),(.12,.45),(-.1,.85),(-.25,.5)],[(.4,-.6),(.95,-.5),(.95,.15),(.7,.5),(.45,.05),(.3,-.25)]):
    n=len(bl);pts=[(x+p*r,y+q*r) for p,q in bl];c.move_to((pts[0][0]+pts[-1][0])/2,(pts[0][1]+pts[-1][1])/2)
    for i in range(n):
      p,q=pts[i],pts[(i+1)%n];m=((p[0]+q[0])/2,(p[1]+q[1])/2);c.curve_to(p[0],p[1],p[0],p[1],*m)
    c.fill()
  c.restore()
def probe(c,x,y,s,a,rot):
  c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
  c.set_source_rgba(.23,.3,.55,a)
  for sg in(-1,1):
    c.save();c.scale(sg,1);c.move_to(20,10);c.line_to(115,55);c.line_to(98,90);c.line_to(16,42);c.close_path();c.fill_preserve();c.set_source_rgba(.6,.72,1,a);c.set_line_width(3);c.stroke();c.set_source_rgba(.23,.3,.55,a);c.restore()
  c.set_source_rgba(.75,.77,.82,a);rr(c,-24,-28,48,95,8);c.fill();c.set_source_rgba(.45,.47,.53,a);rr(c,-14,-10,28,58,5);c.fill()
  c.set_source_rgba(.96,.95,.92,a);rr(c,-68,-54,136,22,9);c.fill();c.set_source_rgba(1,.6,.2,a);rr(c,-68,-58,136,8,4);c.fill()
  c.set_source_rgba(.8,.8,.85,a);c.set_line_width(4);c.move_to(0,66);c.line_to(0,120);c.stroke();c.restore()
def jet(c,x,y,s,a):
  c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgba(.95,.96,1,a)
  c.move_to(120,0);c.curve_to(110,-15,80,-15,50,-15);c.line_to(-85,-13);c.line_to(-118,-52);c.line_to(-135,-52);c.line_to(-118,0);c.curve_to(-60,15,70,16,120,0);c.fill()
  c.set_source_rgba(.68,.74,.86,a);c.move_to(30,2);c.line_to(-42,62);c.line_to(-64,62);c.line_to(-22,2);c.fill()
  c.set_source_rgba(.2,.3,.5,a)
  for i in range(9):circ(c,72-i*15,-5,3.6,(.2,.3,.5),a)
  c.restore()
PL=[('MERCURY',57.9,(.75,.7,.65),10,-2.2),('VENUS',108.2,(.95,.8,.5),14,3.0),('EARTH',149.6,(.35,.65,1),15,-.75),('MARS',227.9,(.95,.45,.3),12,.8),('JUPITER',778.6,(.88,.7,.52),20,-2.4),('SATURN',1433.5,(.92,.82,.58),18,2.2),('URANUS',2872.5,(.6,.88,.92),16,-1.75),('NEPTUNE',4495.,(.35,.5,1),16,-.8)]
def smap(f,ct,al):
  c=f.c;cx,cy=540,880
  key=[(60,17.99,330),(63.5,17.99,330),(65.3,57.9,330),(69.4,57.9,330),(70.6,149.6,330),(71.4,149.6,330),(73.6,4495,390),(90,4700,390)]
  for (a,d,p),(b,e,q) in zip(key,key[1:]):
    if a<=ct<=b:k=ez((ct-a)/(b-a));S=math.exp(math.log(p/d)*(1-k)+math.log(q/e)*k);break
  rl=17.99*S
  if rl>3:rad(c,cx,cy,rl,[(0,(1,.8,.3,.5)),(.8,(1,.75,.25,.16)),(1,(1,.85,.4,.42))]);c.arc(cx,cy,rl,0,7);c.set_source_rgba(1,.88,.45,1);c.set_line_width(5);c.stroke()
  for n,d,co,r,an in PL:
    q=d*S;vis=ez((q-45)/90)
    if q>1500 or vis<=0:continue
    c.arc(cx,cy,q,0,7);c.set_source_rgba(.6,.68,.9,.4*vis);c.set_line_width(2.5);c.stroke()
    x,y=cx+q*math.cos(an),cy+q*math.sin(an);rad(c,x,y,r*2.4,[(0,(*co,.6*vis)),(1,(*co,0))]);circ(c,x,y,r,co,vis);text(c,n,x,y-r-16,30,(1,1,1),vis,stroke=6)
  sun(f,cx,cy,max(5,.6957*S*1.6),.45)
  if rl>26:pill(c,'YOU, AFTER 60 SECONDS',cx,cy+rl+58,34,Y,ez((ct-60.8)/.4))
  else:
    a=ez((ct-72)/.4);c.set_source_rgba(1,.83,.3,a);c.set_line_width(4);c.move_to(cx+118,cy+128);c.line_to(cx+14,cy+16);c.stroke();pill(c,'YOU ARE STILL HERE',cx+100,cy+175,36,Y,a)
def frame(t):
  ct=t-T0;f=Fr(BG);c=f.c
  if ct<60.15:
    d=max(0,ct)*CC;r=900*R/math.sqrt((R+d)**2-R*R) if d>0 else 9999
    k=ez(ct/1.6);r0=1500;y0=2330-60*ez((t)/6);r=r0*(1-k)+min(r,1500)*k;y=y0*(1-k)+1010*k
    sun(f,540,y,r)
    if ct>0:
      sp=ez(ct/.8)
      for an,rd,ph in P:
        u=(ph+ct*.55)%1;z=.06+u*u*2.2;q=rd*170/z;q2=rd*170/max(.04,(z-.05*sp-.03));x,yy2=540+q*math.cos(an),1010+q*math.sin(an)
        if q>1250 or min(q,q2)<r+6:continue
        b=int(235*min(1,q/420)*(1-u*.35)*sp)
        cv2.line(f.a,(int(x*8),int(yy2*8)),(int((540+q2*math.cos(an))*8),int((1010+q2*math.sin(an))*8)),(b,int(b*.93),int(b*.82)),2 if q>350 else 1,cv2.LINE_AA,3)
    if ct<0:
      a=ez((t-.02)/.2)*ez((-ct)/.4);text(c,'60 SECONDS',540,420,142,Y,a,stroke=18);text(c,'AT THE SPEED OF LIGHT',540,505,66,(1,1,1),a,stroke=14)
    else:
      a=ez(ct/.4);last=ct>=50;pl=1+.05*math.exp(-6*(ct%1)) if last else 1
      s=min(60,int(ct));mono(c,f'{s//60}:{s%60:02d}' ,540,355,170*pl,(1,.35,.28) if last else (1,1,1),a,16)
      mono(c,f'{int(min(ct,60)*CC):,} km',540,440,66,Y,a,12);text(c,'FROM THE SUN',540,488,30,(.8,.85,1),a*.9,stroke=6)
    a=win(ct,1.1,5.6)
    if a>0:
      circ(c,540,770,215,(.01,.02,.06),.72*a);globe(c,540,770,118,a);n=ct*CC/40075
      th=n*2*math.pi
      for i in range(26):
        q=th-i*.11;X,Y1=540+178*math.cos(q),770+58*math.sin(q)
        if math.sin(q)<0 and abs(X-540)<112:continue
        circ(c,X,Y1,8-i*.25,Y,a*(1-i/26))
      pill(c,f'{min(n,7.5):.1f} LAPS' if n<7.5 else '7.5 LAPS IN 1 SECOND',540,1030,44,Y,a)
    a=win(ct,12,17.4)
    if a>0:
      rr(c,250,590,580,550,40);c.set_source_rgba(.01,.02,.06,.7*a);c.fill()
      n=min(25,int(ct*CC/142984) if ct<11.9 else int((ct-12)*12)+1)
      for i in range(n):
        x,y=540+(i%5-2)*112,650+(i//5)*108;rad(c,x,y,47,[(0,(.95,.8,.62,a)),(.75,(.8,.58,.4,a)),(1,(.45,.28,.2,a))]);c.save();c.arc(x,y,47,0,7);c.clip()
        for j,o in enumerate((-24,-6,13,28)):c.set_source_rgba(.55,.32,.2,.5*a);c.rectangle(x-50,y+o,100,7+j%2*4);c.fill()
        circ(c,x+15,y+17,8,(.8,.3,.2),.8*a);c.restore()
      pill(c,f'{n} JUPITERS WIDE',540,1190,46,Y,a)
    a=win(ct,19.6,29.6,.5)
    if a>0:
      k=ez((ct-19.6)/1.2);k2=ez((ct-27.8)/1.8);x=(1250*(1-k)+540*k);y=(500*(1-k)+735*k)*(1-k2)+1010*k2;probe(c,x,y,1.75*(1-k2)+.05,a,-.25+.08*math.sin(ct*1.3))
      b=a*(1-k2);pill(c,'PARKER SOLAR PROBE',540,1090,46,(1,1,1),b);pill(c,'6.2 MILLION KM  ·  692,000 KM/H',540,1170,36,Y,b)
    a=win(ct,30.6,35.6)
    if a>0:
      k=1+.5*(1-ez((ct-30.6)/.3));text(c,'PLANETS PASSED',540,680,58,(1,1,1),a,stroke=12);text(c,'0',540,930,300*k,(1,.35,.28),a*ez((ct-31.9)/.2),stroke=20)
    a=win(ct,37.6,43)
    if a>0:
      jet(c,220+ (ct-37.6)*118,760+10*math.sin(ct*2),1.7,a);pill(c,'PASSENGER JET: 1.4 YEARS',540,960,46,(1,1,1),a);pill(c,f'YOU: {int(ct)} SECONDS',540,1040,46,Y,a)
    a=win(ct,45.6,55)
    if a>0:
      for i in range(3):
        q=((ct*.45+i/3)%1);c.arc(540,1010,120+q*430,0,7);c.set_source_rgba(.45,.95,.75,a*(1-q)*.55);c.set_line_width(4);c.stroke()
      pill(c,'PLANETS AHEAD: NONE',540,680,46,(.55,1,.82),a*ez((ct-48)/.4))
  else:
    smap(f,ct,1);a=1
    if ct<69.4:h,s2='18,000,000 KM','0 PLANETS REACHED'
    elif ct<71.3:h,s2='EARTH','7 MORE MINUTES'
    elif ct<75.2:h,s2='NEPTUNE','ABOUT 4 MORE HOURS'
    else:h,s2='MOSTLY SPACE','THE SOLAR SYSTEM'
    text(c,h,540,340,108 if len(h)<13 else 100,(1,1,1),a,stroke=16);text(c,s2,540,425,60,Y,a,stroke=12)
    fl=1-(ct-60.15)/.5
    if fl>0:c.set_source_rgba(1,.95,.8,fl);c.paint()
  caption(c,CH,ct,1370,Y);f.s.flush()
  return f.a
run('light',frame,DUR)
