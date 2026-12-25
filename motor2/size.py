from common import *
N='size';T0=8.0;DUR=T0+78.5;CH=chunks(N);INK=(.13,.11,.20);D0=.0005;RATE=math.log10(1.3914e9/D0)/60
BGC=[(0,(1,.83,.30)),(9,(1,.83,.30)),(10,(1,.52,.42)),(16.5,(1,.52,.42)),(17.5,(.45,.82,.70)),(22.5,(.45,.82,.70)),(23.5,(.35,.68,.95)),(29.5,(.35,.68,.95)),(30.5,(.98,.62,.78)),(36.5,(.98,.62,.78)),(38,(.55,.55,.92)),(44,(.55,.55,.92)),(46,(.20,.20,.42)),(60,(.13,.11,.28))]
def bgc(t):
  t=cl(t,0,60)
  for (a,p),(b,q) in zip(BGC,BGC[1:]):
    if a<=t<=b:k=(t-a)/(b-a);return tuple(p[i]*(1-k)+q[i]*k for i in range(3))
GY=1190;R0=205;YX=300
def fill(c,col,ln=0):
  c.set_source_rgb(*col)
  if ln:c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(ln);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
  else:c.fill()
def ball(c,x,y,r,col,t,kind='',eyes=1,lw=9):
  c.new_path();c.arc(x,y,r,0,7);c.save();c.set_source_rgb(*col);c.fill_preserve();c.clip()
  if kind=='tennis':
    c.set_source_rgb(1,1,1);c.set_line_width(r*.10);c.new_path();c.arc(x-r*1.25,y,r*.95,0,7);c.stroke();c.arc(x+r*1.25,y,r*.95,0,7);c.stroke()
  if kind=='sand':
    for i in range(9):circ(c,x+r*.75*math.cos(i*2.4)*((i%3+1)/3),y+r*.75*math.sin(i*2.4)*((i%3+1)/3),r*.07,(.80,.62,.36))
  if kind=='moon':
    for p,q,s in((-.4,-.35,.24),(.35,-.5,.16),(.45,.4,.26),(-.3,.5,.15)):circ(c,x+p*r,y+q*r,s*r,(.70,.70,.76))
  if kind=='earth':
    for p,q,s in((-.45,-.4,.42),(.45,.15,.44),(-.25,.65,.32)):circ(c,x+p*r,y+q*r,s*r,(.40,.76,.42))
  if kind=='jup':
    for o in(-.7,-.35,.02,.45):c.new_path();c.set_source_rgb(.80,.52,.36);c.rectangle(x-r,y+o*r,2*r,r*.17);c.fill()
    c.save();c.translate(x+r*.4,y+r*.32);c.scale(1,.6);circ(c,0,0,r*.2,(.84,.34,.24));c.restore()
  c.restore();c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*INK);c.set_line_width(max(2,lw));c.stroke()
  if eyes:
    bl=.12 if (t%3.1)<.12 else 1
    for s in(-1,1):
      c.save();c.translate(x+s*r*.3,y-r*.12);c.scale(1,bl);circ(c,0,0,r*.17,(1,1,1));circ(c,r*.05,0,r*.095,INK);c.restore();circ(c,x+s*r*.52,y+r*.2,r*.10,(1,.55,.5),.6)
    c.new_path();c.set_source_rgb(*INK);c.set_line_width(r*.045);c.set_line_cap(C.LINE_CAP_ROUND)
    if eyes==2:c.arc(x,y+r*.12,r*.17,0,math.pi);c.close_path();c.set_source_rgb(.5,.1,.15);c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
    else:c.arc(x,y+r*.10,r*.17,.3,2.84);c.stroke()
