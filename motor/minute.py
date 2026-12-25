from common import *
# 004: a comic-book page. Eight live panels fill a 3x3 grid, each counting in real time; the mystery panel in the middle opens at the end.
T0=7.6;DUR=T0+83.6;CH=chunks('minute');PI=math.pi
INK=(.09,.08,.13);CR=(.98,.94,.84);RED=(.91,.24,.2);BLU=(.16,.42,.84);YEL=(1,.8,.16);TEA=(.1,.62,.6);PNK=(1,.62,.66);WHT=(1,1,1);PUR=(.27,.17,.47);NAV=(.08,.12,.3)
BEATS=(14.2,44.2)
# ---------- helpers ----------
def T(c,s,x,y,z,col=INK,a=1,al='c',fam='Anton',stroke=0,sc=INK):
  c.select_font_face(fam,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(z);xa=c.text_extents(s)[4]
  px=x-xa/2 if al=='c' else x-xa if al=='r' else x
  if stroke:c.new_path();c.move_to(px,y);c.text_path(s);c.set_source_rgba(*sc,a);c.set_line_width(stroke);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
  c.move_to(px,y);c.set_source_rgba(*col,a);c.show_text(s);c.new_path();return xa
def M(c,s,x,y,z,col=INK,stroke=0,sc=INK):
  c.select_font_face('Anton',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(z);dw=max(c.text_extents(d)[4] for d in '0123456789')
  ws=[dw if q.isdigit() else c.text_extents(q)[4] for q in s]
  for ps in((1,0) if stroke else (0,)):
    p=x-sum(ws)/2
    for q,w in zip(s,ws):
      if ps:T(c,q,p+w/2,y,z,sc,stroke=stroke,sc=sc)
      else:T(c,q,p+w/2,y,z,col)
      p+=w
def tile(fn,n):
  s=C.ImageSurface(C.FORMAT_ARGB32,n,n);fn(C.Context(s));p=C.SurfacePattern(s);p.set_extend(C.EXTEND_REPEAT);p.set_filter(C.FILTER_GOOD);p._k=s;return p
DOT={}
def dots(c,col,a=1,r=.3,n=16):
  # halftone fill of the current path (path is kept)
  k=(col,round(a,2),r,n)
  if k not in DOT:
    def f(q):
      q.set_source_rgba(*col,a)
      for x,y in((n*.25,n*.25),(n*.75,n*.75)):q.arc(x,y,r*n/2*1.4,0,7);q.fill()
    DOT[k]=tile(f,n)
  c.set_source(DOT[k]);c.fill_preserve()
def ink(c,lw=7,col=INK):c.set_source_rgba(*col,1);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def fil(c,col,a=1):c.set_source_rgba(*col,a);c.fill_preserve()
def poly(c,ps):c.new_path();c.move_to(*ps[0]);[c.line_to(*p) for p in ps[1:]];c.close_path()
def ball(c,x,y,r,col,lw=7,shade=None):
  c.new_path();c.arc(x,y,r,0,7);fil(c,col)
  if shade:
    c.save();c.clip();c.new_path();c.rectangle(x-r,y-r,2*r,2*r);c.arc(x-r*.3,y-r*.3,r*1.02,0,7);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);dots(c,shade,.8,.34,18);c.restore();c.set_fill_rule(C.FILL_RULE_WINDING)
  c.new_path();c.arc(x,y,r,0,7);ink(c,lw) if lw else c.new_path()
def star(c,x,y,r0,r1,n,rot=0,sy=1):poly(c,[(x+(r1 if i%2 else r0)*math.cos(rot+i*PI/n),y+sy*(r1 if i%2 else r0)*math.sin(rot+i*PI/n)) for i in range(2*n)])
def bang(c,s,x,y,z,rot,k,col=YEL,tc=RED):
  # comic sound word on a jagged star
  if k<=0:return
  c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);c.select_font_face('Anton',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(z);w=c.text_extents(s)[4]/2
  star(c,0,-z*.36,w*1.62,w*1.2,13,.1,.66*max(1,z*1.5/w*.62));fil(c,col);ink(c,8);T(c,s,0,0,z,tc,stroke=12);c.restore()
def pop(u,d=.28):return 0 if u<=0 else ez(u/d)*(1+.22*math.sin(cl(u/(d*1.8))*PI))
def bolt(c,x,y,s,rot=0,col=YEL,lw=5):
  c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(8,-52),(-26,6),(-4,6),(-14,52),(28,-12),(5,-12),(22,-52)]);fil(c,col);ink(c,lw);c.restore()
def heart(c,x,y,s,col=RED,lw=7):
  c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,40);c.curve_to(-70,-8,-48,-62,-14,-44);c.curve_to(-4,-38,0,-30,0,-24);c.curve_to(0,-30,4,-38,14,-44);c.curve_to(48,-62,70,-8,0,40);c.close_path();fil(c,col);ink(c,lw/s);c.new_path();c.arc(-24,-24,8,0,7);c.set_source_rgba(1,1,1,.85);c.fill();c.restore()
# ---------- land shapes ----------
def topo(fn):
  d=json.load(open(fn));sx,sy=d['transform']['scale'];tx,ty=d['transform']['translate'];A=[]
  for a in d['arcs']:q=np.cumsum(np.array(a),0);A.append(q*[sx,sy]+[tx,ty])
  out=[]
  def ring(r):return np.vstack([A[i] if i>=0 else A[~i][::-1] for i in r])
  for g in d['objects']['land']['geometries']:
    for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):out.append(ring(p[0]))
  return out
