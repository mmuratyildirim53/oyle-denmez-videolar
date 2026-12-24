from common import *
# 003: a highway that climbs straight up. Poster-flat look, cuts between chase cam, side cam and a to-scale map.
T0=6.4;DUR=T0+81.3;V=100/60;CH=chunks('drive');Y=(1,.86,.25);G=(0,.42,.27);F=1663
random.seed(21)
SK=[(0,(64,150,226),(176,222,250)),(9,(38,112,204),(150,208,246)),(16,(20,66,158),(112,178,238)),(24,(9,28,92),(74,142,224)),(34,(4,10,40),(46,108,204)),(50,(3,5,20),(32,84,180)),(100,(3,3,12),(26,70,160))]
def sk(h):
  h=cl(h,0,100)
  for a,b in zip(SK,SK[1:]):
    if a[0]<=h<=b[0]:k=(h-a[0])/(b[0]-a[0]);return [np.array(a[i])*(1-k)+np.array(b[i])*k for i in(1,2)]
ST=[(random.uniform(0,W),random.uniform(0,H),random.choice([1.3,1.8,2.6]),random.uniform(0,6)) for _ in range(230)]
def grad(top,bot,y0=0,y1=H,p=1.):
  k=np.clip((np.arange(H)-y0)/(y1-y0),0,1)[:,None]**p;b=top[None]*(1-k)+bot[None]*k
  o=np.zeros((H,W,4),np.uint8);o[...,2::-1]=np.clip(b,0,255).astype(np.uint8)[:,None,:];return o
def stars(c,h,t,ym=H):
  a=ez((h-19)/18)
  if a>0:
    for x,y,r,p in ST:
      if y<ym:circ(c,x,y,r,(1,1,1),a*(.55+.35*math.sin(t*1.5+p)))
def poly(c,ps,col,a=1):
  c.new_path();c.move_to(*ps[0]);[c.line_to(*p) for p in ps[1:]];c.close_path();c.set_source_rgba(*col,a);c.fill()
def cloud(c,x,y,s,a,col=(1,1,1)):
  for dx,dy,r in((-95,10,52),(-40,-22,72),(35,-34,82),(100,4,58),(10,18,64)):circ(c,x+dx*s,y+dy*s,r*s,tuple(q*.86 for q in col),a)
  for dx,dy,r in((-95,0,48),(-40,-32,66),(35,-44,76),(100,-6,52),(10,8,56)):circ(c,x+dx*s,y+dy*s,r*s,col,a)
def sign(c,l1,l2,x,y,a,s=1.,post=False):
  # green motorway sign used for every label
  if a<=0:return
  c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(50*s);w=c.text_extents(l1)[4];c.set_font_size(40*s);w=max(w,c.text_extents(l2)[4] if l2 else 0)+64*s;h=(150 if l2 else 92)*s
  if post:
    c.set_source_rgba(.6,.64,.68,a)
    for d in(-.3,.3):c.rectangle(x+w*d-6*s,y+h/2,12*s,400*s);c.fill()
  rr(c,x-w/2,y-h/2,w,h,20*s);c.set_source_rgba(*G,a);c.fill();rr(c,x-w/2+7*s,y-h/2+7*s,w-14*s,h-14*s,14*s);c.set_source_rgba(1,1,1,a);c.set_line_width(4*s);c.stroke()
  if l2:text(c,l1,x,y-10*s,50*s,(1,1,1),a);text(c,l2,x,y+46*s,40*s,Y,a)
  else:text(c,l1,x,y+18*s,50*s,(1,1,1),a)
def hud(c,ct,a=1):
  h=cl(ct,0,60)*V;last=ct>=50
  rr(c,215,212,650,262,30);c.set_source_rgba(*G,.97*a);c.fill();rr(c,225,222,630,242,22);c.set_source_rgba(1,1,1,a);c.set_line_width(6);c.stroke()
  s=min(60,int(ct));k=1+.05*math.exp(-6*(ct%1)) if last and ct<60 else 1
  mono(c,f'{s//60}:{s%60:02d}',540,362,158*k,(1,.78,.2) if last else (1,1,1),a);km=f'{h:.1f} km' if h<99.95 else '100 km'
  text(c,km,522,436,52,Y,a,al='r');text(c,f'{h/1.609344:.1f} mi' if h<99.95 else '62 mi',560,436,52,(.85,1,.9),a,al='l')