def person(c,x,y,h):
  u=h/170.;c.save();c.translate(x,y);c.scale(u,u);c.set_line_cap(C.LINE_CAP_ROUND)
  for col,lw in((INK,34),((.25,.35,.70),22)):
    c.new_path();c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(-12,-80);c.line_to(-16,-12);c.move_to(12,-80);c.line_to(18,-12);c.stroke()
  for col,lw in((INK,26),((.96,.75,.58),15)):
    c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(-24,-122);c.line_to(-46,-84);c.move_to(24,-122);c.line_to(52,-148);c.stroke()
  rr(c,-28,-134,56,66,18);fill(c,(.95,.35,.32),6);c.new_path();c.arc(0,-152,23,0,7);fill(c,(.96,.75,.58),6);c.new_path();c.arc(0,-156,24,3.3,6.1);fill(c,(.35,.22,.15),5)
  circ(c,-7,-150,3,INK);circ(c,9,-150,3,INK);c.restore()
def ant(c,x,y,L):
  u=L/100.;c.save();c.translate(x,y);c.scale(u,u);c.set_source_rgb(*INK);c.set_line_width(3.4);c.set_line_cap(C.LINE_CAP_ROUND);c.new_path()
  for i in(-1,0,1):c.move_to(50+i*7,-20);c.line_to(50+i*22,-24);c.line_to(50+i*30,0)
  c.move_to(84,-28);c.line_to(97,-42);c.stroke()
  for q,r,s in((20,20,.72),(50,12,.8),(78,13,.9)):c.save();c.translate(q,-22);c.scale(1,s);circ(c,0,0,r,(.42,.18,.14));c.restore()
  circ(c,82,-25,2.6,(1,1,1));c.restore()
def bus(c,x,y,L):
  u=L/120.;c.save();c.translate(x,y);c.scale(u,u);rr(c,0,-38,120,32,5);fill(c,(1,.72,.15),2.4)
  for i in range(6):rr(c,7+i*18,-32,14,11,2);fill(c,(.75,.92,1),1.4)
  for q in(26,94):c.new_path();c.arc(q,-6,6.4,0,7);fill(c,(.25,.25,.3),2);c.new_path()
  c.restore()
def whale(c,x,y,L):
  u=L/300.;c.save();c.translate(x,y);c.scale(u,u);c.new_path();c.move_to(4,-34);c.curve_to(6,-74,70,-78,130,-66);c.curve_to(190,-54,240,-42,262,-46);c.line_to(292,-72);c.curve_to(298,-54,288,-42,276,-36);c.curve_to(292,-30,298,-18,290,-8);c.line_to(256,-28);c.curve_to(200,-6,60,4,24,-8);c.curve_to(8,-14,3,-22,4,-34);c.close_path();fill(c,(.25,.45,.72),4)
  c.new_path();c.move_to(8,-28);c.curve_to(40,-18,90,-14,140,-14);c.curve_to(80,-2,40,-2,24,-8);c.curve_to(12,-12,7,-20,8,-28);fill(c,(.80,.90,.97));circ(c,40,-40,3.6,INK);c.new_path();c.move_to(92,-22);c.line_to(120,8);c.line_to(118,-18);c.close_path();fill(c,(.20,.38,.62),3);c.restore()
def eiffel(c,x,y,h):
  u=h/330.;c.save();c.translate(x,y);c.scale(u,u);c.new_path();c.move_to(-62,0);c.curve_to(-30,-70,-14,-160,-4,-300);c.line_to(-2,-330);c.line_to(2,-330);c.line_to(4,-300);c.curve_to(14,-160,30,-70,62,0);c.line_to(36,0);c.curve_to(30,-44,-30,-44,-36,0);c.close_path();fill(c,(.62,.42,.32),4)
  for yy,hw in((-62,37),(-122,22),(-282,8)):c.new_path();c.rectangle(-hw,yy-4,2*hw,9);fill(c,(.48,.31,.24),2.4)
  c.restore()
def burj(c,x,y,h):
  u=h/828.;c.save();c.translate(x,y);c.scale(u,u);P=[(0,78),(130,78),(130,64),(270,62),(270,48),(400,46),(400,34),(520,32),(520,20),(610,16),(620,6),(828,1)];c.new_path();c.move_to(-78,0);[c.line_to(-q,-m) for m,q in P];[c.line_to(q,-m) for m,q in P[::-1]];c.close_path();fill(c,(.80,.88,.96),9)
  c.new_path();c.set_source_rgba(.3,.4,.6,.5);c.set_line_width(5)
  for m in range(30,600,34):c.move_to(-12,-m);c.line_to(12,-m)
  c.stroke();c.restore()