LAND=topo('land-110m.json')
def globe(c,x,y,r,lon0,lat0=18,lw=8,shade=True):
  ball(c,x,y,r,(.33,.7,.93),0);c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();a0=math.radians(lat0)
  for p in LAND:
    lo=np.radians(p[:,0]-lon0);la=np.radians(p[:,1]);X=np.cos(la)*np.sin(lo);Y=np.cos(a0)*np.sin(la)-np.sin(a0)*np.cos(la)*np.cos(lo);Z=np.sin(a0)*np.sin(la)+np.cos(a0)*np.cos(la)*np.cos(lo)
    if (Z>0).sum()<3:continue
    n=np.hypot(X,Y)+1e-9;b=Z<0;X=np.where(b,X/n*1.03,X);Y=np.where(b,Y/n*1.03,Y)
    poly(c,list(zip(x+r*X,y-r*Y)));fil(c,(.45,.78,.36));ink(c,max(2,lw*.5))
  if shade:c.new_path();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(x-r,y-r,2*r,2*r);c.new_sub_path();c.arc(x-r*.28,y-r*.25,r*1.05,0,7);dots(c,(.05,.1,.35),.55,.36,max(12,int(r/14)));c.set_fill_rule(C.FILL_RULE_WINDING)
  c.restore();c.new_path();c.arc(x,y,r,0,7);ink(c,lw)
# ---------- eight scenes, each drawn on a 970x862 card: picture on top, live counter below ----------
CW,CHH,AH=970,862,602
def bgd(c,col,dc,a=.5,r=.3):c.new_path();c.rectangle(0,0,CW,AH);fil(c,col);dots(c,dc,a,r,26);c.new_path()
R=random.Random(4)
def fmt(v):return f'{int(v):,}'
# lightning
MX=lambda lo:(lo+180)/360*CW
MY=lambda la:(78-la)/136*AH
import cv2 as _cv
def flat():
  # unwrap rings that cross the date line, drawing a copy on each side
  o=[]
  for p in LAND:
    if p[:,1].max()<-60:continue
    if abs(np.diff(p[:,0])).max()>180:
      q=p.copy();q[:,0]=np.unwrap(q[:,0],period=360);o+=[q,q-[360,0],q+[360,0]]
    else:o.append(p)
  return o
FLAT=flat()
_m=np.zeros((AH,CW),np.uint8)
for p in FLAT:_cv.fillPoly(_m,[np.array([(MX(a),MY(b)) for a,b in p],np.int32)],255)
ZAP=[]
while len(ZAP)<2640:
  la=R.gauss(3,17);lo=R.uniform(-170,175);x,y=MX(lo),MY(la)
  if not(20<x<CW-20 and 40<y<AH-40):continue
  if _m[int(y),int(x)] or R.random()<.07:ZAP.append((x,y,R.uniform(-.3,.3)))
def s_light(c,ct,t):
  bgd(c,NAV,(.2,.3,.62),.5)
  for p in FLAT:poly(c,[(MX(a),MY(b)) for a,b in p]);fil(c,(.33,.35,.62));ink(c,4)
  n=int(cl(ct,0,60)*44)
  for i in range(max(0,n-15),n):
    x,y,r=ZAP[i];k=(n-i)/15;bolt(c,x,y,.95*(1.15-.6*k),r,(1,1,.75) if k<.25 else YEL,5)
  return fmt(n),'LIGHTNING FLASHES'
# hearts
def beatk(ct):
  k=0
  for b in BEATS:
    u=ct-b
    if 0<=u<1.6:k=math.exp(-3*u)*math.sin(min(u*9,PI)) if u<.35 else .35*math.exp(-3*(u-.35))
  return k
