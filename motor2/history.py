from common import *
N='history';T0=8.6;DUR=T0+80;CH=chunks(N);rng=np.random.default_rng(3);random.seed(3);Y=(1,.85,.35)
g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1);g=g/g.std()*3.2
TEX=np.clip(np.repeat((248+g)[:,:,None],4,2),0,255).astype(np.uint8)
def mix(a,b,k):k=cl(k);return tuple(p*(1-k)+q*k for p,q in zip(a,b))
SKY=[(0,(.36,.10,.10)),(6,(.55,.17,.10)),(9.5,(.60,.35,.25)),(13,(.80,.55,.36)),(28,(.80,.58,.40)),(34,(.52,.70,.78)),(49.5,(.48,.72,.85)),(50.6,(.80,.90,.96)),(51.6,(.80,.90,.96)),(52.4,(.45,.76,.92)),(58.9,(.45,.78,.93)),(59.15,(.45,.22,.18)),(60,(.32,.22,.24))]
HIL=[(0,(.30,.08,.08)),(9,(.32,.16,.14)),(28,(.42,.32,.27)),(50.4,(.45,.38,.32)),(50.7,(.92,.96,1)),(51.6,(.92,.96,1)),(52.2,(.48,.42,.34)),(53.7,(.48,.42,.34)),(54.2,(.30,.58,.32)),(58.9,(.25,.55,.30)),(59.2,(.25,.18,.17)),(60,(.25,.2,.2))]
def key(K,t):
  t=cl(t,K[0][0],K[-1][0])
  for (a,p),(b,q) in zip(K,K[1:]):
    if a<=t<=b:return mix(p,q,(t-a)/(b-a))
def shadowed(c,path,col,dx=0,dy=12,a=1):
  for o,al in((1.6,.10),(1,.14),(.5,.16)):
    c.save();c.translate(dx*o,dy*o);c.new_path();path();c.set_source_rgba(0,0,0,al*a);c.fill();c.restore()
  c.new_path();path();c.set_source_rgba(*col,a);c.fill()
def hill(c,y,am,ph,col,fr=1):
  def p():
    c.move_to(-20,H+20);c.line_to(-20,y)
    for x in range(-20,W+41,20):c.line_to(x,y+am*math.sin(x*.0047*fr+ph)+am*.45*math.sin(x*.0121*fr+ph*2.3))
    c.line_to(W+40,H+20);c.close_path()
  shadowed(c,p,col,0,-14)
def poly(c,pts):
  c.move_to(*pts[0]);[c.line_to(*q) for q in pts[1:]];c.close_path()
