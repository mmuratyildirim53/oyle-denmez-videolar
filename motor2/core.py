from common import *
N='core';T0=7.8;DUR=T0+78.5;CH=chunks(N);random.seed(2);rng=np.random.default_rng(2)
CR=(.96,.91,.78);INK=(.16,.12,.14);RE=6371.
g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.9);g=g/g.std()*5
TEX=np.clip(np.repeat((246+g)[:,:,None],4,2),0,255).astype(np.uint8)
# halftone dots, drawn once
HT=np.zeros((H,W),np.float32)
yy,xx=np.mgrid[0:H,0:W];u=(xx+yy)*.7071;v=(xx-yy)*.7071;HT=((np.sin(u*.42)*np.sin(v*.42)+1)/2).astype(np.float32)
LAY=[(6371,(.80,.33,.20)),(6371-35,(.89,.46,.24)),(6371-700,(.93,.56,.28)),(6371-2890,(.98,.76,.32)),(6371-5150,(1,.95,.72))]
CAM=[(-8,1.0,.55),(-5,1.0,.55),(-1.2,4.9,0),(9,4.3,0),(14.5,3.4,0),(19,1.0,.55),(22.5,1.0,.55),(26.5,3.0,0),(33,3.0,0),(37,1.0,.55),(42.5,1.0,.55),(46.5,3.4,0),(60,3.4,0),(63,3.4,0),(66,1.0,.55),(90,1.0,.55)]
def cam(ct):
  for (a,z,w),(b,z2,w2) in zip(CAM,CAM[1:]):
    if a<=ct<=b:k=ez((ct-a)/(b-a));return z*(1-k)+z2*k,w*(1-k)+w2*k
S0=425/RE
SW=[(random.uniform(0,6.283),random.uniform(.60,.93),random.choice([-1,1])) for _ in range(26)]
DIA=[(random.uniform(-.16,.16),random.uniform(140,230),random.uniform(.6,1.2)) for _ in range(26)]
def grav(d):
  K=[(0,9.8),(700,10.0),(2890,10.7),(5150,4.4),(6371,0)]
  for (a,p),(b,q) in zip(K,K[1:]):
    if a<=d<=b:return p+(q-p)*(d-a)/(b-a)
  return 0
def drill(c,x,y,s,t,on):
  c.save();c.translate(x,y);c.scale(s,s);c.rotate(.03*math.sin(t*31)*on);c.set_line_join(C.LINE_JOIN_ROUND)
  if on:
    for i in range(5):
      u=(t*2.4+i*.2)%1
      for sg in(-1,1):circ(c,sg*(34+u*44),62-u*70,10*(1-u),(1,.95,.8),1-u)
  def st(col,w=6):c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w);c.stroke()
  for sg in(-1,1):c.new_path();c.move_to(sg*30,-52);c.line_to(sg*66,-98);c.line_to(sg*58,-22);c.line_to(sg*34,-10);c.close_path();st((.12,.45,.47))
  c.new_path();c.move_to(-42,20);c.curve_to(-44,-60,-24,-104,0,-118);c.curve_to(24,-104,44,-60,42,20);c.close_path();st((.95,.93,.86))
  c.new_path();c.rectangle(-43,4,86,22);st((.12,.45,.47));c.new_path();c.arc(0,-44,24,0,7);st((.55,.85,.88));circ(c,0,-38,12,INK);circ(c,-4,-41,3,(1,1,1));circ(c,5,-41,3,(1,1,1))
  c.new_path();c.move_to(-40,26);c.line_to(40,26);c.line_to(0,104);c.close_path();st((.70,.70,.72));c.save();c.new_path();c.move_to(-40,26);c.line_to(40,26);c.line_to(0,104);c.close_path();c.clip();c.set_source_rgb(*INK);c.set_line_width(5);c.new_path()
  for i in range(-2,7):o=(i*17+(t*150*on)%17);c.move_to(-46,26+o);c.line_to(46,12+o+20)
  c.stroke();c.restore();c.restore()