def carrear(c,x,y,s,t,brake=False):
  c.save();c.translate(x,y);c.scale(s,s)
  c.save();c.translate(0,112);c.scale(1,.16);circ(c,0,0,190,(0,0,0),.35);c.restore()
  for d in(-1,1):rr(c,d*118-29,40,58,82,14);c.set_source_rgba(.08,.08,.1,1);c.fill()
  c.new_path();c.move_to(-112,-40);c.curve_to(-96,-150,-84,-158,0,-160);c.curve_to(84,-158,96,-150,112,-40);c.close_path();c.set_source_rgba(.72,.1,.12,1);c.fill()
  c.new_path();c.move_to(-90,-46);c.curve_to(-78,-128,-70,-138,0,-140);c.curve_to(70,-138,78,-128,90,-46);c.close_path();c.set_source_rgba(.12,.2,.3,1);c.fill()
  poly(c,[(-60,-50),(-34,-134),(-6,-137),(-28,-50)],(.6,.8,.95),.35)
  circ(c,-34,-72,20,(.9,.72,.55));rr(c,-56,-54,44,14,6);c.set_source_rgba(.95,.8,.2,1);c.fill()
  rr(c,-152,-48,304,122,34);c.set_source_rgba(.93,.17,.17,1);c.fill();rr(c,-152,34,304,48,20);c.set_source_rgba(.2,.2,.24,1);c.fill()
  for d in(-1,1):
    rr(c,d*112-32,-28,64,32,10);c.set_source_rgba(*((1,.95,.6) if brake else (1,.55,.2)),1);c.fill()
    if brake:rad(c,d*112,-12,120,[(0,(1,.3,.2,.8)),(1,(1,.2,.1,0))])
    f=26+10*math.sin(t*50+d);poly(c,[(d*62-13,74),(d*62+13,74),(d*62,74+(0 if brake else f*1.8))],(1,.75,.2),.95)
  rr(c,-58,-14,116,44,8);c.set_source_rgba(1,1,1,1);c.fill();text(c,'60 SEC',0,20,29,(.1,.1,.15));c.restore()
def carside(c,x,y,s,rot,t,flame=1):
  # origin = contact point between the wheels, nose toward +x
  c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
  if flame:
    f=60+22*math.sin(t*47);poly(c,[(-150,-52),(-150,-26),(-150-f*1.5,-39)],(1,.5,.12));poly(c,[(-150,-47),(-150,-31),(-150-f*.8,-39)],(1,.92,.5))
  c.new_path();c.move_to(-98,-84);c.curve_to(-80,-146,-66,-152,-10,-152);c.curve_to(34,-152,48,-140,84,-84);c.close_path();c.set_source_rgba(.72,.1,.12,1);c.fill()
  c.new_path();c.move_to(-82,-86);c.curve_to(-68,-134,-60,-138,-16,-138);c.line_to(-16,-86);c.close_path();c.move_to(-4,-138);c.curve_to(28,-138,38,-128,64,-86);c.line_to(-4,-86);c.close_path();c.set_source_rgba(.55,.8,.95,1);c.fill()
  circ(c,14,-104,17,(.9,.72,.55));c.set_source_rgba(.2,.12,.1,1);c.arc(14,-108,18,math.pi,2*math.pi);c.fill()
  c.new_path();c.move_to(-150,-30);c.line_to(-150,-72);c.curve_to(-140,-92,-60,-92,80,-90);c.curve_to(140,-84,158,-70,158,-30);c.close_path();c.set_source_rgba(.93,.17,.17,1);c.fill()
  c.rectangle(-150,-40,308,14);c.set_source_rgba(.2,.2,.24,1);c.fill();rr(c,134,-72,24,18,7);c.set_source_rgba(1,.95,.65,1);c.fill();rr(c,-152,-74,16,20,5);c.set_source_rgba(1,.5,.2,1);c.fill()
  for d in(-92,92):
    circ(c,d,-28,31,(.08,.08,.1));circ(c,d,-28,15,(.8,.82,.86));an=t*30
    c.set_source_rgba(.3,.3,.35,1);c.set_line_width(5);c.move_to(d-13*math.cos(an),-28-13*math.sin(an));c.line_to(d+13*math.cos(an),-28+13*math.sin(an));c.stroke()
  c.restore()