def blob(c,x,y,r,t,n=9,w=.10):
  P=[(x+r*(1+w*math.sin(t*2+i*2.4))*math.cos(i*6.283/n),y+r*(1+w*math.sin(t*2+i*2.4))*math.sin(i*6.283/n)) for i in range(n)]
  c.move_to((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2)
  for i in range(n):
    p,q=P[i],P[(i+1)%n];m=((p[0]+q[0])/2,(p[1]+q[1])/2);c.curve_to(*p,*p,*m)
  c.close_path()
def volcano(c,x,y,s,t,lava):
  shadowed(c,lambda:poly(c,[(x-190*s,y),(x-46*s,y-230*s),(x+46*s,y-230*s),(x+190*s,y)]),(.22,.10,.10))
  if lava>0:
    shadowed(c,lambda:poly(c,[(x-46*s,y-230*s),(x+46*s,y-230*s),(x+26*s,y-150*s),(x+40*s,y-60*s),(x+4*s,y-110*s),(x-20*s,y-30*s),(x-26*s,y-150*s)]),(1,.48,.12),0,5,lava)
    for i in range(9):
      u=(t*.9+i/9+x*.01)%1;an=-1.57+math.sin(i*2.7)*.5;X=x+math.cos(an)*u*330*s;Y1=y-235*s-330*s*u*(1-u)*2.1+u*u*120*s
      c.new_path();c.arc(X,Y1,(17-9*u)*s,0,7);c.set_source_rgba(1,.45+.3*(i%2),.12,lava*(1-u*.5));c.fill()
def cell(c,x,y,r,t,bored):
  shadowed(c,lambda:blob(c,x,y,r,t),(.45,.82,.55));shadowed(c,lambda:blob(c,x+r*.28,y+r*.32,r*.30,t+2,7),(.24,.55,.42),0,5)
  for s in(-1,1):
    ex,ey=x+s*r*.27,y-r*.18;circ(c,ex,ey,r*.17,(1,1,1));circ(c,ex+r*.05*math.sin(t*.7),ey+(r*.05 if bored else 0),r*.085,(.1,.1,.12))
    if bored:c.new_path();c.set_source_rgb(.36,.72,.47);c.rectangle(ex-r*.19,ey-r*.2,r*.38,r*.19);c.fill()
  c.new_path();c.set_source_rgb(.12,.3,.22);c.set_line_width(r*.05);c.set_line_cap(C.LINE_CAP_ROUND)
  if bored:c.move_to(x-r*.12,y+r*.14);c.line_to(x+r*.14,y+r*.14)
  else:c.arc(x,y+r*.05,r*.15,.3,2.84)
  c.stroke()
def sauro(c,x,y,s,col,t):
  def p():
    n=10*math.sin(t*2)
    c.move_to(x-300*s,y-120*s);c.curve_to(x-200*s,y-170*s,x-140*s,y-230*s,x-10*s,y-226*s);c.curve_to(x+80*s,y-222*s,x+110*s,y-300*s,x+150*s,y-(400+n)*s);c.curve_to(x+165*s,y-(452+n)*s,x+235*s,y-(452+n)*s,x+246*s,y-(415+n)*s);c.curve_to(x+240*s,y-(396+n)*s,x+205*s,y-(398+n)*s,x+192*s,y-(385+n)*s)
    c.curve_to(x+170*s,y-250*s,x+150*s,y-170*s,x+112*s,y-120*s);c.line_to(x+112*s,y);c.line_to(x+62*s,y);c.line_to(x+56*s,y-90*s);c.line_to(x-66*s,y-90*s);c.line_to(x-70*s,y);c.line_to(x-122*s,y);c.line_to(x-126*s,y-120*s);c.curve_to(x-190*s,y-120*s,x-240*s,y-116*s,x-300*s,y-120*s)
  shadowed(c,p,col,10,6)
  circ(c,x+214*s,y-(424+10*math.sin(t*2))*s,6*s,(.1,.1,.1))
def tree(c,x,y,s,g):
  if g<=.02:return
  s*=g;shadowed(c,lambda:c.rectangle(x-9*s,y-90*s,18*s,92*s),(.45,.30,.2),4,3)
  for i,(dy,r) in enumerate(((-90,62),(-138,52),(-182,38))):shadowed(c,lambda:poly(c,[(x-r*s,y+dy*s),(x,y+(dy-78)*s),(x+r*s,y+dy*s)]),(.16+.05*i,.48+.06*i,.27+.03*i),3,5)
def fish(c,x,y,s,col,t):
  def p():c.move_to(x-60*s,y);c.curve_to(x-20*s,y-42*s,x+40*s,y-30*s,x+62*s,y);c.curve_to(x+40*s,y+30*s,x-20*s,y+42*s,x-60*s,y);c.line_to(x-98*s,y-(30+8*math.sin(t*9))*s);c.line_to(x-90*s,y+(30-8*math.sin(t*9))*s);c.close_path()
  shadowed(c,p,col,4,6);circ(c,x+34*s,y-8*s,6*s,(1,1,1));circ(c,x+36*s,y-8*s,3.4*s,(0,0,0))
def trilo(c,x,y,s):
  shadowed(c,lambda:(c.save(),c.translate(x,y),c.scale(1,.72),c.arc(0,0,52*s,0,7),c.restore()),(.62,.40,.26),4,6)
  c.new_path();c.set_source_rgb(.40,.24,.16);c.set_line_width(4*s)
  for i in range(-3,4):c.move_to(x+i*12*s,y-30*s);c.line_to(x+i*12*s,y+30*s)
  c.stroke()
def tag(c,s,y,a,size=48,col=(.98,.95,.87),ink=(.18,.13,.12)):
  if a<=0:return
  c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)[4]
  shadowed(c,lambda:rr(c,540-w/2-32,y-size*1.02,w+64,size*1.5,10),col,0,8,a);text(c,s,540,y+size*.06,size,ink,a)