def s_heart(c,ct,t):
  c.new_path();c.rectangle(0,0,CW,300);fil(c,(1,.85,.5));dots(c,(1,.65,.25),.7,.3,26);c.new_path();c.rectangle(0,300,CW,302);fil(c,(.2,.5,.85));dots(c,(.1,.34,.7),.7,.32,26);c.new_path()
  y=182+8*math.sin(t*3);x=290
  for q in(0,1,2):  # wing blur
    c.save();c.translate(x-10,y-20);c.rotate(-.55+.75*math.sin(t*53*2+q*2.1));c.scale(1,.3);c.new_path();c.arc(-20,-190,118,0,7);c.restore();c.set_source_rgba(1,1,1,.45);c.fill_preserve();c.set_source_rgba(*INK,.5);c.set_line_width(4);c.stroke()
  c.new_path();c.move_to(x+70,y-40);c.curve_to(x+20,y+70,x-60,y+85,x-150,y+110);c.line_to(x-125,y+75);c.line_to(x-165,y+72);c.curve_to(x-80,y+30,x-60,y-40,x+10,y-60);c.close_path();fil(c,TEA);ink(c,7)
  c.new_path();c.move_to(x+76,y-20);c.curve_to(x+40,y+40,x+0,y+60,x-40,y+66);c.curve_to(x-20,y+20,x+10,y-10,x+40,y-20);c.close_path();fil(c,(.95,.95,.9));ink(c,5)
  ball(c,x+58,y-52,44,TEA,7);c.new_path();c.move_to(x+96,y-66);c.line_to(x+232,y-74);c.line_to(x+98,y-44);c.close_path();fil(c,INK);ink(c,3);ball(c,x+70,y-60,9,INK,0);ball(c,x+73,y-63,3,WHT,0)
  c.new_path();c.arc(x+62,y-30,26,.3,2.2);c.set_source_rgba(*RED,1);c.set_line_width(14);c.stroke()
  run=0<=ct<60;k=1+(.13*math.sin(ct*20*2*PI) if run else 0);heart(c,720,160,2.0*k)
  if run:
    for i in(1,2):c.new_path();c.arc(720,150,120+22*i+6*math.sin(ct*126),-.5,.5);ink(c,6);c.new_path();c.arc(720,150,120+22*i+6*math.sin(ct*126),PI-.5,PI+.5);ink(c,6)
  # whale
  b=beatk(ct);wy=455+8*math.sin(t*.9);c.new_path();c.move_to(60,wy-10);c.curve_to(120,wy-120,420,wy-135,640,wy-60);c.curve_to(740,wy-25,800,wy-20,850,wy-30);c.curve_to(870,wy-90,915,wy-110,945,wy-105);c.curve_to(935,wy-60,915,wy-25,890,wy-8);c.curve_to(915,wy+10,930,wy+40,930,wy+66);c.curve_to(890,wy+62,860,wy+40,845,wy+14);c.curve_to(700,wy+60,420,wy+125,200,wy+95);c.curve_to(110,wy+80,60,wy+40,60,wy-10);c.close_path();fil(c,(.36,.6,.86));ink(c,8)
  c.new_path();c.move_to(66,wy+22);c.curve_to(200,wy+30,340,wy+40,440,wy+98);c.curve_to(340,wy+116,250,wy+108,200,wy+95);c.curve_to(110,wy+80,72,wy+50,66,wy+22);c.close_path();fil(c,(.86,.93,.98));ink(c,6)
  for i in range(4):c.new_path();c.move_to(120+i*55,wy+44+i*7);c.curve_to(190+i*50,wy+56+i*8,240+i*45,wy+68+i*7,280+i*42,wy+88+i*4);c.set_source_rgba(*INK,.6);c.set_line_width(4);c.stroke()
  ball(c,190,wy-12,13,WHT,5);ball(c,188,wy-12,6,INK,0);c.new_path();c.move_to(330,wy+50);c.curve_to(350,wy+110,420,wy+150,470,wy+146);c.curve_to(460,wy+110,430,wy+70,410,wy+46);c.close_path();fil(c,(.28,.5,.78));ink(c,7)
  heart(c,560,wy-6,1.0+.75*b,RED if b>.03 or ct>=60 else (.72,.3,.34))
  for bt in BEATS:
    u=ct-bt
    if 0<=u<1.4:
      for q in(0,.18):
        v=u-q
        if v>0:c.new_path();c.arc(560,wy-6,60+230*v,0,7);c.set_source_rgba(1,1,1,ez(1-v/1.2));c.set_line_width(10);c.save();c.stroke();c.restore()
  c.new_path();c.move_to(0,300);c.line_to(CW,300);ink(c,8)
  return (fmt(cl(ct,0,60)*20),str(sum(ct>=q for q in BEATS))),('HUMMINGBIRD','BLUE WHALE')
DU=[(R.uniform(60,910),R.uniform(0,1),R.uniform(.5,1.2),R.choice([YEL,WHT,PNK,(.6,.85,1)])) for _ in range(90)]
def s_dust(c,ct,t):
  kg=cl(ct,0,60)*44000/86400;bgd(c,PUR,(.42,.28,.66),.5)
  for i in range(16):star(c,(i*211)%CW,(i*97)%420,9,3,4,0);c.set_source_rgba(1,1,1,.7);c.fill()
  for x,p,s,col in DU:
    v=(p+t*.22*s)%1;yy=v*(360-60);xx=485+(x-485)*(1-.45*v)
    if ct<60 or v>.99:star(c,xx,yy,15*s,6*s,4,t*2+p*9);fil(c,col);ink(c,3)
  # heap on a kitchen scale
  h=40+kg*4.6;c.new_path();c.move_to(250,400);c.curve_to(360,400-h*.5,420,400-h,485,400-h);c.curve_to(550,400-h,610,400-h*.5,720,400);c.close_path();fil(c,(.78,.7,.62));dots(c,(.5,.4,.42),.8,.36,20);ink(c,7)
  poly(c,[(205,396),(765,396),(715,432),(255,432)]);fil(c,WHT);ink(c,8);poly(c,[(330,432),(640,432),(690,592),(280,592)]);fil(c,RED);ink(c,8);ball(c,485,512,66,CR,7)
  for i in range(9):an=PI*.75+i*PI*1.5/8;c.new_path();c.move_to(485+50*math.cos(an),512+50*math.sin(an));c.line_to(485+60*math.cos(an),512+60*math.sin(an));ink(c,4)
  an=PI*.75+PI*1.5*kg/40;c.new_path();c.move_to(485,512);c.line_to(485+48*math.cos(an),512+48*math.sin(an));ink(c,8,RED);ball(c,485,512,8,INK,0)
  return f'{kg:.1f}','KILOS OF SPACE DUST'