def everest(c,x,y,h):
  c.save();c.translate(x,y);c.scale(h/100.,h/100.);c.new_path();c.move_to(-105,0);c.line_to(-62,-48);c.line_to(-48,-42);c.line_to(-14,-88);c.line_to(0,-100);c.line_to(16,-82);c.line_to(44,-52);c.line_to(58,-56);c.line_to(108,0);c.close_path();fill(c,(.48,.50,.66),2.4)
  c.new_path();c.move_to(-24,-75);c.line_to(-14,-88);c.line_to(0,-100);c.line_to(16,-82);c.line_to(26,-71);c.line_to(12,-76);c.line_to(4,-64);c.line_to(-8,-76);c.close_path();fill(c,(1,1,1),1.6);c.restore()
def france(c,x,y,h):
  P=[(.50,0),(.60,.05),(.72,.16),(.96,.24),(.90,.42),(.82,.52),(.88,.68),(.94,.82),(.78,.90),(.62,.86),(.56,.98),(.38,.94),(.22,.86),(.28,.62),(.20,.44),(.02,.32),(.04,.26),(.20,.26),(.22,.16),(.32,.20),(.42,.10)]
  c.new_path();c.move_to(x+(P[0][0]-.5)*h,y-h+P[0][1]*h);[c.line_to(x+(p-.5)*h,y-h+q*h) for p,q in P[1:]];c.close_path();fill(c,(.50,.80,.50),max(2,min(9,h*.02)))
