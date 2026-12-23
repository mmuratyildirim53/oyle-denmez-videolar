from common import *
T0=6.0;DUR=T0+70.2;MAX=10935;V=MAX/60;CH=chunks('ocean');Y=(.45,.95,1);PPM=2.;CY=930
random.seed(9);rng=np.random.default_rng(9)
KEY=[(0,(24,150,196)),(120,(12,104,160)),(320,(7,58,104)),(700,(4,26,54)),(1100,(3,11,26)),(4000,(2,7,18)),(6000,(5,5,16)),(9000,(7,4,12)),(12000,(5,3,9))]
def wc(d):
  d=max(0,d)
  for (a,p),(b,q) in zip(KEY,KEY[1:]):
    if a<=d<=b:k=(d-a)/(b-a);return [p[i]*(1-k)+q[i]*k for i in range(3)]
  return KEY[-1][1]
SN=[(random.uniform(0,W),random.uniform(0,2300),random.uniform(.25,1.0),random.uniform(0,6)) for _ in range(150)]
VIG=np.zeros((H,W,4),np.uint8)
CR=[(random.uniform(700,10700),random.choice([-1,1])*random.uniform(260,440),random.choice('jjsfl'),random.random()) for _ in range(46)]
def sy(m,d):return CY+(m-d)*PPM
def capsule(c,x,y,t,deep,lamp):
  if lamp>0:
    g=C.LinearGradient(x,y+90,x,y+640);g.add_color_stop_rgba(0,1,.97,.8,.42*lamp);g.add_color_stop_rgba(1,1,.97,.8,0);c.new_path();c.move_to(x-46,y+92);c.line_to(x-250,y+640);c.line_to(x+250,y+640);c.line_to(x+46,y+92);c.close_path();c.set_source(g);c.fill()
    rad(c,x,y,330,[(0,(1,.85,.55,.3*lamp)),(1,(1,.85,.55,0))])
  c.new_path();c.set_source_rgba(.75,.8,.85,.9);c.set_line_width(5);c.move_to(x,y-110);c.line_to(x,-10);c.stroke()
  g=C.LinearGradient(x-90,0,x+90,0)
  for o,v in((0,.35),(.3,.95),(.6,.8),(1,.28)):g.add_color_stop_rgba(o,v,v*.8,v*.32,1)
  rr(c,x-88,y-105,176,46,20);c.set_source(g);c.fill();rr(c,x-88,y+58,176,42,18);c.set_source(g);c.fill()
  rr(c,x-76,y-64,152,126,26);q=C.RadialGradient(x,y-10,8,x,y,110);q.add_color_stop_rgba(0,1,.95,.75,1);q.add_color_stop_rgba(1,.85,.55,.22,1);c.set_source(q);c.fill()
  # passenger
  c.set_source_rgba(.13,.1,.12,1);c.arc(x,y-14,17,0,7);c.fill();rr(c,x-24,y+6,48,56,18);c.fill()
  c.set_source_rgba(.9,.75,.3,1);c.set_line_width(7)
  for dx in(-76,-36,36,76):c.move_to(x+dx,y-62);c.line_to(x+dx,y+60)
  c.stroke();c.set_source_rgba(1,1,1,.25);c.set_line_width(6);c.move_to(x-60,y-40);c.line_to(x-60,y+28);c.stroke()
  for dx in(-46,46):circ(c,x+dx,y+99,11,(1,1,.9),1)
def whale(c,x,y,s,a,t):
  c.save();c.translate(x,y);c.scale(s,s);w=6*math.sin(t*2.4);rad(c,0,0,330,[(0,(.4,.75,.9,.25*a)),(1,(.4,.75,.9,0))])
  g=C.LinearGradient(0,-60,0,70);g.add_color_stop_rgba(0,.42,.5,.58,a);g.add_color_stop_rgba(1,.78,.83,.86,a);c.set_source(g)
  c.new_path();c.move_to(-262,8);c.curve_to(-235,-8,-215,-12,-196,-22);c.curve_to(-165,-62,-60,-72,20,-58);c.curve_to(110,-46,190,-20,238,-4+w);c.line_to(292,-34+w);c.curve_to(286,-10+w,280,2+w,268,8+w);c.curve_to(282,20+w,290,34+w,292,48+w);c.line_to(234,14+w);c.curve_to(170,34,80,62,-20,62);c.curve_to(-120,62,-180,44,-205,24);c.curve_to(-225,18,-245,18,-262,8);c.fill()
  c.set_source_rgba(.36,.43,.5,a);c.move_to(92,-50);c.curve_to(112,-78,128,-84,144,-84);c.curve_to(136,-62,138,-48,142,-38);c.fill();c.move_to(-90,44);c.curve_to(-70,84,-46,104,-24,108);c.curve_to(-34,84,-36,62,-44,50);c.fill()
  c.set_source_rgba(1,1,1,.35*a);c.set_line_width(2.5)
  for i in range(5):c.move_to(-60+i*38,-36+i*3);c.line_to(-36+i*38,-18-i*4)
  c.stroke();circ(c,-168,-6,6,(.05,.05,.08),a);c.restore()