DR=[(R.uniform(-200,CW),R.random(),R.uniform(.8,1.2)) for _ in range(120)]
RATE=(380500+110600)*1e9/365.25/86400
def s_rain(c,ct,t):
  bgd(c,(.55,.72,.85),(.4,.58,.75),.6);globe(c,485,640,260,12+14*math.sin(t*.4),12,8)
  mv=ct<60;c.set_line_cap(C.LINE_CAP_ROUND)
  for x,p,s in DR:
    v=(p+(t if mv else 0)*1.9*s)%1;X=x+v*150;Y=90+v*560
    if abs(X-485)<300 and Y>300-0*X:continue
    c.new_path();c.move_to(X,Y);c.line_to(X+12,Y+46);c.set_source_rgba(1,1,1,1);c.set_line_width(9);c.stroke_preserve();c.set_source_rgba(*BLU,1);c.set_line_width(5);c.stroke()
  # umbrella
  c.save();c.translate(485,300);c.rotate(.05*math.sin(t*2.2));c.new_path();c.move_to(0,-60);c.line_to(0,130);ink(c,14);c.new_path();c.move_to(-300,20);c.curve_to(-250,-190,250,-190,300,20)
  for i in range(4):c.curve_to(300-i*150-30,-22,300-i*150-120,-22,150-i*150,20)
  c.close_path();fil(c,RED);ink(c,9)
  for d in(-150,0,150):c.new_path();c.move_to(0,-138);c.curve_to(d*.7,-120,d*.98,-60,d,18);ink(c,6)
  ball(c,0,-142,10,INK,0);c.restore()
  for d in(-1,1):ball(c,485+d*52,470,13,INK,0);ball(c,485+d*52-4,465,5,WHT,0)
  c.new_path();c.arc(485,486,36,.35,PI-.35);ink(c,8)
  for i,(x,s) in enumerate(((90,1.),(300,1.2),(540,1.05),(760,1.25),(930,.95))):
    X=x+14*math.sin(t*.8+i);ps=[(-90,30,55),(-30,0,75),(50,5,70),(110,35,50)]
    for a in(1,0):
      for dx,dy,r in ps:c.new_path();c.arc(X+dx*s,20+dy*s,r*s+8*a,0,7);c.set_source_rgba(*(INK if a else (.36,.4,.52)),1);c.fill()
  return f'{int(cl(ct,0,60)*RATE/1e6):,},000,000','TONS OF RAIN + SNOW'