# ---------- chase camera ----------
def bend(ct):return 9*math.sin(ct*.55)+5*math.sin(ct*.23+1)
def P(u,z,ct,hgt=0):
  # u in road half-widths, z depth (car at 1)
  x=540+bend(ct)*max(0,z-1)**1.02*1.25+u*395/z;y=655+530/z-4.2*max(0,z-1)**1.35-hgt*395/z;return x,y
CLD=[(random.uniform(.15,12.5),random.choice([-1,1])*random.uniform(2.2,5.5),random.uniform(-1.6,1.6),random.uniform(.8,1.5)) for _ in range(46)]
MET=[(random.uniform(30,48.5),random.choice([random.uniform(-250,150),random.uniform(500,950)]),random.uniform(430,900),random.uniform(.5,1)) for _ in range(120)]
def chase(t,ct):
  h=cl(ct,0,60)*V;a,b=sk(h);f=Fr(grad(a,b*.55+a*.45 if h>20 else b,300,1700));c=f.c;stars(c,h,t);sp=6.;d=min(ct,60)*sp
  for m,x,y,L_ in MET:
    q=ct-m
    if 0<q<.75:
      k=q/.75;X,Y0=x+520*k*L_,y+330*k*L_;g=C.LinearGradient(X,Y0,X-300*L_,Y0-190*L_);al=math.sin(math.pi*k);g.add_color_stop_rgba(0,1,.95,.7,al);g.add_color_stop_rgba(1,1,.5,.2,0);c.new_path();c.set_source(g);c.set_line_width(8*L_);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(X,Y0);c.line_to(X-300*L_,Y0-190*L_);c.stroke();circ(c,X,Y0,7*L_,(1,1,.9),al)
  far=[]
  for ch,u,hg,s in CLD:
    z=1+(ch/V-ct)*2.4
    if .35<z<16:far.append((z,u,hg,s))
  far.sort(reverse=True)
  def cl_(lo,hi):
    for z,u,hg,s in far:
      if lo<=z<hi:x,y=P(u,z,ct,hg);cloud(c,x,y,3.0*s/z,.95*ez((16-z)/5)*ez((z-.35)/.3))
  cl_(6,99)
  zm=1.75+max(0,60-ct)*sp;zs=[min(q,max(9,zm)) for q in [24,20,17,14.5,12.5,11,10,9]]
  # solid far part, then world-aligned cells
  L1=[P(-1,z,ct) for z in zs];R1=[P(1,z,ct) for z in zs];poly(c,L1+R1[::-1],(.27,.29,.34))
  cell=.5;i1=int((d+9)/cell);i0=int((d+.40)/cell)
  for i in range(i1,i0-1,-1):
    zf=min(9,zm,(i+1)*cell-d);zn=max(.40,i*cell-d)
    if zf<=zn:continue
    q=lambda u0,u1,col:poly(c,[P(u0,zn,ct),P(u1,zn,ct),P(u1,zf,ct),P(u0,zf,ct)],col)
    x0,y0=P(-1.12,zn,ct);x1,y1=P(1.12,zn,ct);x2,y2=P(1.12,zf,ct);x3,y3=P(-1.12,zf,ct)
    poly(c,[(x0,y0),(x1,y1),(x1,y1+34/zn),(x0,y0+34/zn)],(.13,.14,.18));poly(c,[(x0,y0+1),(x1,y1+1),(x2,y2),(x3,y3)],(.93,.93,.95) if i%2 else (.9,.2,.2))
    q(-1,1,(.29,.31,.36) if i%4<2 else (.27,.29,.34));q(-.93,-.89,(1,1,1));q(.89,.93,(1,1,1))
    if i%4<2:q(-.03,.03,(1,.8,.2))
  cl_(1.6,6)
  # kilometre posts every 5 km
  for k in range(5,100,5):
    z=1+(k/V-ct)*sp
    if .5<z<22:
      x,y=P(1.55*(1 if k%10 else -1),z,ct);s=1.5/z;c.set_source_rgba(.75,.78,.82,1);c.rectangle(x-7*s,y-190*s,14*s,190*s);c.fill();rr(c,x-78*s,y-290*s,156*s,104*s,14*s);c.set_source_rgba(1,1,1,1);c.fill();rr(c,x-70*s,y-282*s,140*s,88*s,10*s);c.set_source_rgba(*G,1);c.fill();text(c,f'{k}',x,y-213*s,74*s,(1,1,1))
  z=1.75+max(0,60-ct)*sp
  if z<24:
    x,y=P(0,z,ct);y+=.2*395/z;s=395/z
    for i in range(10):poly(c,[(x-1.05*s+i*.21*s,y-.42*s),(x-1.05*s+(i+1)*.21*s,y-.42*s),(x-1.05*s+(i+1)*.21*s,y-.18*s),(x-1.05*s+i*.21*s,y-.18*s)],(.95,.2,.2) if i%2 else (1,1,1))
  if ct<60:
    for i in range(16):
      an=i*2.399+.4;r=((ct*1.9+i*.37)%1);X,Yy=540+math.cos(an)*(200+900*r),720+math.sin(an)*(160+1300*r)
      if abs(X-540)<330:continue
      k=.14*r*(1-ez((h-30)/45)*.6);c.new_path();c.set_source_rgba(1,1,1,k);c.set_line_width(5);c.move_to(X,Yy);c.line_to(X+math.cos(an)*150*r,Yy+math.sin(an)*210*r);c.stroke()
  carrear(c,540+22*math.sin(ct*1.1),1085+4*math.sin(t*37),1.0,t);cl_(.35,1.6);return f