CELLS=[(random.uniform(120,960),random.uniform(1130,1300),random.uniform(20,38)) for _ in range(16)]
def scene(c,ct,t):
  sk=key(SKY,ct);c.set_source_rgb(*sk);c.paint()
  for i in range(4):
    q=mix(sk,(1,1,1),.05*(4-i));shadowed(c,lambda:(c.arc(820,560,520-i*105,0,7)),q,0,8)
  shadowed(c,lambda:c.arc(820,560,84,0,7),mix((1,.62,.25),(1,.88,.45),(ct-9)/20),0,8)
  # moon forming impact
  if ct>1.2:
    r0=1.75
    if ct<r0:k=(ct-1.2)/(r0-1.2);shadowed(c,lambda:blob(c,-120+k*560,300+k*620,74,t),(.55,.35,.3))
    k=ez((ct-r0)/2.2)
    if ct>r0 and ct<5:
      for i in range(22):
        an=-2.9+i*.13;u=ez((ct-r0)/1.6);X=440+math.cos(an)*u*(330+60*math.sin(i*3));Y1=930+math.sin(an)*u*(480+70*math.cos(i*5));circ(c,X,Y1,(16-9*u),(1,.6,.25),1-ez((ct-r0-1)/2))
    if ct>r0:
      mr=(150-84*ez((ct-3)/9))*k
      if mr>2:
        mx,my=260,590;shadowed(c,lambda:c.arc(mx,my,mr,0,7),(.90,.88,.82),0,8)
        for a,b,q in((-.3,-.25,.2),(.3,.1,.26),(-.15,.4,.15)):circ(c,mx+a*mr,my+b*mr,q*mr,(.78,.76,.71))
  hc=key(HIL,ct);hill(c,930,46,1.2,mix(hc,sk,.45));hill(c,1000,40,3.4,mix(hc,sk,.22),1.2)
  lava=1-ez((ct-8)/3)
  if ct<34:
    s=1-ez((ct-26)/7)
    if s>.03:volcano(c,250,1040+(1-s)*200,1.0,t,lava);volcano(c,760,1060+(1-s)*200,1.25,t+3,lava)
  oc=ez((ct-9.2)/2.2);ice=win(ct,50.45,51.75,.3)
  gr=ez((ct-53.7)/.35)*(1-ez((ct-59.1)/.25))
  for i in range(8):tree(c,60+i*140+(i%3)*22,1050+(i%2)*26,.8+.3*((i*7)%5)/5,gr*ez((ct-53.7-i*.05)/.3))
  dn=ez((ct-56.9)/.3)*(1-ez((ct-59.05)/.12))
  if dn>.02:
    c.save();c.translate(0,(1-dn)*420);sauro(c,600-(ct-57)*30,1085,1.0,(.36,.55,.42),t);sauro(c,200+(ct-57)*18,1100,.62,(.62,.45,.32),t+1);c.restore()
  # sea or lava front
  if oc<1:
    for i in range(3):hill(c,1090+i*80+6*math.sin(t*1.6+i),13,t*.7+i*2,mix((1,.45,.10),(.75,.18,.08),i/2),2)
  if oc>0:
    for i in range(3):
      col=mix(mix((.33,.47,.42),(.16,.50,.66),(ct-28)/8),(.05,.28,.45),i*.33);col=mix(col,(.93,.97,1),ice*.92)
      hill(c,1090+i*82+(1-oc)*700+7*math.sin(t*1.4+i*1.3)*(1-ice),12*(1-ice*.7),t*.55*(1-ice)+i*2.1,col,2.2)
  if ct>13.8 and ct<50.6:
    for i,(x,y,r) in enumerate(CELLS):
      if ct>17+i*1.1:shadowed(c,lambda:blob(c,x+14*math.sin(t*.5+i),y+8*math.sin(t*.8+i*2),r*ez((ct-17-i*1.1)/.6)+.1,t+i,7),(.42,.74,.48),0,4,.9)
  if 28.2<ct<50.4:
    for i in range(26):
      u=((t*.16+i*.0385)%1);x=(i*173)%1000+40+16*math.sin(t+i);y=1190-u*620;r=7+(i%4)*4;c.new_path();c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,.62*ez((ct-28.2)/1.5)*(1-u)*(1-.75*ez((ct-36)/3)));c.set_line_width(4);c.stroke()
  a=win(ct,13.7,18.7,.3)
  if a>0:cell(c,540,820,190*ez((ct-13.7)/.35)+.5,t,False);tag(c,'FIRST LIFE',1075,a)
  a=win(ct,19,27.4,.3)
  if a>0:cell(c,540,820,190*a+.5,t,True);tag(c,'STILL ONE CELL',1075,a)
  a=win(ct,28.4,34.6,.3)
  if a>0:tag(c,'OXYGEN',820,a,92,(.98,.95,.87),(.12,.42,.62))
  a=win(ct,36.3,49.5,.4)
  if a>0:
    tag(c,'THE BORING BILLION',720,a,64);u=((ct-36.3)*.13)%1;x=-120+u*1320;y=1015-abs(math.sin(ct*2.6))*70
    c.save();c.translate(x,y);c.rotate(ct*3);c.set_line_width(5)
    for i in range(15):c.new_path();c.set_source_rgba(.45,.31,.18,.95);c.save();c.rotate(i*.42);c.scale(1,.35+.09*(i%6));c.arc(0,0,62,0,7);c.restore();c.stroke()
    c.restore()
    if ct>41:tag(c,f'{(ct-36.2)*75.67:.0f} MILLION YEARS OF THIS',850,ez((ct-41)/.3)*a,42)
  if ice>0:
    tag(c,'SNOWBALL EARTH',760,ice,64)
    for i in range(60):circ(c,(i*197+t*60)%W,(i*131+t*240)%1300,4+i%5,(1,1,1),.9*ice)
  a=win(ct,52.85,59.0,.15)
  if a>0:
    for i in range(6):fish(c,(i*230+t*130)%1300-110,1190+(i*53)%110,.55+.1*(i%3),[(.98,.55,.32),(.95,.78,.35),(.85,.40,.45)][i%3],t+i)
    trilo(c,300,1262,1);trilo(c,720,1285,.8)
  if 52.85<ct<53.75:tag(c,'ANIMALS',760,1,92)
  if 53.8<ct<56.9:tag(c,'PLANTS ON LAND',760,win(ct,53.8,56.9,.12),70)
  if 56.95<ct<58.6:tag(c,'DINOSAURS',552,1,72)
  if 58.4<ct<59.13:
    k=(ct-58.4)/.73;x,y=1150-k*560,180+k*900
    for i in range(8):circ(c,x+i*26,y-i*42,44-i*4.5,(1,.55+.04*i,.2),1-i*.1)
    circ(c,x,y,46,(.30,.20,.18))