def frame(t):
  ct=t-T0;cc=cl(ct,0,60);d=RE*cc/60;z,wh=cam(ct);S=S0*z;f=Fr(np.zeros((H,W,4),np.uint8));c=f.c;c.set_source_rgb(*CR);c.paint()
  # retro sunburst sky
  c.save();c.translate(540,930);n=28
  for i in range(n):
    c.new_path();c.move_to(0,0);a=i*6.283/n+t*.03;c.line_to(1700*math.cos(a),1700*math.sin(a));c.line_to(1700*math.cos(a+3.1416/n),1700*math.sin(a+3.1416/n));c.close_path();c.set_source_rgb(.55,.78,.74);c.fill()
  c.restore()
  # world transform: focus blends between the drill and the whole planet
  py=860;cy_f=py+(RE-d)*S;cy_w=930;cy=cy_f*(1-wh/.55)+cy_w*(wh/.55) if wh<=.55 else cy_w;cx=540;dy=cy-(RE-d)*S
  for i,(r,col) in enumerate(LAY):
    q=r*S;c.new_path();c.arc(cx,cy,q,0,7);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7 if i in(0,3,4) else 3);c.stroke()
  # surface decoration
  for i in range(-14,15):
    a=-1.5708+i*.028+.014;r=RE*S;x,y=cx+r*math.cos(a),cy+r*math.sin(a)
    if z>2 and -80<y<H:
      c.save();c.translate(x,y);c.rotate(a+1.5708);k=min(1.4,z*.29);c.scale(k,k);c.new_path()
      if i%3:c.move_to(-26,0);c.line_to(0,-(62+18*(i%4)));c.line_to(26,0);c.close_path();c.set_source_rgb(.20,.50,.38)
      else:c.rectangle(-22,-46,44,46);c.set_source_rgb(.95,.93,.86)
      c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke();c.restore()
  # mantle convection swirls
  c.set_line_cap(C.LINE_CAP_ROUND)
  for a,rr0,sg in SW:
    r=RE*rr0*S;x,y=cx+r*math.cos(a),cy+r*math.sin(a)
    if -300<x<W+300 and -300<y<H+300 and rr0>.575:
      R1=min(260*S,150);c.new_path();o=t*.5*sg;c.set_source_rgba(1,.88,.62,.55);c.set_line_width(max(3,16*S*4));c.arc(x,y,R1,o,o+3.6);c.stroke();ex,ey=x+R1*math.cos(o+3.6),y+R1*math.sin(o+3.6);circ(c,ex,ey,max(4,30*S*3),(1,.88,.62),.7)
  # flowing metal lines in the outer core
  ro,ri=(RE-2890)*S,(RE-5150)*S
  for j in range(7):
    r=ri+(ro-ri)*(j+.8)/7.6
    for k in range(5):
      a=k*1.2566+t*(.5+.12*j)*(1 if j%2 else -1);c.new_path();c.arc(cx,cy,r,a,a+.62);c.set_source_rgba(1,.93,.60,.85) if (j+k)%2 else c.set_source_rgba(.90,.45,.15,.75);c.set_line_width((ro-ri)/7.6*.34);c.stroke()
  for r,n1 in((ri*.72,10),(ri*.38,6)):
    for k in range(n1):a=k*6.283/n1;circ(c,cx+r*math.cos(a),cy+r*math.sin(a),max(3,ri*.045),(.95,.80,.45))
  # diamonds and earthquakes
  dm=ez((z-1.7)/.8)
  if dm>0 and d<2600:
    for a,dp,s in DIA:
      r=(RE-dp)*S;x,y=cx+r*math.sin(a),cy-r*math.cos(a)
      if 0<x<W and 0<y<H:
        k=13*s*(1+.25*math.sin(t*6+a*90))*z/3.8*dm+.1;c.new_path();c.move_to(x-k,y-k*.35);c.line_to(x-k*.5,y-k*.9);c.line_to(x+k*.5,y-k*.9);c.line_to(x+k,y-k*.35);c.line_to(x,y+k);c.close_path();c.set_source_rgb(.72,.95,1);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.5);c.stroke()
  # tunnel
  if ct>0:c.new_path();c.set_source_rgb(.30,.16,.14);c.set_line_width(40*min(1,.42+z*.16));c.set_line_cap(C.LINE_CAP_BUTT);c.move_to(cx,cy-RE*S-6);c.line_to(cx,dy);c.stroke()
  ds=min(1.15,.42+z*.19)
  drill(c,cx+(12*math.sin(t*1.3) if ct>62 else 0),dy-(38*ds if ct<=0 else 0)-(70*ds if ct<0 else 0)+(10*math.sin(t*1.7) if ct>62 else 0),ds,t,1 if 0<ct<60 else 0)
  # equal pull arrows at the center
  a=ez((ct-66.4)/.5)
  if a>0:
    for i in range(8):
      q=i*.7854+.39;r=RE*S*.62+18*math.sin(t*4);c.save();c.translate(cx,cy);c.rotate(q);c.new_path();c.move_to(96,0);c.line_to(r-40,0);c.set_source_rgba(.12,.45,.47,a);c.set_line_width(20);c.stroke();c.new_path();c.move_to(r,0);c.line_to(r-56,-34);c.line_to(r-56,34);c.close_path();c.fill();c.restore()
  f.s.flush()
  # halftone shading toward the edges
  # header band
  c.new_path();c.rectangle(0,0,W,(470 if ct>=0 else 520));c.set_source_rgb(*INK);c.fill();c.new_path();c.rectangle(0,(470 if ct>=0 else 520),W,12);c.set_source_rgb(.93,.45,.24);c.fill()
  if ct<0:
    text(c,'EARTH EXPRESS',540,330,112,CR);text(c,'SURFACE TO CENTER IN 60 SECONDS',540,400,47,(.98,.76,.32));text(c,'ONE WAY  ·  NO REFUNDS',540,462,34,(.55,.78,.74))
  else:
    s=int(cc);mono(c,f'{s//60}:{s%60:02d}',540,335,150,(.98,.45,.30) if 50<=ct<60 else CR);mono(c,f'{d:,.0f} km DEEP',540,425,66,(.98,.76,.32))
    # gravity dial
    if ct<66:
      x,y,r=150,1230,92;G1=grav(d);circ(c,x,y,r+10,INK);circ(c,x,y,r,CR);c.new_path();c.set_source_rgb(*INK);c.set_line_width(5)
      for k in range(7):q=3.6+k*.483;c.move_to(x+r*.78*math.cos(q),y+r*.78*math.sin(q));c.line_to(x+r*.95*math.cos(q),y+r*.95*math.sin(q))
      c.stroke();q=3.6+min(1.1,G1/9.8)/1.1*2.9;c.new_path();c.set_source_rgb(.85,.25,.16);c.set_line_width(10);c.move_to(x,y);c.line_to(x+r*.72*math.cos(q),y+r*.72*math.sin(q));c.stroke();circ(c,x,y,11,INK);text(c,'YOUR WEIGHT',x,y+44,20,INK);text(c,f'{G1/9.8*100:.0f}%',x,y+76,30,INK)
  L=[(.5,4.2,'DEEPEST HOLE: 12.3 KM','PASSED IN 0.12 SECONDS'),(9,14.4,'DIAMOND COUNTRY','AROUND 150 KM DOWN'),(15,18.6,'700 KM','THE DEEPEST EARTHQUAKES'),(19.2,26.8,'THE MANTLE','2,890 KM OF SLOW ROCK'),(27.2,34.6,'OUTER CORE','LIQUID IRON AND NICKEL'),(35,41,'MAGNETIC FIELD','MADE HERE'),(48.5,55,'INNER CORE','SOLID METAL, ~5,200 °C'),(60.3,66,'THE CENTER','6,371 KM DOWN')]
  for p,q,a1,b1 in L:
    a=win(ct,p,q,.25)
    if a>0:
      c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(54);w=c.text_extents(a1)[4];c.set_font_size(32);w=max(w,c.text_extents(b1)[4])+60;x=640-w/2;o=(1-a)*30;c.new_path();c.rectangle(x+10,1190+o,w,128);c.set_source_rgba(*INK,.5*a);c.fill();c.new_path();c.rectangle(x,1180+o,w,128);c.set_source_rgba(*CR,a);c.fill_preserve();c.set_source_rgba(*INK,a);c.set_line_width(6);c.stroke();text(c,a1,640,1242+o,54,(.80,.26,.16),a);text(c,b1,640,1288+o,32,INK,a)
  f.s.flush();cv2.multiply(f.a,TEX,dst=f.a,scale=1/255.)
  caption(c,CH,ct,1405,(.98,.80,.36),col=(1,.98,.92),st=INK);f.s.flush();return f.a
run(N,frame,DUR)