# ---------- side camera ----------
def side(t,ct,fall=None):
  h=cl(ct,0,60)*V;dip=math.acos(6371/(6371+h));a,b=sk(h);hz=1000+math.tan(dip)*F;f=Fr(grad(a,b,hz-(900-7*h if h<60 else 480),hz,2.2));c=f.c;stars(c,h,t,hz-60)
  if h>9:rad(c,880,640,250,[(0,(1,1,.95,1)),(.17,(1,1,.9,1)),(.2,(1,.95,.7,.45)),(1,(1,.9,.6,0))])
  hor=lambda x:F*math.tan(dip)/math.cos(math.atan((x-540)/F))+1000
  pts=[(x,hor(x)) for x in range(0,W+40,40)]
  g=C.LinearGradient(0,hz-80,0,hz+16);g.add_color_stop_rgba(0,.45,.75,1,0);g.add_color_stop_rgba(1,.85,.96,1,.95);c.new_path();c.move_to(0,H);[c.line_to(x,y-90) for x,y in pts];c.line_to(W,H);c.set_source(g);c.fill()
  g=C.LinearGradient(0,hz,0,H);g.add_color_stop_rgb(0,.62,.82,.95);g.add_color_stop_rgb(.12,.24,.52,.78);g.add_color_stop_rgb(1,.07,.25,.5);c.new_path();c.move_to(0,H);[c.line_to(*p) for p in pts];c.line_to(W,H);c.close_path();c.set_source(g);c.fill()
  random.seed(5)
  for i in range(34):
    q=random.random();x=random.uniform(-80,W+80);r=random.uniform(60,220)*(.35+q);y=hor(cl(x,0,W))+18+q**1.4*(H-hz);c.save();c.translate(x,y);c.scale(1,.13+.12*q);circ(c,0,0,r,(1,1,1),.5);circ(c,r*.7,40,r*.7,(1,1,1),.42);c.restore()
  if 4.4<ct<9:
    y=880+(ct-5.31)*430;c.save();c.translate(270,y);pk=[(0,0),(55,95),(40,130),(130,260),(215,330),(330,560),(1050,2600),(-1100,2600),(-420,640),(-260,420),(-190,330),(-95,190),(-70,120)]
    poly(c,pk,(.36,.42,.55));poly(c,[(0,0),(55,95),(40,130),(130,260),(215,330),(330,560),(1050,2600),(200,2600),(60,700),(90,430),(10,250),(20,120)],(.27,.32,.45))
    poly(c,[(0,0),(55,95),(40,130),(130,260),(60,300),(35,240),(-15,330),(-60,250),(-120,320),(-190,330),(-95,190),(-70,120)],(.96,.98,1));poly(c,[(0,0),(55,95),(40,130),(130,260),(60,300),(35,240),(10,250),(20,120)],(.78,.86,.96))
    c.restore();cloud(c,120,y+760,2.4,.95);cloud(c,470,y+840,2.8,.95)
  if 5.9<ct<9.1:
    u=ct-5.9;x=-220+425*ez(u/.9);y=850+(ct-6.78)*(40 if ct<8.3 else 40+900*(ct-8.3));fl=math.sin(t*7);c.save();c.translate(x,y);c.scale(1.12,1.12)
    for d in(1,-1):
      c.new_path();c.move_to(-34,-6);c.curve_to(-60,-90*fl-20,-40,-190*fl-10,-90*1,-215*fl-(0 if d>0 else 14));c.line_to(-52,-222*fl);c.line_to(-36,-196*fl);c.line_to(-6,-206*fl);c.curve_to(22,-130*fl,40,-60*fl,42,0);c.close_path();c.set_source_rgba(*((.3,.22,.17) if d>0 else (.2,.15,.12)),1);c.fill();c.translate(12,-6)
    c.translate(-24,12);c.new_path();c.move_to(-120,14);c.line_to(-124,-14);c.curve_to(-60,-26,20,-34,70,-14);c.curve_to(98,-6,112,-20,122,-26);c.curve_to(150,-34,160,-14,146,-4);c.curve_to(120,16,60,38,-10,30);c.curve_to(-60,26,-90,20,-120,14);c.set_source_rgba(.42,.31,.23,1);c.fill();circ(c,78,0,22,(.93,.9,.84));circ(c,134,-18,18,(.85,.72,.62));poly(c,[(148,-26),(182,-10),(170,4),(146,-6)],(.95,.72,.3));circ(c,140,-22,4,(.05,.05,.05));c.restore()
  if 14.3<ct<20.3:
    x=-520+740*ez((ct-14.5)/1.1)+(ct-15.6)*12*(ct>15.6)+max(0,ct-18.4)**2*700;y=850+(ct-15.56)*(18 if ct<18.6 else 18+200*(ct-18.6));c.save();c.translate(x,y);c.scale(.84,.55)
    for d in(-88,88):
      g=C.LinearGradient(-330,0,-150,0);g.add_color_stop_rgba(0,1,.5,.1,0);g.add_color_stop_rgba(1,1,.85,.4,1);c.new_path();c.set_source(g);c.move_to(-330,d);c.line_to(-150,d-17);c.line_to(-150,d+17);c.fill()
    poly(c,[(290,0),(200,-16),(60,-24),(-40,-60),(-120,-170),(-172,-170),(-168,-60),(-215,0),(-168,60),(-172,170),(-120,170),(-40,60),(60,24),(200,16)],(.09,.1,.13))
    for d in(-88,88):rr(c,-160,d-21,150,42,20);c.set_source_rgba(.16,.17,.21,1);c.fill();poly(c,[(-10,d-14),(26,d),(-10,d+14)],(.25,.27,.32));poly(c,[(-150,d-3),(-60,d-3),(-60,d+3),(-150,d+3)],(.35,.38,.45))
    poly(c,[(230,-8),(190,-12),(182,0),(190,12),(230,8)],(.45,.65,.8));c.restore()
  if 29.4<ct<35.5:
    y=760+(ct-32.22)*410;x=275;q=C.RadialGradient(x-60,y-80,20,x,y,240);q.add_color_stop_rgba(0,1,1,1,.92);q.add_color_stop_rgba(1,.62,.78,.95,.6);c.new_path();c.set_source(q);c.move_to(x,y+330);c.curve_to(x-60,y+230,x-215,y+120,x-215,y-20);c.curve_to(x-215,y-270,x+215,y-270,x+215,y-20);c.curve_to(x+215,y+120,x+60,y+230,x,y+330);c.fill();c.set_source_rgba(1,1,1,.5);c.set_line_width(3)
    for k in(-120,-45,45,120):c.move_to(x,y+330);c.curve_to(x+k*.4,y+230,x+k*1.35,y+90,x+k,y-150);c.stroke()
    c.move_to(x,y+330);c.line_to(x,y+470);c.stroke();rr(c,x-24,y+470,48,40,8);c.set_source_rgba(1,.6,.2,1);c.fill()
  if 46<ct<54:
    y0=940+(ct-48)*170
    for i in range(26):
      yy=y0+(i-13)*13+8*math.sin(i*2.1);c.new_path();c.set_line_width(5+7*abs(math.sin(i*1.7)));c.set_source_rgba(.55+.3*math.sin(i*.9)**2,.9,1,.34+.4*math.sin(i*1.3+t*.8)**2)
      for x in range(-20,W+40,30):c.line_to(x,yy+26*math.sin(x*.006+i*.25+t*.6)+9*math.sin(x*.021+i+t))
      c.stroke()
    rad(c,540,y0,620,[(0,(.4,.85,1,.22)),(1,(.4,.85,1,0))])
  # vertical road slab
  end=ct>=60;x0,x1=640,692;top=560 if end else -10
  c.rectangle(x0,top,x1-x0,H-top);c.set_source_rgba(.3,.32,.38,1);c.fill();c.rectangle(x0,top,9,H-top);c.set_source_rgba(1,1,1,1);c.fill();sc=(min(ct,60)*1500)%180
  for i in range(-1,12):
    y=i*180+sc
    if y>top:c.rectangle(x1-14,y,14,90);c.set_source_rgba(.92,.22,.22,1);c.fill()
  if not end:
    for i in range(9):
      y=(i*283+ct*(2600+i*130))%(H+500)-400;x=(i*337)%W
      if not 560<x<760:c.set_source_rgba(1,1,1,.16);c.set_line_width(4);c.new_path();c.move_to(x,y);c.line_to(x,y+240);c.stroke()
  else:
    for i in range(6):poly(c,[(x0-150+i*34,top-14),(x0-116+i*34,top-14),(x0-116+i*34,top+16),(x0-150+i*34,top+16)],(.95,.2,.2) if i%2 else (1,1,1))
  if fall is None:carside(c,x0,890+4*math.sin(t*33)*(not end)+(26*math.exp(-6*(ct-60))*math.cos(18*(ct-60)) if end else 0),1.12,-math.pi/2,t,0 if end else 1)
  else:
    if fall<0:carside(c,x0-3*max(0,1+fall)*math.sin(t*40),890,1.12,-math.pi/2-.10*ez(1+fall/1.2),t,0)
    else:carside(c,x0-190*(1-math.exp(-2*fall)),890+520*fall**2,1.12*(1/(1+.18*fall)),-math.pi/2-.1-1.5*fall-1.1*fall**2,t,0)
  return f