def finale(c,ct,t):
  c.set_source_rgb(.16,.13,.17);c.paint()
  text(c,'EARTH IN 60 SECONDS',540,330,66,(.98,.95,.87));z=ez((ct-63)/2.6);z2=ez((ct-67.4)/2.4)
  X0,X1,yb=90,990,560
  segs=[(0,13.74,(.62,.24,.18),'NO LIFE'),(13.74,52.88,(.42,.66,.46),'MOSTLY SINGLE CELLS'),(52.88,60,(.95,.70,.35),'ANIMALS')]
  def bar(y,a0,a1,h,al):
    shadowed(c,lambda:rr(c,X0-12,y-12,X1-X0+24,h+24,14),(.98,.95,.87),0,10,al)
    for p,q,col,nm in segs:
      p2,q2=max(p,a0),min(q,a1)
      if q2>p2:c.new_path();c.set_source_rgba(*col,al);c.rectangle(X0+(p2-a0)/(a1-a0)*(X1-X0),y,(q2-p2)/(a1-a0)*(X1-X0),h);c.fill()
  bar(yb,0,60,110,1);text(c,'0:00',X0,yb+168,36,(.98,.95,.87),al='l');text(c,'1:00',X1,yb+168,36,(.98,.95,.87),al='r');text(c,'SINGLE CELLS',540,yb+72,44,(.12,.22,.15));text(c,'NO LIFE',190,yb+68,32,(1,.9,.85))
  if z>0:
    y=850;c.new_path();c.move_to(X1-2,yb+122);c.line_to(X1+12,yb+122);c.line_to(X1+12,y-12);c.line_to(X0-12,y-12);c.close_path();c.set_source_rgba(.98,.95,.87,.16*z);c.fill()
    bar(y,59.95,60,120,z);hx=X0+(60-300000/75.667e6-59.95)/.05*(X1-X0);c.new_path();c.set_source_rgba(.85,.2,.25,z);c.rectangle(hx,y,X1-hx,120);c.fill()
    text(c,'THE LAST 0.05 SECONDS',X0,y+176,36,(.98,.95,.87),z,al='l');text(c,'US',X1-36,y+76,42,(1,1,1),z);text(c,'4 MILLISECONDS',X1,y+176,36,(1,.5,.5),z,al='r')
  if z2>0:
    y=1100;c.new_path();c.move_to(hx,982);c.line_to(X1,982);c.line_to(X1+12,y-12);c.line_to(X0-12,y-12);c.close_path();c.set_source_rgba(.98,.4,.4,.18*z2);c.fill()
    shadowed(c,lambda:rr(c,X0-12,y-12,X1-X0+24,120,14),(.98,.95,.87),0,10,z2);c.new_path();c.set_source_rgba(.85,.2,.25,z2);c.rectangle(X0,y,X1-X0,96);c.fill();w=(5500/300000)*(X1-X0);c.new_path();c.set_source_rgba(1,.9,.3,z2);c.rectangle(X1-w,y,w,96);c.fill()
    text(c,'ALL OF HOMO SAPIENS',X0+20,y+64,44,(1,1,1),z2,al='l');text(c,'WRITING: 0.07 MILLISECONDS',X1,y+150,36,(1,.9,.3),z2,al='r')
