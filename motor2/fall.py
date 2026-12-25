from common import *
N='fall';T0=7.4;DUR=T0+79;CH=chunks(N);Y=(1,.87,.3);random.seed(5)
WD=[('PHOBOS',.0057,(.42,.37,.36),(.62,.55,.52)),('MOON',1.62,(.36,.38,.44),(.75,.77,.82)),('MARS',3.71,(.62,.25,.14),(.93,.50,.30)),('EARTH',9.81,(.10,.36,.66),(.35,.72,.95)),('JUPITER',24.79,(.62,.42,.28),(.96,.78,.56)),('SUN',274.,(.85,.36,.04),(1,.80,.25))]
CW=180;TOP=500;BOT=1920;JY=900
ST=[[(random.random(),random.random(),random.uniform(.5,1)) for _ in range(46)] for _ in WD]
def fmt(d):return f'{d*100:.0f} cm' if d<1 else f'{d:.1f} m' if d<100 else f'{d:.0f} m' if d<1000 else f'{d/1000:.1f} km' if d<100000 else f'{d/1000:.0f} km'
def dist(g,ct):return .5*g*cl(ct,0,60)**2
def planet(c,i,x,y,r):
  n,g,a,b=WD[i]
  if n=='SUN':rad(c,x,y,r*1.5,[(0,(1,.8,.3,.8)),(.62,(1,.6,.1,.6)),(1,(1,.5,.1,0))])
  c.save()
  if n=='PHOBOS':
    c.new_path();P=[(r*(1+.13*math.sin(k*2.1)),k*6.283/11) for k in range(11)];[c.line_to(x+q*1.1*math.cos(w),y+q*.85*math.sin(w)) for q,w in P];c.close_path()
  else:c.new_path();c.arc(x,y,r,0,7)
  c.set_source_rgb(*b);c.fill_preserve();c.clip()
  if n=='EARTH':
    for p,q,s in((-.4,-.35,.42),(.35,.1,.46),(-.2,.6,.3)):circ(c,x+p*r,y+q*r,s*r,(.36,.72,.36))
  elif n=='JUPITER':
    for k,o in enumerate((-.62,-.25,.12,.5)):c.new_path();c.set_source_rgb(.76,.50,.33);c.rectangle(x-r,y+o*r,2*r,r*.17);c.fill()
    c.save();c.translate(x+r*.3,y+r*.32);c.scale(1,.6);circ(c,0,0,r*.24,(.82,.32,.2));c.restore()
  elif n in('PHOBOS','MOON','MARS'):
    for p,q,s in((-.3,-.25,.24),(.35,.05,.3),(-.1,.45,.17),(.2,-.55,.13)):circ(c,x+p*r,y+q*r,s*r,tuple(v*.82 for v in b))
    if n=='MARS':circ(c,x,y-r*1.02,r*.34,(1,1,1))
  c.new_path();c.set_source_rgba(0,0,0,.18);c.arc(x+r*.35,y+r*.3,r*1.25,0,7);c.arc_negative(x-r*.12,y-r*.1,r*1.08,7,0);c.fill();c.restore()
def jumper(c,x,y,s,t,wild,sm=0):
  c.save();c.translate(x,y);c.scale(s,s);c.rotate(.12*math.sin(t*(2+wild*5)));w=math.sin(t*(3+wild*16))*(.25+.55*wild)
  c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(21);c.set_source_rgb(.93,.94,.98);c.new_path()
  for sg in(-1,1):
    c.move_to(sg*22,-4);c.line_to(sg*(56+6*w),-(34+34*w*sg));c.move_to(sg*13,42);c.line_to(sg*(26+8*w),84+10*w*sg)
  c.stroke();rr(c,-29,-22,58,74,22);c.set_source_rgb(.97,.97,1);c.fill();rr(c,-17,6,34,22,6);c.set_source_rgb(.9,.35,.3);c.fill()
  circ(c,0,-48,37,(.97,.97,1));c.save();c.translate(0,-46);c.scale(1,.8);circ(c,0,0,28,(.10,.14,.26));c.restore()
  for sg in(-1,1):circ(c,sg*10,-48,5.5+2*wild,(1,1,1))
  c.new_path();c.set_source_rgb(1,1,1);c.set_line_width(4)
  if sm:c.arc(0,-40,8,.3,2.84);c.stroke()
  else:c.arc(0,-34,3+5*wild,0,7);c.fill()
  c.restore()
