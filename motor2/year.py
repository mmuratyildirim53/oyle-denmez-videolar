from common import *
import datetime as D
N='year';T0=7.8;DUR=T0+82;CH=chunks(N);random.seed(12);GO=(.98,.82,.46);CRM=(1,.96,.86)
SEA=[(0,(.07,.10,.26)),(9,(.08,.13,.30)),(13,(.10,.27,.30)),(24,(.10,.32,.30)),(28,(.10,.34,.42)),(40,(.12,.30,.44)),(44,(.34,.19,.16)),(50,(.30,.15,.17)),(55,(.10,.11,.28)),(60,(.07,.09,.24)),(99,(.07,.09,.24))]
def key(t):
  t=cl(t,0,99)
  for (a,p),(b,q) in zip(SEA,SEA[1:]):
    if a<=t<=b:k=(t-a)/(b-a);return tuple(p[i]*(1-k)+q[i]*k for i in range(3))
gy,gx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4;RG=np.clip(1-np.hypot(gx-540,gy-850)/1100,0,1)[...,None]
ST=[(random.randrange(W),random.randrange(H),random.choice([1.2,1.8,2.6]),random.random()*6) for _ in range(190)]
FL=[(random.random(),random.random(),random.uniform(.5,1.2),random.random()*6.28) for _ in range(70)]
CX,CY,RO=540,822,288
MON=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
Y0=D.date(2026,1,1)
def ang(ct):return -math.pi/2+2*math.pi*ct/60
def heart(c,x,y,s,col,a=1):
  c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.set_source_rgba(*col,a);c.fill()
def moon(c,x,y,r,ph,col=(.95,.94,.90),a=1):
  # ph 0=new, .5=full
  c.new_path();c.arc(x,y,r,0,7);c.set_source_rgba(.16,.18,.30,a);c.fill();k=math.cos(2*math.pi*ph);c.new_path()
  sg=1 if ph<.5 else -1
  c.arc(x,y,r,-math.pi/2,math.pi/2) if sg>0 else c.arc(x,y,r,math.pi/2,1.5*math.pi)
  c.save();c.translate(x,y);c.scale(max(.001,abs(k)),1)
  if (sg>0)==(k<0):c.arc(0,0,r,math.pi/2,1.5*math.pi) if sg>0 else c.arc(0,0,r,-math.pi/2,math.pi/2)
  else:c.arc_negative(0,0,r,math.pi/2,-math.pi/2) if sg>0 else c.arc_negative(0,0,r,1.5*math.pi,math.pi/2)
  c.restore();c.close_path();c.set_source_rgba(*col,a);c.fill()
def full(c,x,y,r,col,sh):
  circ(c,x,y,r,col)
  for p,q,s in((-.35,-.3,.24),(.35,-.4,.15),(.35,.35,.27),(-.25,.5,.15)):circ(c,x+p*r,y+q*r,s*r,sh)
def earth(c,x,y,r,t):
  rad(c,x,y,r*1.9,[(0,(.5,.8,1,.55)),(.5,(.5,.8,1,.35)),(1,(.5,.8,1,0))]);c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();c.set_source_rgb(.22,.52,.90);c.paint()
  for k in range(4):
    X=x-r*2+((k*1.1*r+t*r*.9)%(4.4*r));circ(c,X,y-r*.25+(k%2)*r*.55,r*.44,(.42,.78,.42))
  c.restore()
def card(c,a,b,al,y=1222):
  if al<=0:return
  c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(50);w=c.text_extents(a)[4];c.set_font_size(30);w=max(w,c.text_extents(b)[4])+76
  rr(c,540-w/2,y-4,w,116,58);c.set_source_rgba(.04,.05,.14,.82*al);c.fill_preserve();c.set_source_rgba(*GO,al);c.set_line_width(3.5);c.stroke();text(c,a,540,y+56,50,CRM,al);text(c,b,540,y+93,30,GO,al)
def firework(c,x,y,u,col,seed):
  if not 0<u<1:return
  for i in range(26):
    a=i*.2417+seed;r=230*(1-(1-u)**3)*(.75+.25*math.sin(i*5+seed));X,Y1=x+r*math.cos(a),y+r*math.sin(a)+110*u*u;c.new_path();c.set_source_rgba(*col,(1-u)**1.2);c.set_line_width(5*(1-u)+1.5);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x+(X-x)*.86,y+(Y1-y)*.86);c.line_to(X,Y1);c.stroke()