def frame(t):
  ct=t-T0;f=Fr(np.zeros((H,W,4),np.uint8));c=f.c
  if ct<60.02:scene(c,max(0,ct),t)
  else:finale(c,ct,t)
  if ct>=59.12 and ct<60.6:
    c.new_path();c.set_source_rgba(1,.96,.85,(1-ez((ct-59.12)/.5)) if ct<60.02 else (1-ez((ct-60.02)/.4)));c.paint()
  f.s.flush();cv2.multiply(f.a,TEX,dst=f.a,scale=1/255.)
  if ct<0:
    a=ez((t-.02)/.2)*ez(-ct/.4);tag(c,'EARTH\'S HISTORY',400,a,96);tag(c,'IN 60 SECONDS',540,a,78,(.80,.25,.2),(1,.96,.88))
  elif ct<60.02:
    shadowed(c,lambda:rr(c,300,212,480,236,22),(.98,.95,.87),0,10);s=int(ct);mono(c,f'0:{s:02d}',540,350,146,(.80,.2,.18) if ct>=50 else (.18,.13,.12))
    ya=4540-ct*75.667;text(c,(f'{ya/1000:.2f} BILLION' if ya>=1000 else f'{ya:.0f} MILLION')+' YEARS AGO',540,418,34,(.35,.25,.22))
  caption(c,CH,ct,1405,Y);f.s.flush();return f.a
run(N,frame,DUR)