OB=[(.005,'AN ANT','L',ant),(.067,'TENNIS BALL','B',((.82,.95,.25),'tennis')),(1.7,'A PERSON','H',person),(12,'A BUS','L',bus),(30,'BLUE WHALE','L',whale),(330,'EIFFEL TOWER','H',eiffel),(828,'BURJ KHALIFA','H',burj),(8849,'EVEREST','H',everest),(1e6,'FRANCE','H',france),(3.475e6,'THE MOON','B',((.83,.83,.88),'moon')),(1.2756e7,'EARTH','B',((.32,.62,.95),'earth')),(1.42984e8,'JUPITER','B',((.98,.80,.60),'jup')),(1.3914e9,'THE SUN','B',((1,.72,.15),''))]
def fm(d):return f'{d*1000:.1f} mm' if d<.01 else f'{d*100:.0f} cm' if d<1 else f'{d:.1f} m' if d<10 else f'{d:.0f} m' if d<1000 else f'{d/1000:.1f} km' if d<1e4 else f'{d/1000:,.0f} km'
def frame(t):
  ct=t-T0;cc=cl(ct,0,60);you=D0*10**(RATE*cc);bg=bgc(ct);f=Fr(np.zeros((H,W,4),np.uint8));c=f.c;c.set_source_rgb(*bg);c.paint();dark=sum(bg)<1.3
  dbl=cc*RATE/math.log10(2);ph=dbl%1 if 0<ct<60 else .5;pop=1+.045*math.exp(-ph*7) if 0<ct<60 else 1
  # rings rush inward with every doubling
  for k in range(8):
    r=230*2**(k-ph);
    if r<1700:c.new_path();c.arc(YX,GY-R0,r,0,7);c.set_source_rgba(1,1,1,.10 if dark else .20);c.set_line_width(14*min(1.6,r/500));c.stroke()
  if ct>66.2:
    k=ez((ct-66.2)/3);c.set_source_rgba(.07,.05,.16,k);c.paint()
  c.new_path();c.rectangle(0,GY,W,H-GY);c.set_source_rgb(*(q*.80 for q in bg)) if ct<66.2 else c.set_source_rgba(.05,.04,.12,1);c.fill();c.new_path();c.set_source_rgb(*INK);c.set_line_width(9);c.move_to(0,GY);c.line_to(W,GY);c.stroke()
  if ct<66.2:
    xR=YX+R0+45;vis=[]
    for d,n,ty,dr in OB:
      s=d/you*2*R0
      if not 5<s<2600 or (d==1.3914e9 and s>2600):continue
      vis.append((s,d,n,ty,dr))
    for s,d,n,ty,dr in sorted(vis,key=lambda q:-q[0]):
      far=cl((2600-s)/900);wd=s if ty in'BL' else s*{'A PERSON':.5,'EIFFEL TOWER':.4,'BURJ KHALIFA':.2,'EVEREST':2.1,'FRANCE':.95}[n]
      x=xR+(wd/2 if ty!='L' else 0);x+=ez((s-700)/900)*140+ez((s-1300)/1200)*620
      if ty=='B':ball(c,x,GY-s/2,s/2,dr[0],t,dr[1],0 if n!='THE SUN' else 1,min(9,s*.05))
      else:dr(c,x,GY,s)
      tm=math.log10(d/D0)/RATE;ii=[o[0] for o in OB].index(d);nx=math.log10(OB[ii+1][0]/D0)/RATE if ii<len(OB)-1 else 99;a=win(ct,tm-.6,min(tm+3.0,nx-.6,63.5),.18)
      if n in('TENNIS BALL','AN ANT') or a>0:pass
      if a>0:text(c,n,1010,625,62 if len(n)<11 else 54,(1,1,1),a,al='r',stroke=15);text(c,fm(d) if n!='FRANCE' else '~1,000 km',1010,690,44,(1,.92,.45),a,al='r',stroke=12)
  # you
  sx=1+.05*math.sin(t*5) if ct<0 else pop;c.save();c.translate(YX,GY);c.scale(2-sx if ct<0 else pop,sx);
  if ct<66.2:ball(c,0,-R0,R0,(.96,.80,.52),t,'sand',2 if ct>50 or any(0<ct-math.log10(o[0]/D0)/RATE<1 for o in OB) else 1)
  c.restore()
  if ct<66.2 and ct>=0:text(c,'YOU',YX,GY+58,44,(1,1,1),stroke=12)
  if ct>=66.2:
    # next minute: 2.78e12 times wider again = about 409,000 light years
    k=ez((ct-69.4)/1.2);ball(c,540,800,330,(.96,.80,.52),t,'sand',2)
    if k>0:
      c.save();c.translate(540,905);c.scale(k+.001,k*.38+.001);r=330/4.09
      rad(c,0,0,r*1.25,[(0,(1,.95,.8,1)),(.25,(.75,.65,1,.9)),(1,(.4,.4,1,0))])
      for i in range(150):
        q=i/150*2;an=q*4.2+(i%2)*math.pi+t*.4;circ(c,r*(.15+q*.42)*math.cos(an),r*(.15+q*.42)*math.sin(an),2.4+1.6*(i%3),(.95,.9,1),.9)
      c.restore();text(c,'MILKY WAY',540,1010,38,(1,1,1),k,stroke=11)
      text(c,'YOU, 2 MINUTES IN',540,440,54,(1,.92,.45),k,stroke=12)
    text(c,'~400,000 LIGHT-YEARS WIDE' if k>.5 else 'ONE MORE MINUTE...',540,360 if k>.5 else 380,58 if k>.5 else 70,(1,1,1),1,stroke=12)
  elif ct<0:
    a=ez((t-.02)/.2)*ez(-ct/.4);text(c,'SAND TO SUN',540,400,132,(1,1,1),a,stroke=22);text(c,'IN 60 SECONDS',540,490,78,(1,1,1),a,stroke=16)
  else:
    s=min(60,int(ct));mono(c,f'{s//60}:{s%60:02d}',540,335,160,(1,.36,.32) if ct>=50 else (1,1,1),1,20);rr(c,300,372,480,86,43);fill(c,(1,1,1),8);mono(c,fm(you),540,434,54,INK);text(c,f'DOUBLED {int(dbl)}×',540,506,36,(1,1,1),stroke=10)
  if ct<66.2:pass
  caption(c,CH,ct,1405,(1,.92,.45),st=INK);f.s.flush();return f.a
run(N,frame,DUR)