def book(c,x,y,t):
  c.save();c.translate(x,y);c.rotate(-.12+.05*math.sin(t*2));c.set_source_rgb(.85,.2,.25);rr(c,-34,-22,68,44,5);c.fill();c.set_source_rgb(1,1,.95);c.rectangle(-30,-18,28,36);c.rectangle(2,-18,28,36);c.fill();c.set_source_rgba(.3,.3,.35,.6);c.set_line_width(2)
  for k in range(4):c.move_to(-26,-11+k*7);c.line_to(-6,-11+k*7);c.move_to(6,-11+k*7);c.line_to(26,-11+k*7)
  c.stroke();c.restore()
def columns(c,ct,t):
  for i,(n,g,a,b) in enumerate(WD):
    x0=i*CW;d=dist(g,ct);v=g*cl(ct,0,60);k=1 if ct<60 else 0
    gr=C.LinearGradient(0,0,0,H);gr.add_color_stop_rgb(0,*b);gr.add_color_stop_rgb(.5,*a);gr.add_color_stop_rgb(1,*(q*.45 for q in a));c.set_source(gr);c.new_path();c.rectangle(x0,0,CW+1,H);c.fill()
    c.save();c.new_path();c.rectangle(x0,0,CW,H);c.clip()
    ppm=70.;off=d*ppm;ln=min(900,v*ppm/30*k*1.2)
    if i==0:base=0
    else:base=off
    for (u,w,z) in ST[i]:
      sp=min(base,1e9)*z
      y=(w*2300-sp)%2300-200 if v*ppm/30<1100 else (w*2300-t*2600*z*(1+min(3,math.log10(v))))%2300-200
      al=.16+.2*z;L=6+ln*z
      c.new_path();c.set_source_rgba(1,1,1,al);c.set_line_width(3+3*z);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x0+12+u*(CW-24),y-L/2);c.line_to(x0+12+u*(CW-24),y+L/2);c.stroke()
    # ledge everyone jumped from
    ly=JY+88-off*(1 if i else 1)
    if ly>-60 :
      c.new_path();c.set_source_rgb(*(q*.55 for q in a));c.rectangle(x0,ly,CW,34);c.fill();c.set_source_rgb(*b);c.rectangle(x0,ly,CW,10);c.fill()
      if i==0 or d<16:
        c.new_path();c.set_source_rgba(1,1,1,.65);c.set_line_width(3)
        for m in range(1,14):
          y=ly+m*ppm
          if y<H:c.move_to(x0,y);c.line_to(x0+22,y);c.stroke();text(c,f'{m} m',x0+28,y+8,22,(1,1,1),.75,al='l');c.new_path()
    wild=0 if ct<=0 else cl(math.log10(max(1,v))/4.2)
    jumper(c,x0+90,JY+(0 if ct>0 else 5*math.sin(t*4+i)),1.0,t+i,wild,1 if i==0 or ct<=0 else 0)
    if i==0 and 14<ct<60:book(c,x0+124,JY+18,t)
    if i==5 and ct>8:
      for q in range(5):
        u=((t*3+q*.2)%1);rad(c,x0+90+20*math.sin(q*9),JY-70-u*230,44*(1-u*.6),[(0,(1,.95,.6,.6*(1-u))),(1,(1,.6,.1,0))])
    c.restore();c.new_path();c.set_source_rgba(0,0,0,.35);c.rectangle(x0+CW-2,0,4,H);c.fill()
  c.new_path();gr=C.LinearGradient(0,0,0,TOP+40);gr.add_color_stop_rgba(0,.03,.04,.10,.97);gr.add_color_stop_rgba(.86,.03,.04,.10,.94);gr.add_color_stop_rgba(1,.03,.04,.10,0);c.set_source(gr);c.rectangle(0,0,W,TOP+40);c.fill()
  for i,(n,g,a,b) in enumerate(WD):
    x=i*CW+90;planet(c,i,x,560,46);text(c,n,x,652,30,(1,1,1),stroke=9);d=dist(g,ct)
    rr(c,x-84,1098,168,72,14);c.new_path() if ct<0 else None
    if ct>=0:rr(c,x-84,1098,168,72,14);c.set_source_rgba(.02,.03,.08,.80);c.fill();s=fmt(d);mono(c,s,x,1148,38 if len(s)<8 else 34,Y);v=g*cl(ct,0,60);vk=v*3.6;text(c,(f'{vk:.1f}' if vk<10 else f'{vk:,.0f}')+' km/h',x,1206,24,(1,1,1),.95,stroke=7)