# ---------- to-scale map ----------
def smap(t,ct):
  u=ct-67.3;s=9*(1-ez(u/1.7))+1.52*ez(u/1.7);gy=1285;R=6371*s;f=Fr(grad(np.array([3,3,12]),np.array([10,16,44])));c=f.c;stars(c,60,t,gy-60)
  for k,al in((100,.16),(70,.2),(45,.25),(25,.35),(12,.5)):c.new_path();c.arc(540,gy+R,R+k*s,0,7);c.set_source_rgba(.3,.62,1,al);c.fill()
  c.new_path();c.arc(540,gy+R,R,0,7);c.set_source_rgba(.1,.36,.66,1);c.fill();c.save();c.arc(540,gy+R,R,0,7);c.clip()
  poly(c,[(-20,gy-20),(330,gy-20),(400,gy+70),(300,gy+130),(360,gy+250),(120,gy+330),(-20,gy+260)],(.25,.58,.36));poly(c,[(700,gy-20),(1100,gy-20),(1100,gy+210),(900,gy+260),(760,gy+130)],(.25,.58,.36));c.restore()
  yc=gy-100*s;c.set_source_rgba(.85,.87,.92,1);c.set_line_width(10);c.move_to(330,gy+6);c.line_to(330,yc);c.stroke()
  c.new_path();c.arc(540,gy+R,R+100*s,0,7);c.set_source_rgba(*Y,.9);c.set_line_width(4);c.set_dash([18,12]);c.stroke();c.set_dash([])
  carside(c,330,yc+16,.42,-math.pi/2,t,0);a=ez((u-1)/.6);text(c,'YOU: 100 km',372,yc-16,42,Y,a,al='l',stroke=9)
  yi=gy-420*s
  if a>0:
    c.new_path();c.arc(540,gy+R,R+420*s,0,7);c.set_source_rgba(1,1,1,.45*a);c.set_line_width(3);c.set_dash([10,14]);c.stroke();c.set_dash([])
    # clear of the orbit label; speed is 4.7x the car's old speed on this map's (sped-up) clock
    x=max(-300,(ct-68.4)*150-40);Yi=yi+(x-540)**2/2/(R+420*s);c.save();c.translate(x,Yi);c.scale(.85,.85);rad(c,0,0,150,[(0,(1,1,1,.3*a)),(1,(1,1,1,0))])
    for d in(-104,-72,72,104):rr(c,d-13,-62,26,124,3);c.set_source_rgba(.95,.68,.25,a);c.fill();c.set_source_rgba(.5,.3,.1,a);c.set_line_width(2);[(c.move_to(d-13,q),c.line_to(d+13,q)) for q in range(-50,60,14)];c.stroke()
    c.rectangle(-118,-5,236,10);c.set_source_rgba(.8,.83,.88,a);c.fill();rr(c,-42,-16,84,32,12);c.set_source_rgba(.95,.96,1,a);c.fill();rr(c,-12,-44,24,88,10);c.set_source_rgba(.82,.85,.9,a);c.fill();c.restore()
    text(c,'SPACE STATION: 420 km',540,yi+116,42,(1,1,1),a,stroke=9)
    b=ez((ct-69)/.5)
    if b>0 and s<2:
      X=880;c.set_source_rgba(1,.45,.35,b);c.set_line_width(7);c.new_path();c.move_to(X,yc-8);c.line_to(X,yi+145);c.stroke();poly(c,[(X-20,yi+160),(X+20,yi+160),(X,yi+128)],(1,.45,.35),b);text(c,'+3 min 12 s',X-28,(yc+yi)/2+78,48,(1,.6,.5),b,al='r',stroke=10)
  return f