def titanic(c,x,y,a):
  c.save();c.translate(x,y);rad(c,0,-30,430,[(0,(.3,.65,.7,.3*a)),(1,(.3,.65,.7,0))])
  c.new_path();c.set_source_rgba(.2,.17,.15,a);c.move_to(-540,86);c.curve_to(-300,60,-100,92,60,72);c.curve_to(250,58,420,92,540,80);c.line_to(540,124);c.line_to(-540,124);c.fill()
  g=C.LinearGradient(0,-70,0,90);g.add_color_stop_rgba(0,.62,.42,.28,a);g.add_color_stop_rgba(1,.24,.15,.12,a)
  c.set_source(g);c.move_to(-300,-52);c.line_to(26,-30);c.line_to(8,-6);c.line_to(36,18);c.line_to(16,42);c.line_to(42,80);c.line_to(-262,84);c.curve_to(-280,40,-290,0,-300,-52);c.fill()
  c.move_to(110,10);c.line_to(136,-14);c.line_to(128,14);c.line_to(300,30);c.curve_to(296,60,280,80,262,88);c.line_to(118,86);c.line_to(130,52);c.fill()
  c.set_source_rgba(.72,.55,.4,a);c.rectangle(-190,-72,176,28);c.fill();c.rectangle(-170,-94,130,22);c.fill();c.set_source_rgba(.5,.3,.2,a);c.move_to(-120,-94);c.line_to(-110,-146);c.line_to(-78,-146);c.line_to(-82,-94);c.fill()
  c.set_line_width(5);c.move_to(-236,-50);c.line_to(-206,-160);c.stroke()
  for i in range(17):circ(c,-272+i*17,2+i*1.1,3.6,(.08,.06,.06),a)
  c.set_source_rgba(.75,.38,.18,.8*a);c.set_line_width(3)
  for i in range(16):c.move_to(-280+i*18,-46+i);c.line_to(-280+i*18,-24+(i*37%23));
  c.stroke();c.restore()
def snail(c,x,y,s,a,t):
  c.save();c.translate(x,y);c.scale(s,s);rad(c,0,0,260,[(0,(1,.75,.8,.3*a)),(1,(1,.75,.8,0))]);w=lambda k:12*k*math.sin(t*5-k*2.2)
  c.new_path();c.set_source_rgba(1,.78,.8,.42*a);c.move_to(-60,-48);c.curve_to(20,-78,130,-40+w(.6),225,w(1.3));c.curve_to(130,44+w(.6),20,72,-60,44);c.fill()
  g=C.LinearGradient(-130,0,200,0);g.add_color_stop_rgba(0,1,.87,.86,a);g.add_color_stop_rgba(1,.95,.62,.68,.75*a);c.set_source(g)
  c.move_to(-138,4);c.curve_to(-138,-50,-84,-62,-40,-48);c.curve_to(30,-32,120,-14+w(.6),212,w(1.3));c.curve_to(120,16+w(.6),30,36,-40,46);c.curve_to(-90,58,-138,46,-138,4);c.fill()
  c.set_source_rgba(1,.72,.76,.75*a);c.move_to(-58,14);c.curve_to(-30,20,0,50,8,76+w(.4));c.curve_to(-30,78,-62,52,-66,26);c.fill()
  circ(c,-104,-14,9,(.1,.06,.1),a);circ(c,-107,-17,3,(1,1,1),a);c.set_source_rgba(.6,.3,.35,a);c.set_line_width(3.5);c.arc(-122,10,16,.3,1.6);c.stroke();c.restore()