def finale(c,ct,t):
  c.set_source_rgb(.04,.05,.12);c.paint();text(c,'HOW FAR YOU FELL',540,310,76,(1,1,1));text(c,'IN 60 SECONDS, WITHOUT AIR',540,366,38,Y)
  show=[61.6,63.6,65.6,67.2,69.0,70.6]
  for i,(n,g,a,b) in enumerate(WD):
    x=i*CW+90;d=dist(g,60);k=ez((ct-show[i])/(.5 if i<5 else 2.2));planet(c,i,x,470,48);text(c,n,x,566,29,(1,1,1))
    if k<=0:continue
    h=max(4,d/493200*620*k);gr=C.LinearGradient(0,600,0,600+h);gr.add_color_stop_rgb(0,*b);gr.add_color_stop_rgb(1,*a);rr(c,x-52,600,104,max(h,10),min(12,h/2.1)) if h>12 else c.rectangle(x-52,600,104,h);c.set_source(gr);c.fill()
    s=fmt(d*k if i==5 else d);yy=600+h+50;text(c,s,x if i<5 else x-4,yy if i<5 else 600+h+48,40 if len(s)<7 else 36,Y,k,stroke=8)
    if i==5:jumper(c,x,600+h-90,.72,t,1)
def frame(t):
  ct=t-T0;f=Fr(np.zeros((H,W,4),np.uint8));c=f.c
  if ct<61.3:columns(c,ct,t)
  else:finale(c,ct,t)
  if ct<0:
    a=ez((t-.02)/.2)*ez(-ct/.4);text(c,'60 SECONDS',540,360,150,(1,1,1),a,stroke=16);text(c,'OF FALLING ON 6 WORLDS',540,440,66,Y,a,stroke=12)
  elif ct<61.3:
    s=min(60,int(ct));pl=1+.05*math.exp(-6*(ct%1)) if 50<=ct<60 else 1;mono(c,f'{s//60}:{s%60:02d}',540,375,190*pl,(1,.4,.32) if ct>=50 else (1,1,1),1,14);text(c,'NO AIR  ·  CONSTANT GRAVITY',540,440,32,(.75,.82,1))
    a=win(ct,11.35,16.8)
    pill(c,'SUN: 17.7 KM ALREADY',540,1290,44,Y,a)
    a=win(ct,35,39.8);pill(c,'EARTH: FASTER THAN SOUND',540,1290,44,(.6,.9,1),a)
    a=win(ct,45,50.5);pill(c,'PHOBOS: LESS THAN 6 METERS',540,1290,44,(1,.88,.8),a)
  fl=1-(ct-61.3)/.35
  if ct>=61.3 and fl>0:c.new_path();c.set_source_rgba(1,1,1,fl);c.paint()
  caption(c,CH,ct,1405,Y);f.s.flush();return f.a
run(N,frame,DUR)