def frame(t):
  ct=t-T0;cc=cl(ct,0,60);b=np.array(key(ct))[::-1]*255;q=(b*(.42+.95*RG)).clip(0,255).astype(np.uint8);bg=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR);bg=np.dstack([bg,np.zeros((H,W),np.uint8)]);f=Fr(bg);c=f.c
  for x,y,r,p in ST:circ(c,x,y,r,(1,1,1),.25+.35*(.5+.5*math.sin(t*1.7+p)))
  # season particles: snow, petals, fireflies, leaves, snow
  for u,v,s,p in FL:
    x=(u*W+60*math.sin(t*.7+p)+t*20*s)%W;y=(v*H+t*95*s)%(H+80)-40
    sn=max(1-ez((cc-10)/3),ez((cc-54)/3));pe=win(cc,12,24.5,2);fi=win(cc,27,42,2);le=win(cc,43,54,2)
    if sn>0:circ(c,x,y,5*s,(1,1,1),.8*sn)
    if pe>0:c.save();c.translate(x,y);c.rotate(t*s+p);c.scale(1,.55);circ(c,0,0,11*s,(1,.70,.82),.85*pe);c.restore()
    if fi>0:rad(c,x,H-y,17*s,[(0,(1,.95,.5,.9*fi*(.5+.5*math.sin(t*3+p)))),(1,(1,.9,.3,0))])
    if le>0:c.save();c.translate(x,y);c.rotate(t*1.4*s+p);c.scale(1,.5);circ(c,0,0,15*s,[(.95,.50,.15),(.90,.32,.16),(.98,.72,.22)][int(p*10)%3],.92*le);c.restore()
  A=ang(cc)
  # month ring
  for i in range(12):
    d=(D.date(2026,i+1,1)-Y0).days/365*60;a=ang(d);m=ang((d+(D.date(2026+(i==11),(i+1)%12+1,1)-Y0).days/365*60)/2);c.new_path();c.set_source_rgba(*GO,.75);c.set_line_width(3);c.move_to(CX+(RO+34)*math.cos(a),CY+(RO+34)*math.sin(a));c.line_to(CX+(RO+72)*math.cos(a),CY+(RO+72)*math.sin(a));c.stroke()
    on=A>=a and A<ang((D.date(2026+(i==11),(i+1)%12+1,1)-Y0).days/365*60) and 0<=ct<60;c.save();c.translate(CX+(RO+54)*math.cos(m),CY+(RO+54)*math.sin(m));r=m+math.pi/2;c.rotate(r if math.cos(r)>-.2 else r+math.pi);text(c,MON[i],0,11,36 if on else 29,(1,1,1) if on else GO,1 if on else .62);c.restore()
  for k in range(73):
    a=ang(k*5/365*60);c.new_path();c.set_source_rgba(*GO,.35);c.set_line_width(2);c.move_to(CX+(RO+34)*math.cos(a),CY+(RO+34)*math.sin(a));c.line_to(CX+(RO+42)*math.cos(a),CY+(RO+42)*math.sin(a));c.stroke()
  c.new_path();c.arc(CX,CY,RO,0,7);c.set_source_rgba(*GO,.25);c.set_line_width(5);c.stroke()
  if cc>0:c.new_path();c.arc(CX,CY,RO,-math.pi/2,A);c.set_source_rgb(*GO);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
  # sun and eclipse
  ec=win(ct,35.6,40.4,.9);R=104
  for i in range(16):
    a=i*.3927+t*.12;r1=R+18;r2=R+46+12*math.sin(t*2+i*2);c.new_path();c.set_source_rgba(1,.84,.42,.9*(1-ec));c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(CX+r1*math.cos(a),CY+r1*math.sin(a));c.line_to(CX+r2*math.cos(a),CY+r2*math.sin(a));c.stroke()
  rad(c,CX,CY,R*(2.3+.5*ec),[(0,(1,.85,.45,.9)),(.42,(1,.78,.35,.55)),(1,(1,.7,.3,0))]);circ(c,CX,CY,R,(1,.80,.32));circ(c,CX-20,CY-20,R*.68,(1,.88,.50),.8)
  if ec>0:
    k=(ct-36.74);x=CX+max(-1,min(1,k/1.9))*0+ (0 if abs(k)<1.2 else (abs(k)-1.2)*(120 if k>0 else -120));rad(c,CX,CY,R*2.6,[(0,(1,1,1,.9*ec)),(.40,(1,.98,.92,.8*ec)),(.6,(.9,.92,1,.25*ec)),(1,(.8,.85,1,0))]);circ(c,x,CY,R*1.02,(.05,.06,.14))
  elif ct>=61:
    text(c,'1 LAP',CX,CY+18,54,(.35,.18,.06))
  elif ct>=0:
    day=Y0+D.timedelta(days=min(364,int(cc/60*365)));text(c,MON[day.month-1],CX,CY-14,38,(.42,.22,.08));text(c,str(day.day),CX,CY+52,72,(.35,.18,.06))
  # voyager
  a=win(ct,52.6,58.2,.4)
  if a>0:
    k=ez((ct-52.6)/1.5);x,y=CX+150*0+ (900-540)*k*1.0,CY-(230)*k-60;x,y=540+385*k,CY-300*k
    c.new_path();c.set_source_rgba(.65,.9,1,.8*a);c.set_line_width(4);c.set_dash([14,12],-t*60);c.move_to(CX+RO*math.cos(A),CY+RO*math.sin(A));c.line_to(x,y);c.stroke();c.set_dash([])
    c.save();c.translate(x,y);c.rotate(-.5);c.set_source_rgba(.85,.86,.92,a);c.set_line_width(5);c.new_path();c.move_to(-62,20);c.line_to(66,20);c.move_to(0,0);c.line_to(-30,62);c.stroke();rr(c,-18,2,36,34,5);c.fill();c.new_path();c.arc(0,0,42,math.pi,2*math.pi);c.close_path();c.set_source_rgba(1,1,1,a);c.fill();c.restore()
  # earth and moon on the lap
  ex,ey=CX+RO*math.cos(A),CY+RO*math.sin(A);earth(c,ex,ey,42,t)
  # 2026-01-03 full moon as phase reference (29.53 day month)
  dy=cc/60*365;ph=((dy-2.42)/29.5306+.5)%1;ma=A+math.pi+2*math.pi*ph if True else 0
  circ(c,ex+74*math.cos(ma),ey+74*math.sin(ma),12,(.93,.92,.88))
  a=win(ct,17,23.8,.4)
  if a>0:
    fm=[2,32,62,91,121,150,180,209,239,268,298,327,357]
    for i in range(13):
      q=-1.5708+i*6.2832/13;x,yy=CX+205*math.cos(q),CY+205*math.sin(q);k=ez((ct-17.6-i*.17)/.25)
      if k>0:full(c,x,yy,27*k*a+.1,(.96,.94,.88),(.80,.78,.74))
    card(c,'13 FULL MOONS','IN 2026',a)
  a=win(ct,24.4,28.0,.35)
  if a>0:
    r=128*ez((ct-24.4)/.5)+.5;circ(c,CX,CY,R*1.72,key(ct),.9*a);rad(c,CX,CY,r*1.7,[(0,(.4,.65,1,.8*a)),(1,(.4,.65,1,0))]);full(c,CX,CY,r,(.62,.78,1),(.48,.64,.92));card(c,'BLUE MOON','MAY 31: SECOND FULL MOON THAT MONTH',a)
  a=win(ct,5.9,12.2,.35)
  if a>0:s=30*(1+.18*max(0,math.sin(t*7.5)));heart(c,540,CY+205,s*1.2,(1,.36,.42),a);card(c,f'{70*1440*dy/1e6:.1f} MILLION','HEARTBEATS, AT 70 PER MINUTE',a)
  a=win(ct,12.9,16.8,.3);card(c,'MARCH EQUINOX','DAY AND NIGHT, ALMOST EQUAL',a)
  a=win(ct,28.2,35.2,.35);card(c,f'{940*dy/365:.0f} MILLION KM','AROUND THE SUN SO FAR',a)
  a=win(ct,36.2,40.3,.3);card(c,'TOTAL SOLAR ECLIPSE','AUGUST 12, 2026',a)
  a=win(ct,40.8,49,.35)
  if a>0:
    k=ez((ct-41)/5);x0,x1=440,600+45*k;y=CY+205;full(c,x1,y,26,(.96,.94,.88),(.80,.78,.74));earth(c,x0,y,30,t);c.new_path();c.set_source_rgba(*GO,a);c.set_line_width(4);c.move_to(x0+44,y);c.line_to(x1-40,y);c.stroke();card(c,'+3.8 CM','THE MOON\'S DISTANCE, PER YEAR',a)
  a=win(ct,52.6,58.3,.35);card(c,'1 LIGHT-DAY AWAY','VOYAGER 1  ·  NOVEMBER 18, 2026',a)
  if ct>=60:
    for i in range(14):
      s0=60.1+i*1.45;firework(c,160+(i*331)%780,[250,520,1120,330,640][i%5]+(i*37)%90,(ct-s0)/1.9,[(1,.8,.4),(1,.45,.5),(.5,.85,1),(.75,1,.6),(.9,.65,1)][i%5],i)
    for p,q,a1,b1 in((62.2,66.6,'37 MILLION HEARTBEATS','8 MILLION BREATHS'),(66.8,70.6,'940 MILLION KM','AROUND THE SUN'),(70.8,75.8,'7 BILLION KM','THROUGH THE GALAXY')):card(c,a1,b1,win(ct,p,q,.3))
    a=ez((ct-76)/.5);card(c,'HAPPY NEW LAP','2027',a)
  if ct<0:
    a=ez((t-.02)/.2)*ez(-ct/.4);text(c,'YOUR 2026',540,330,146,CRM,a,stroke=16);text(c,'IN 60 SECONDS',540,412,72,GO,a,stroke=12)
  else:
    s=min(60,int(ct));mono(c,f'{s//60}:{s%60:02d}',540,360,170,(1,.45,.38) if 50<=ct<60 else CRM,1,14);text(c,'1 SECOND = 6 DAYS' if ct<60 else '2026: COMPLETE',540,424,38,GO,1,stroke=8)
  caption(c,CH,ct,1420,GO,col=CRM,st=(.04,.05,.14));f.s.flush();return f.a
run(N,frame,DUR)