def life(c,k,x,y,a,t,p):
  if k=='j':
    co=(.55+.4*p,.6,1);rad(c,x,y,95,[(0,(*co,.3*a)),(1,(*co,0))]);q=1+.12*math.sin(t*4+p*9)
    c.new_path();c.move_to(x-34*q,y);c.curve_to(x-34*q,y-52/q,x+34*q,y-52/q,x+34*q,y);c.curve_to(x+16,y+9,x-16,y+9,x-34*q,y);c.set_source_rgba(*co,.62*a);c.fill();c.set_line_width(2.6);c.set_source_rgba(*co,.5*a)
    for i in range(6):X=x-25+i*10;c.move_to(X,y+3);c.curve_to(X+9*math.sin(t*3+i),y+35,X-9*math.sin(t*3+i),y+62,X+5*math.sin(t*2+i),y+92)
    c.stroke()
  elif k=='s':
    for i in range(12):circ(c,x+16*math.sin(i*.6+t*2),y-80+i*15,5.5,(.45,1,.85),a*(.35+.6*(math.sin(t*6-i*.8)*.5+.5)))
  elif k=='l':
    rad(c,x-40,y-46,46,[(0,(.6,1,.95,.95*a)),(1,(.4,1,.9,0))]);c.new_path();c.set_source_rgba(.16,.13,.2,a);c.move_to(x-48,y);c.curve_to(x-30,y-46,x+30,y-36,x+52,y);c.line_to(x+84,y-24);c.line_to(x+80,y+26);c.line_to(x+52,y+6);c.curve_to(x+20,y+46,x-30,y+46,x-48,y+18);c.line_to(x-22,y+9);c.close_path();c.fill();c.set_line_width(3);c.move_to(x-12,y-32);c.curve_to(x-20,y-64,x-34,y-64,x-40,y-48);c.stroke();circ(c,x-20,y-10,5,(.8,1,1),a)
  else:
    for i in range(7):X=x+(i%4)*32+8*math.sin(t+i);Y1=y+(i*47%90);c.new_path();c.set_source_rgba(.5,.75,.9,.55*a);c.save();c.translate(X,Y1);c.scale(1,.34);c.arc(0,0,13,0,7);c.restore();c.fill();c.move_to(X+10,Y1);c.line_to(X+22,Y1-7);c.line_to(X+22,Y1+7);c.fill()
def tag(c,s1,s2,y,a):
  pill(c,s1,540,y,46,(1,1,1),a)
  if s2:pill(c,s2,540,y+76,38,Y,a)