def s_pool(c,ct,t):
  bgd(c,(.98,.86,.6),(.95,.72,.35),.6);n=cl(ct,0,60)*219000/2500;sec=min(59,int(cl(ct,0,59.99)));k=n-sec*87.6;cols,rows=11,8;w,h=78,64;x0=(CW-cols*(w+8))/2+4;y0=(AH-rows*(h+8))/2+4
  if ct>=60:k=88
  for i in range(88):
    x=x0+(i//rows)*(w+8);y=y0+(i%rows)*(h+8);q=cl(k-i,0,1);c.new_path();c.rectangle(x,y,w,h);fil(c,(.88,.88,.86))
    if q>0:
      c.new_path();c.rectangle(x,y,w*q,h);fil(c,(.12,.62,.92))
      for j in(1,2,3):c.new_path();c.move_to(x+6,y+h*j/4);c.line_to(x+w*q-4,y+h*j/4);c.set_source_rgba(1,1,1,.85);c.set_line_width(4);c.set_dash([9,7]);c.stroke();c.set_dash([])
    c.new_path();c.rectangle(x,y,w,h);ink(c,5)
  if ct<60:
    X=x0+k/rows*(w+8)
    for j in range(9):
      a=t*21+j*1.7;ball(c,X+18*math.sin(a),y0+j*68+10*math.cos(a*1.3),17+7*math.sin(a*.7),WHT,5)
  return fmt(n),'OLYMPIC POOLS'
BR=132e6/365.25/1440/60
SKN=[(.99,.84,.72),(.93,.73,.56),(.78,.55,.38),(.58,.38,.26),(.42,.27,.19),(.97,.8,.62)]
BB=[(i%21,i//21) for i in range(252)];R.shuffle(BB);BC=[(R.choice(SKN),R.random(),R.choice([PNK,YEL,(.6,.85,1),(.65,.9,.65),WHT])) for _ in BB]
def baby(c,x,y,s,i,t,cry):
  sk,p,hat=BC[i];c.save();c.translate(x,y);c.scale(s,s);c.rotate(.12*math.sin(t*5+p*6));lw=3.2
  ball(c,0,0,20,sk,lw);c.new_path();c.arc(0,-3,20.5,PI*1.04,PI*1.96);c.close_path();fil(c,hat);ink(c,lw);ball(c,0,-24,5,hat,lw)
  if cry:
    for d in(-1,1):c.new_path();c.move_to(d*11,-1);c.line_to(d*5,3);c.line_to(d*11,6);ink(c,2.4)
    ball(c,0,11,6,(.6,.1,.15),2.2)
  else:
    for d in(-1,1):c.new_path();c.arc(d*8,3,3.4,0,PI);ink(c,2.4)
    c.new_path();c.arc(0,9,4.5,.2,PI-.2);ink(c,2.4)
  c.restore()
def s_baby(c,ct,t):
  bgd(c,(.7,.9,.86),(.5,.78,.76),.6);v=cl(ct,0,60)*BR;n=int(v);big=[]
  for i in range(min(n,252)):
    gx,gy=BB[i];x,y=32+gx*45.3,38+gy*48;age=ct-(i+1)/BR
    if age<1.1 and ct<60.6:big.append((x,y,i,age));continue
    baby(c,x,y,1,i,t,False)
  for x,y,i,a in big:
    k=1-ez((a-.45)/.6);X=cl(x,70,CW-70)*k+x*(1-k);Y=cl(y,90,AH-75)*k+y*(1-k);baby(c,X,Y,max(.02,pop(a,.18))*(1+1.9*k),i,t*3,a<.8)
  return fmt(n),'BABIES BORN'
CE=[(R.uniform(0,1),R.uniform(20,AH-20),R.uniform(44,74),R.uniform(.6,1.2),R.random()) for _ in range(34)]
def s_cell(c,ct,t):
  bgd(c,(1,.78,.76),(.97,.6,.6),.6)
  for d in(-1,1):
    c.new_path();yb=0 if d<0 else AH;c.move_to(-10,yb);[c.line_to(x,(34 if d<0 else AH-34)+12*math.sin(x*.012+d+t)) for x in range(-10,CW+30,20)];c.line_to(CW+10,yb);c.close_path();fil(c,(.86,.32,.36));ink(c,7)
  for x,y,r,s,p in CE:
    X=-90+((x+t*.13*s)%1)*(CW+180);Y=80+(y/AH)*(AH-160)+16*math.sin(t*1.4+p*7);q=(t*.55+p)%1
    c.save();c.translate(X,Y);c.rotate(p*6+t*.4*(s-.9));c.scale(1,.78)
    if q<.16:  # old cell bursts
      u=q/.16
      for j in range(9):a=j*.698;c.new_path();c.move_to(math.cos(a)*r*(.5+u*.5),math.sin(a)*r*(.5+u*.5));c.line_to(math.cos(a)*r*(.8+u*.7),math.sin(a)*r*(.8+u*.7));ink(c,8*(1-u)+1)
    else:
      g=pop((q-.16)*2.2,.22);old=ez((q-.8)/.2);col=tuple(a*(1-old)+b*old for a,b in zip((.93,.2,.22),(.66,.6,.62)));ball(c,0,0,r*g,col,7);ball(c,0,0,r*.5*g,tuple(z*.78 for z in col),4)
    c.restore()
  return f'{int(cl(ct,0,60)*.33e12/86400/1e6):,},000,000','OF YOUR CELLS REPLACED'
DAYS=1361*PI*6.371e6**2/(654e18/365.25/86400)/86400
def s_sun(c,ct,t):
  bgd(c,(.36,.68,.95),(.24,.55,.88),.6);d=cl(ct,0,60)*DAYS
  star(c,150,150,300+10*math.sin(t*4),205,14,t*.25);fil(c,(1,.6,.15));ink(c,8);ball(c,150,150,188,YEL,8,(1,.55,.1))
  # sunglasses + grin
  for k in(-1,1):c.new_path();rr(c,150+k*66-54,96,108,62,22);fil(c,INK);c.new_path();poly(c,[(150+k*66-30,104),(150+k*66-10,104),(150+k*66-32,146),(150+k*66-46,146)]);c.set_source_rgba(1,1,1,.5);c.fill()
  c.new_path();c.move_to(130,112);c.line_to(170,112);ink(c,12);c.new_path();c.arc(160,196,62,.25,PI-.45);ink(c,10)
  for i in range(5):
    a=.12+i*.115
    for j in range(6):
      q=(j/6+t*.5)%1
      if ct<60:
        r=320+q*330;c.save();c.translate(150+r*math.cos(a),150+r*math.sin(a));c.rotate(a);rr(c,-26,-8,52,16,8);fil(c,YEL);ink(c,4);c.restore()
  globe(c,800,300,128,5+14*math.sin(t*.5),18,7)
  rr(c,150,462,650,118,24);fil(c,WHT);ink(c,9);c.new_path();rr(c,800,496,30,50,8);fil(c,INK);c.new_path()
  for i in range(6):
    q=cl(d-i,0,1);x=166+i*104;c.new_path();c.rectangle(x,478,96*q,86);fil(c,(.3,.78,.35));c.new_path();c.rectangle(x,478,96,86);ink(c,5);T(c,f'DAY {i+1}',x+48,536,34,INK if q>.5 else (.6,.6,.62))
  return f'{d:.1f}',"DAYS OF HUMANITY'S ENERGY"
SC=[(s_light,.05,6.35,'KRAKK!',(770,150),YEL,BLU),(s_heart,7.0,15.4,'BZZZZ!',(560,235),WHT,TEA),(s_dust,16.05,21.2,'PLINK!',(780,210),TEA,YEL),(s_rain,21.85,27.0,'SPLOSH!',(800,470),WHT,BLU),
(s_pool,27.65,32.6,'WHOOSH!',(250,140),YEL,BLU),(s_baby,33.25,38.2,'WAAAH!',(760,470),YEL,RED),(s_cell,38.85,43.75,'POP! POP!',(740,130),YEL,RED),(s_sun,47.4,53.4,'ZAP!',(600,120),WHT,(1,.55,.1))]
SLOT=[(0,0),(1,0),(2,0),(0,1),(2,1),(0,2),(1,2),(2,2)]
FR=(50,415);K=314/970;GX,GY=328,293
HUE=[NAV,(.75,.25,.3),PUR,(.25,.42,.6),(.85,.6,.2),(.15,.55,.52),(.8,.35,.4),(.2,.5,.8)]
def slot(i,j):return FR[0]+i*GX,FR[1]+j*GY
def card(c,i,ct,t):
  fn=SC[i][0];c.save();c.rectangle(0,0,CW,CHH);c.clip();v,lb=fn(c,ct,t);c.new_path();c.rectangle(0,AH,CW,CHH-AH);fil(c,CR);c.new_path()
  if isinstance(v,tuple):
    for q,l,x in zip(v,lb,(243,728)):M(c,q,x,AH+142,142,RED);T(c,l,x,AH+228,68)
    c.new_path();c.move_to(CW/2,AH);c.line_to(CW/2,CHH);ink(c,8)
  else:
    M(c,v,CW/2,AH+142,142,RED);T(c,lb,CW/2,AH+228,70)
  c.new_path();c.move_to(0,AH);c.line_to(CW,AH);ink(c,10);c.restore();c.new_path();c.rectangle(0,0,CW,CHH);ink(c,14)
def place(c,i,ct,t,x,y,k,rot=0):
  c.save();c.translate(x+CW*k/2,y+CHH*k/2);c.rotate(rot);c.scale(k,k);c.translate(-CW/2,-CHH/2);c.new_path();c.rectangle(16,20,CW,CHH);c.set_source_rgba(*INK,.45);c.fill();card(c,i,ct,t);c.restore()
def empty(c,x,y,n):
  c.new_path();c.rectangle(x,y,314,279);fil(c,CR);dots(c,(.85,.78,.62),.7,.26,18);ink(c,5);T(c,str(n),x+157,y+186,130,(.82,.75,.6))
def mystery(c,x,y,t,k=1,q=0):
  if k<=0:return
  c.save();c.translate(x+157,y+140);c.scale(k,k);c.new_path();c.rectangle(-157,-140,314,279);fil(c,INK);dots(c,(.25,.22,.36),1,.3,18);ink(c,6,YEL)
  s=1+.06*math.sin(t*2*PI);T(c,'?',0,62*s,205*s,YEL,stroke=14,sc=RED);M(c,'??? KM',0,122,44,WHT);c.restore()
def back(c,col,t):
  c.set_source_rgba(*col,1);c.paint();lt=tuple(min(1,q*1.18+.05) for q in col)
  for i in range(12):a=t*.05+i*PI/6;poly(c,[(540,846),(540+1700*math.cos(a),846+1700*math.sin(a)),(540+1700*math.cos(a+PI/12),846+1700*math.sin(a+PI/12))]);c.set_source_rgba(*lt,1);c.fill()
  c.new_path();c.rectangle(0,1290,W,630);dots(c,tuple(q*.7 for q in col),.55,.33,34);c.new_path()
def clock(c,ct):
  s=min(60,max(0,int(ct)));last=ct>=50;k=1+.07*math.exp(-7*(ct%1)) if ct<60 else 1+.25*math.exp(-5*(ct-60))*math.cos(14*(ct-60))
  c.save();c.translate(540,300);c.rotate(-.025);c.scale(k,k);rr(c,-205,-88,420,182,18);c.set_source_rgba(*INK,1);c.fill();rr(c,-215,-96,420,182,18);fil(c,RED if last else YEL);ink(c,9);M(c,f'{s//60}:{s%60:02d}',-5,56,160,WHT if last else INK,stroke=14 if last else 0);c.restore()
def cap(c,ct):
  for a,b,s in CH:
    if a<=ct<b+.06:
      k=.92+.08*ez((ct-a)/.12);z=72*k;c.select_font_face('Archivo Black',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(z);w=c.text_extents(s)[4]
      if w>890:z*=890/w
      T(c,s,540,1402,z,YEL if any(q in s.lower() for q in('forty','twenty','thirty','sixteen','eighty','four new','four million','six days','two','thousand','hundred','billion','sixty')) else WHT,fam='Archivo Black',stroke=18);return
def grid(c,ct,t,upto=99,skip=()):
  for i,(gx,gy) in enumerate(SLOT):
    x,y=slot(gx,gy)
    if i in skip or i>upto:empty(c,x,y,i+1 if i<4 else i+1)
    else:place(c,i,ct,t,x,y,K)
def new():return Fr(np.zeros((H,W,4),np.uint8))
# ---------- cover + empty page ----------
def cover(c,t):
  back(c,(.86,.25,.22),t);u=t
  star(c,540,1010,560+12*math.sin(t*5),440,18,t*.12);fil(c,YEL);ink(c,12);globe(c,540,1010,340,-40+t*22,18,12)
  an=-PI/2+2*PI*t/3.6
  for i in range(12):a=i*PI/6;c.new_path();c.move_to(540+365*math.cos(a),1010+365*math.sin(a));c.line_to(540+405*math.cos(a),1010+405*math.sin(a));ink(c,14)
  c.new_path();c.move_to(540,1010);c.line_to(540+300*math.cos(an),1010+300*math.sin(an));ink(c,30);c.new_path();c.move_to(540,1010);c.line_to(540+296*math.cos(an),1010+296*math.sin(an));ink(c,14,RED);ball(c,540,1010,26,RED,9)
  c.save();c.translate(540,400);c.rotate(-.03);T(c,'60 SECONDS',0,0,205,WHT,stroke=30);T(c,'ON EARTH',0,165,170,YEL,stroke=28);c.restore()
def intro(c,t):
  v=t-3.35
  if v<0:cover(c,t);return
  back(c,(.2,.42,.72),t)
  for i,(gx,gy) in enumerate(SLOT):
    x,y=slot(gx,gy);k=pop(v-.05*i,.2)
    if k>0:c.save();c.translate(x+157,y+140);c.scale(k,k);c.translate(-x-157,-y-140);empty(c,x,y,i+1);c.restore()
  x,y=slot(1,1);w=ez((t-5.6)/.4)*win(t,5.6,7.5,.3);mystery(c,x,y,t,pop(v-.5,.25)*(1+.32*w));clock(c,0)
# ---------- finale: Earth carrying a sofa round the Sun ----------
LAND5=[p for p in topo('land-50m.json') if p[:,0].min()<-60 and p[:,0].max()>-100 and p[:,1].max()>15]
SP=[(R.uniform(0,1),R.uniform(180,1900),R.uniform(.6,1.6),R.uniform(60,260)) for _ in range(60)]
def sofa(c,x,y,s,t,blow,calm=0):
  c.save();c.translate(x,y);c.scale(s,s);c.rotate(.02*math.sin(t*9))
  for d in(-150,150):c.new_path();c.rectangle(d-12,-14,24,34);fil(c,(.45,.28,.16));ink(c,7)
  rr(c,-200,-190,400,150,40);fil(c,RED);ink(c,9);rr(c,-190,-92,380,84,24);fil(c,(.98,.38,.32));ink(c,9)
  # person
  c.new_path();c.move_to(-46,-88);c.curve_to(-56,-190,-40,-222,0,-222);c.curve_to(40,-222,56,-190,46,-88);c.close_path();fil(c,TEA);ink(c,8)
  for d in(-1,1):
    c.new_path();c.move_to(d*24,-96);c.line_to(d*34+20,-72);c.line_to(d*30+26,4);ink(c,46);c.new_path();c.move_to(d*24,-96);c.line_to(d*34+20,-72);c.line_to(d*30+26,4);ink(c,30,BLU);rr(c,d*30+4,0,58,26,12);fil(c,WHT);ink(c,6)
  rr(c,-236,-140,66,132,28);fil(c,RED);ink(c,9);rr(c,170,-140,66,132,28);fil(c,RED);ink(c,9)
  ball(c,0,-268,58,(.95,.76,.58),8)
  c.new_path();c.move_to(48,-300)
  for i in range(6):a=-.45-i*.42;c.line_to(math.cos(a)*62-blow*(22+16*math.sin(t*17+i*1.3)),-268+math.sin(a)*(66)-(18 if i%2 else 4));c.line_to(math.cos(a-.2)*60-blow*8,-268+math.sin(a-.2)*60)
  c.line_to(-58,-262);c.curve_to(-40,-306,10,-306,48,-300);c.close_path();fil(c,(.3,.18,.12));ink(c,7)
  for d in(-10,28):ball(c,d,-262,7,INK,0)
  c.new_path()
  if calm:c.arc(12,-250,18,.3,PI-.3)
  else:c.move_to(2,-236);c.line_to(26,-236)
  ink(c,6)
  c.new_path();c.move_to(-34,-190);c.line_to(-6,-140);c.line_to(48,-166);ink(c,34);c.new_path();c.move_to(-34,-190);c.line_to(-6,-140);c.line_to(48,-166);ink(c,20,TEA);c.save();c.translate(62,-182);c.rotate(.25);rr(c,-20,-34,40,68,8);fil(c,INK);c.new_path();rr(c,-14,-28,28,54,4);fil(c,(.6,.9,1));c.new_path();c.restore();c.restore()
def ride(c,ct,t):
  c.set_source_rgba(*NAV,1);c.paint();c.rectangle(0,0,W,H);dots(c,(.16,.22,.46),.8,.3,34);c.new_path()
  for p,y,s,l in SP:
    x=W+300-((p+t*.9*s)%1)*(W+700);c.new_path();c.move_to(x,y);c.line_to(x+l*1.5,y);c.set_source_rgba(1,1,1,.75);c.set_line_width(3+4*s);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
  # the Sun sits far below-left, its orbit line under the Earth
  star(c,60,1880,560,430,20,t*.1);fil(c,(1,.6,.15));ink(c,10);ball(c,60,1880,400,YEL,10,(1,.55,.1))
  x,y=540+14*math.sin(t*2.1),1090+10*math.sin(t*3.3)
  for i in range(9):
    yy=y-230+i*58;l=230+90*math.sin(t*13+i*2);c.new_path();q=x-math.sqrt(max(0,290**2-(yy-y)**2))-18;c.move_to(q,yy);c.line_to(q-l*.9,yy);ink(c,16);c.new_path();c.move_to(q,yy);c.line_to(q-l*.9,yy);ink(c,8,YEL if i%2 else WHT)
  globe(c,x,y,290,-60+t*5,20,12);sofa(c,x+6,y-296,.86,t,1,ct>81.2)
def odo(c,ct):
  u=ct-71.5
  if u<=0:return
  q=1-(1-cl(u/2.6))**3;km=1786.8*q;k=pop(u,.25);c.save();c.translate(540,330);c.scale(k,k);rr(c,-370,-112,760,280,24);c.set_source_rgba(0,0,0,.6);c.fill();rr(c,-385,-122,760,280,24);fil(c,YEL);ink(c,11);M(c,f'{int(km+.5):,} KM',-5,56,176,INK);T(c,f'{int(km/1.609344+.5):,} MILES IN ONE MINUTE',-5,130,58,RED);c.restore()
def usmap(c,ct,t):
  u=ct-78.2
  if u<=0 or ct>81.5:return
  k=pop(u,.25)*(1-ez((ct-81.2)/.25))
  if k<=0:return
  c.save();c.translate(540,908);c.rotate(-.015);c.scale(k,k);w,h=860,740;c.rectangle(-w/2+14,-h/2+18,w,h);c.set_source_rgba(0,0,0,.6);c.fill();c.rectangle(-w/2,-h/2,w,h);c.set_source_rgba(.4,.74,.95,1);c.fill_preserve();c.save();c.clip()
  s=34;fx=lambda lo:(lo+76.6)*s*math.cos(math.radians(33.5));fy=lambda la:-(la-33.0)*s
  for p in LAND5:poly(c,[(fx(a),fy(b)) for a,b in p]);fil(c,(.98,.88,.6));ink(c,5)
  A=(fx(-74.006),fy(40.7128));B=(fx(-80.1918),fy(25.7617));q=ez((u-.25)/.9);Q=(A[0]+(B[0]-A[0])*q,A[1]+(B[1]-A[1])*q);c.restore();c.new_path();c.rectangle(-w/2,-h/2,w,h);ink(c,12)
  c.new_path();c.move_to(*A);c.line_to(*Q);ink(c,22);c.new_path();c.move_to(*A);c.line_to(*Q);ink(c,10,RED)
  for p in(A,B):ball(c,*p,17,RED,7)
  T(c,'NEW YORK',A[0]-28,A[1]-14,62,WHT,al='r',stroke=14);T(c,'MIAMI',B[0]-34,B[1]+62 if False else B[1]+22,62,WHT,al='r',stroke=14);T(c,'1,758 KM',150,120,84,YEL,stroke=16);c.restore()
def frame(t):
  ct=t-T0;f=new();c=f.c
  if ct<0:intro(c,t);cap(c,ct);f.s.flush();return f.a
  z=ez((ct-70.0)/.75)
  if z>=1:
    ride(c,ct,t);odo(c,ct);usmap(c,ct,t);cap(c,ct);f.s.flush();return f.a
  cur=next((i for i,s in enumerate(SC) if s[1]<=ct<s[2]+.5),None);done=sum(ct>=s[2]+.5 for s in SC)
  col=HUE[cur] if cur is not None else (.2,.42,.72);back(c,col,t)
  for i,(gx,gy) in enumerate(SLOT):
    x,y=slot(gx,gy)
    if i<done:place(c,i,ct,t,x,y,K)
    elif i!=cur:empty(c,x,y,i+1)
  mystery(c,*slot(1,1),t)
  # second whale beat gets a call-out ring round its panel
  for b in BEATS:
    u=ct-b
    if done>1 and -.15<=u<2.3:
      x,y=slot(1,0);w_=win(u,-.15,2.3,.2);k=K*(1+.6*w_);place(c,1,ct,t,x+157-CW*k/2,y,k);bang(c,'BA-DUM!',x+157,y+588,84,-.05,pop(u-.05,.2)*(1-ez((u-2.05)/.2)),WHT)
  if cur is not None:
    _,a,b,wd,pos,bc,tc=SC[cur];s=ez((ct-b)/.45);gx,gy=slot(*SLOT[cur]);e=ct-a;k=1+.22*(1-ez(e/.2));x=FR[0]*(1-s)+gx*s;y=FR[1]*(1-s)+gy*s;kk=(1-s)+K*s;kk*=k;x-=CW*(k-1)/2;y-=CHH*(k-1)/2
    place(c,cur,ct,t,x,y,kk,.05*(1-ez(e/.2)))
    bang(c,wd,x+pos[0],y+pos[1],112,-.12,pop(e-.22,.2)*(1-ez((e-1.5)/.2)),bc,tc)
    if cur==1:bang(c,'BA-DUM!',FR[0]+300,FR[1]+430,120,.08,pop(ct-14.25,.2)*(1-ez((ct-15.2)/.18)),WHT,RED)
  clock(c,ct)
  if ct>=60:bang(c,'TIME!',896,300,84,.1,pop(ct-60.05,.2)*(1-ez((ct-61.4)/.2)),WHT,RED)
  # recap: ring the three panels being named
  for i,a,b in((0,61.5,63.9),(3,63.9,66.7),(5,66.7,69.6)):
    if a<=ct<b:
      gx,gy=slot(*SLOT[i]);w=win(ct,a,b,.2);k=K*(1+.42*w);X=cl(gx-157*.42*w,44,1030-CW*k);Y=gy-140*.42*w;place(c,i,ct,t,X,Y,k)
  if z>0:
    gx,gy=slot(1,1);x0=gx*(1-z);y0=gy*(1-z);w=314*(1-z)+W*z;h=279*(1-z)+H*z;c.save();c.new_path();c.rectangle(x0,y0,w,h);c.clip();k=max(w/W,h/H);c.translate(x0+w/2,y0+h/2);c.scale(k,k);c.translate(-W/2,-H/2);ride(c,ct,t);c.restore();c.new_path();c.rectangle(x0,y0,w,h);ink(c,14)
  cap(c,ct);f.s.flush();return f.a
run('minute',frame,DUR)