# ---------- opening ----------
def intro(t,ct):
  f=Fr(grad(np.array([64,150,226]),np.array([255,226,186]),200,1350));c=f.c;rad(c,200,690,260,[(0,(1,1,.9,1)),(.25,(1,.95,.7,.9)),(1,(1,.85,.6,0))])
  cloud(c,260+t*9,880,1.1,.9);cloud(c,930-t*6,900,1.0,.85)
  for k,(col,y0,am) in enumerate((((.55,.72,.8),1060,60),((.4,.64,.52),1130,42),((.3,.56,.36),1215,26))):
    c.new_path();c.move_to(0,H);[c.line_to(x,y0-am*math.sin(x*.006+k*2)-am*.4*math.sin(x*.017+k)) for x in range(0,W+30,30)];c.line_to(W,H);c.close_path();c.set_source_rgba(*col,1);c.fill()
  for i in range(9):
    x=40+i*62;hh=60+(i*37%80);c.rectangle(x,1215-hh,46,hh+20);c.set_source_rgba(.95,.9,.82,1);c.fill();poly(c,[(x-6,1215-hh),(x+23,1183-hh),(x+52,1215-hh)],(.85,.4,.3))
  random.seed(8)
  for i in range(26):
    x,y=random.uniform(0,W),random.uniform(1330,1880);q=(y-1200)/500
    c.rectangle(x-5*q,y,10*q,40*q);c.set_source_rgba(.4,.28,.2,1);c.fill();poly(c,[(x-38*q,y+10*q),(x+38*q,y+10*q),(x,y-90*q)],(.2,.44+.04*(i%3),.3))
  # road: flat, quarter turn, vertical
  gy,xv,r=1235,800,250
  def road(w,col,dash=None):
    c.new_path();c.move_to(-20,gy);c.line_to(xv-r,gy);c.arc_negative(xv-r,gy-r,r,math.pi/2,0);c.line_to(xv,-20);c.set_source_rgba(*col,1);c.set_line_width(w);c.set_dash(dash or []);c.stroke();c.set_dash([])
  c.save();c.translate(0,26);road(56,(.2,.22,.27));c.restore();c.save();c.translate(0,24);road(46,(.32,.34,.4));road(6,(1,.8,.2),[40,34]);c.restore()
  u=max(0,(ct+1.25)/1.25);L_=1750*u**2.2;x=235+L_;an=0;y=gy
  if x>xv-r:
    q=(x-(xv-r))/r
    if q<math.pi/2:an=-q;x,y=xv-r+r*math.sin(q),gy-r+r*math.cos(q)
    else:an=-math.pi/2;y=gy-r-(q-math.pi/2)*r;x=xv
  for i in range(7):
    k=(t*1.3+i/7)%1
    if u==0:circ(c,235-180-60*k,gy-40-50*k,10+26*k,(1,1,1),.5*(1-k))
  carside(c,x,y+(2*math.sin(t*40) if u==0 else 0),1.05,an,t,1 if u>0 else 0)
  a=ez((t+.2)/.2)*ez(-ct/.3);rr(c,75,232,930,290,34);c.set_source_rgba(*G,.98*a);c.fill();rr(c,87,244,906,266,26);c.set_source_rgba(1,1,1,a);c.set_line_width(7);c.stroke()
  text(c,'60 SECONDS',540,378,132,(1,1,1),a);text(c,'STRAIGHT UP TO SPACE',540,468,68,Y,a);return f