gy=np.arange(H)
def frame(t):
  ct=t-T0;d=cl(ct,0,60)*V;pre=ct<0
  top=d-CY/PPM;b=np.zeros((H,4),np.float32)
  ds=np.linspace(d-CY/PPM*.6,d+(H-CY)/PPM*.6,9);cs=np.array([wc(q) for q in ds],np.float32)
  for i in range(3):b[:,2-i]=np.interp(np.linspace(0,8,H),range(9),cs[:,i])
  f=Fr(np.repeat(np.clip(b,0,255).astype(np.uint8)[:,None],W,1));c=f.c;S=sy(0,d)
  # sky and surface
  if S>-60:
    g=C.LinearGradient(0,S-1000,0,S);g.add_color_stop_rgb(0,.99,.56,.36);g.add_color_stop_rgb(.6,1,.78,.5);g.add_color_stop_rgb(1,1,.92,.74);c.set_source(g);c.rectangle(0,-5,W,S+5);c.fill();rad(c,800,S-150,250,[(0,(1,.98,.86,1)),(.36,(1,.96,.8,1)),(.4,(1,.92,.7,.45)),(1,(1,.92,.7,0))])
    for j,(am,al) in enumerate(((13,.5),(9,1))):
      c.new_path();c.move_to(0,S+(j*8))
      for x in range(0,W+20,20):c.line_to(x,S+j*8+am*math.sin(x*.012+t*(1.6+j)+j*2)+am*.4*math.sin(x*.031-t*2))
      c.line_to(W,S+70);c.line_to(0,S+70);c.close_path();q=wc(0);g=C.LinearGradient(0,S,0,S+70);g.add_color_stop_rgba(0,q[0]/255+.12,q[1]/255+.12,q[2]/255+.08,al);g.add_color_stop_rgba(1,q[0]/255,q[1]/255,q[2]/255,al*(j==1));c.set_source(g);c.fill()
  ray=cl(1-d/420)
  if ray>0:
    for i in range(6):
      x=60+i*200+40*math.sin(t*.4+i);y=max(S+16,-20);g=C.LinearGradient(0,y,0,y+1000);g.add_color_stop_rgba(0,1,1,.85,.13*ray);g.add_color_stop_rgba(1,1,1,.85,0);c.new_path();c.set_source(g);c.move_to(x,y);c.line_to(x+70,y);c.line_to(x+10,y+1000);c.line_to(x-190,y+1000);c.fill()
  # upside-down tallest building, true scale (828 m)
  if d<1350:
    c.new_path();a=.92;co=[q/255*.45+.10 for q in wc(d)];x=215
    prof=[(0,52),(120,50),(121,43),(260,42),(261,34),(400,32),(401,24),(520,22),(521,14),(610,11),(611,6),(740,4),(828,1)]
    c.move_to(x-prof[0][1]*1.5,sy(0,d)+12)
    for m,w in prof:c.line_to(x-w*1.5,sy(m,d)+(12 if m==0 else 0))
    for m,w in prof[::-1]:c.line_to(x+w*1.5,sy(m,d)+(12 if m==0 else 0))
    c.set_source_rgba(co[0]+.14,co[1]+.15,co[2]+.18,a);c.fill()
    for m in range(14,600,14):
      yy=sy(m,d)
      if 0<yy<H:
        w=next(p[1] for p in prof[::-1] if p[0]<=m)
        for i in range(-2,3):
          if (m*7+i*13)%5 and abs(i)*18<w*1.3:c.set_source_rgba(1,.88,.55,.6);c.rectangle(x+i*18-4,yy,8,9);c.fill()
  # marker lines
  for m,s in ((200,'SUNLIGHT ENDS'),(1000,'TOTAL DARK'),(6000,'HADAL ZONE'),(5467.5,'HALFWAY')):
    y=sy(m,d)
    if 520<y<1300:
      a=ez((1300-y)/90)*ez((y-520)/60);c.new_path();c.set_source_rgba(*Y,.75*a);c.set_line_width(4);c.set_dash([22,14]);c.move_to(0,y);c.line_to(W,y);c.stroke();c.set_dash([]);text(c,s,50,y-18,40,Y,a,al='l',stroke=9)
  # everest upside down, true scale slope close to tip
  if 7800<d<9350:
    c.new_path();n=21;ri=[(8849-i*24,(i*24)*.36*(1+.22*math.sin(i*2.3))) for i in range(n)];x=175
    pL=[(x-w*PPM*.9,sy(m,d)) for m,w in ri];pR=[(x+w*PPM*.8+10*math.sin(i*4),sy(m,d)) for i,(m,w) in enumerate(ri)]
    c.move_to(*pL[0]);[c.line_to(*p) for p in pL[1:]];[c.line_to(*p) for p in pR[::-1]];c.close_path();y0,y1=sy(8849-470,d),sy(8849-200,d);g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,.22,.23,.31,0);g.add_color_stop_rgba(1,.24,.25,.34,1);c.set_source(g);c.fill_preserve();g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,.55,.6,.75,0);g.add_color_stop_rgba(1,.55,.6,.75,.8);c.set_source(g);c.set_line_width(4);c.stroke()
    c.move_to(*pL[0]);[c.line_to(*p) for p in pL[1:8]];[c.line_to(pL[i][0]*.45+pR[i][0]*.55,pL[i][1]+(30 if i%2 else -12)) for i in range(7,0,-1)];c.close_path();c.set_source_rgba(.88,.92,1,.92);c.fill()
  for m,ox,k,p in CR:
    y=sy(m,d)
    if -150<y<H+150 and not(8100<m<9300) and not any(abs(m-q)<430 for q in(2992,3800,8336)):life(c,k,540+ox+18*math.sin(t+p*9),y,.9,t,p)
  mv=1 if 0<ct<60 else 0
  for x,y0,z,ph in SN:
    y=(y0-d*PPM*z*1.0-t*18)%2300-150;y2=y+mv*(8+34*z);a=.13+.33*z
    if y<S+20 and S>-60:continue
    c.new_path();c.set_source_rgba(.85,.95,1,a);c.set_line_width(1.5+2.6*z);c.set_line_cap(C.LINE_CAP_ROUND);X=x+7*math.sin(t*.8+ph);c.move_to(X,y);c.line_to(X,y2+.1);c.stroke()
  # floor
  fl=sy(MAX,d)+118
  if fl<H+60:
    c.new_path();c.move_to(0,H);c.line_to(0,fl+20)
    for x in range(0,W+30,30):c.line_to(x,fl+10*math.sin(x*.011)+6*math.sin(x*.037))
    c.line_to(W,H);c.close_path();g=C.LinearGradient(0,fl,0,fl+520);g.add_color_stop_rgb(0,.62,.5,.36);g.add_color_stop_rgb(1,.12,.09,.09);c.set_source(g);c.fill()
    for i in range(26):circ(c,(i*173)%W,fl+45+(i*97)%420,5+(i*7)%13,(.3,.24,.2),.75)
  sh=9*math.exp(-5*(ct-60))*math.sin(ct*70) if ct>60 else 0;bob=8*math.sin(t*2.2) if pre else 3*math.sin(t*3)*mv
  # featured objects slide in from the side, hold beside the capsule
  a=win(ct,15.4,20.5,.4)
  if a>0:u=ct-15.4;whale(c,1420-900*ez(u/1.3)-40*u,650+10*math.sin(t*1.5),1.15,a,t)
  a=win(ct,20.4,26.6,.4)
  if a>0:titanic(c,540,1130+ (1-ez((ct-20.4)/.7))*600-420*ez((ct-25.7)/1),a)
  capsule(c,540+sh,CY+bob,t,d,cl((d-250)/500))
  a=win(ct,43.4,47.7,.4)
  if a>0:u=ct-43.4;snail(c,-250+850*ez(u/1.6)-15*u,1130+12*math.sin(t*2),1.15,a,t)
  if ct>60:
    k=ct-60
    for i in range(34):
      an=math.pi*(i/33);R0=(120+(i*53%190))*(1-math.exp(-2.6*k));rad(c,540+R0*2.3*math.cos(an),fl-R0*.55*math.sin(an),80+60*k,[(0,(.75,.62,.45,.3*math.exp(-.7*k))),(1,(.7,.58,.42,0))])
  # tags
  tag(c,'BURJ KHALIFA: 828 M','',1240,win(ct,4.6,8.2));tag(c,"CUVIER'S BEAKED WHALE",'2,992 M  ·  ONE BREATH',1165,win(ct,15.9,20.2));tag(c,'TITANIC: 3,800 M','',620,win(ct,21,26.4))
  a=win(ct,30.2,35.2)
  if a>0:
    c.save();c.translate(800,740);k=1+.03*math.sin(t*20);c.scale(k,k);c.set_source_rgba(.93,.72,.58,a);rr(c,-52,-110,104,230,52);c.fill();c.set_source_rgba(1,.9,.87,a);rr(c,-35,-96,70,84,32);c.fill();c.restore()
    c.new_path();c.set_source_rgba(1,.4,.32,a);yy=560+18*math.sin(t*9);c.move_to(770,yy-70);c.line_to(830,yy-70);c.line_to(830,yy);c.line_to(860,yy);c.line_to(800,yy+52);c.line_to(740,yy);c.line_to(770,yy);c.fill();tag(c,'~560 KG PER FINGERNAIL','',1240,a)
  tag(c,'SNAILFISH: 8,336 M','DEEPEST FISH ON FILM',620,win(ct,44,47.6));tag(c,'EVEREST, UPSIDE DOWN','8,849 M',1165,win(ct,48.2,52.2));tag(c,'CHALLENGER DEEP','1,000× SURFACE PRESSURE',1165+400*0-560,win(ct,60.6,66))
  # depth ruler
  if ct>0:
    a=ez(ct/.4)
    for m in range(int((top)//25)*25,int(top+H/PPM)+25,25):
      y=sy(m,d)
      if m<0 or m>MAX or not 200<y<1500:continue
      bg=m%100==0;c.new_path();c.set_source_rgba(1,1,1,(.75 if bg else .35)*a);c.set_line_width(4 if bg else 2.5);c.move_to(W,y);c.line_to(W-(46 if bg else 22),y);c.stroke()
      if bg:text(c,f'{m:,}',W-56,y+9,25,(1,1,1),.7*a,al='r',stroke=5)
    last=ct>=50;s=min(60,int(ct));pl=1+.05*math.exp(-6*(ct%1)) if last and ct<60 else 1
    mono(c,f'{s//60}:{s%60:02d}',540,355,170*pl,(1,.45,.36) if last else (1,1,1),a,16);mono(c,f'{int(d):,} m',540,445,80,Y,a,13)
  else:
    a=ez((t-.02)/.2)*ez((-ct)/.4);text(c,'60 SECONDS',540,390,142,(1,1,1),a,stroke=18);text(c,'TO THE BOTTOM OF THE OCEAN',540,470,56,(.75,1,1),a,stroke=14)
  caption(c,CH,ct,1400,Y);f.s.flush();return f.a
run('ocean',frame,DUR)