CUTS=[(0,chase),(4.5,side),(9.1,chase),(14.4,side),(20.2,chase),(29.5,side),(37.9,chase),(46.6,side),(53.6,chase),(60.15,side),(67.3,smap)]
def frame(t):
  ct=t-T0
  if ct<0:f=intro(t,ct)
  elif ct>=77.4:f=side(t,60.5+ct-77.4,ct-79.0)
  else:f=[g for a,g in CUTS if a<=ct][-1](t,ct)
  c=f.c
  for l1,l2,y,a,b in (('BURJ KHALIFA × 2','1.7 km UP',590,.9,4.1),('EVEREST','8.8 km',590,4.8,6.5),("RÜPPELL'S VULTURE",'11.3 km',590,6.8,9.0),('ARMSTRONG LINE','19 km: WATER BOILS',590,10.6,14.3),('SR-71 BLACKBIRD','25.9 km',590,15.1,19.9),('BLACK SKY AT NOON','THE AIR IS RUNNING OUT',590,21.2,24.4),('6,000 km/h','SPEED LIMIT: NONE',590,24.9,29.2),('HALFWAY','99.9% OF THE AIR IS BELOW',1190,30.1,33.9),('HIGHEST BALLOON','53.7 km',590,31.3,37.8),('METEOR ZONE','50 to 80 km',590,39.3,43.6),('HIGHEST CLOUDS','80 km · −85 °C',590,47.7,53.2),('ROAD ENDS','100 km',590,54.6,58.4),('WELCOME TO SPACE','KÁRMÁN LINE',1190,60.6,63.6),('100 km AT 100 km/h','= 1 HOUR',1190,63.9,67.1)):
    if a<ct<b:
      x=540 if y<1000 else 520;sign(c,l1,l2,x,y-(1-ez((ct-a)/.25))*40,win(ct,a,b,.22))
  if ct>0:hud(c,ct)
  if ct>71.5 and ct<76.2:sign(c,'17,500 mph','SIDEWAYS',300,870,win(ct,71.6,76.1,.25),.8)
  caption(c,CH,ct,1400,Y)
  for a,_ in CUTS[1:]+[(77.4,0)]:
    if 0<=ct-a<.13:c.set_source_rgba(1,1,1,.35*(1-(ct-a)/.13));c.paint()
  f.s.flush();return f.a
run('drive',frame,DUR)
