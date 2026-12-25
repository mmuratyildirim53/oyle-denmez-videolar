from common import *
N='race';T0=7.0;DUR=T0+77;CH=chunks(N);random.seed(8)
w,h=270,480;FO=C.FontOptions(antialias=C.ANTIALIAS_NONE,hint_style=C.HINT_STYLE_FULL)
def pt(c,s,x,y,size,col,al='c',sh=1):
  c.select_font_face('DejaVu Sans',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);c.set_font_options(FO);xa=c.text_extents(s)[4]
  px=round(x-xa/2 if al=='c' else x-xa if al=='r' else x);y=round(y)
  if sh:
    c.set_source_rgb(0,0,0)
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)):c.move_to(px+dx,y+dy);c.show_text(s)
  c.set_source_rgb(*col);c.move_to(px,y);c.show_text(s);c.new_path()
PAL={'k':(20,16,28),'w':(250,250,250),'r':(230,60,60),'o':(250,150,40),'y':(255,220,70),'g':(90,200,90),'d':(40,120,60),'b':(70,140,250),'n':(150,95,50),'t':(235,190,140),'s':(150,160,180),'l':(200,210,225),'c':(110,235,250),'p':(200,120,240),'m':(110,70,40)}
SP={
'snail':["......y..y","......g..g","..nnn.g.gg","..nmmnnggg",".nmnnmnggg",".nmnmnnggk",".nmnnnmggg","..nmmmnggg",".gggggggg.","gggggggg.."],
'run':["....nn....","...nttn...","...tttk...","....tt....","..rrrr....",".t.rr.tt..","t..rr...t.","..bbbb....",".bb..bb...","kk....bk.."],
'cheetah':[".........o","o.......oo","o......ook","ooooooooo.",".okooko.o.",".ooooooo..",".okoooo...",".o.o.o.o..","o..o..o..o",".........."],
'falcon':["....ss....","...sssk...","...swwy...","..sswwss..",".ssswwsss.","ss.sww.sss","s..sws...s","...ss.....","...ss.....","....s....."],
'jet':["....ww....","....wc....","....ww....","...wwww...",".wwwwwwww.","wwwwwwwwww","....ww....","....ww....","..wwwwww..","....rr...."],
'sound':["..........",".cccccccc.","c........c","...cccc...","..c....c..",".....c....","....ccc...","....ccc...",".....c....",".........."],
'iss':["bb.b..b.bb","bb.b..b.bb","bbsbssbsbb","bb.b..b.bb","...swws...","...swws...","bb.b..b.bb","bbsbssbsbb","bb.b..b.bb","bb.b..b.bb"],
'probe':[".wwwwwwww.",".oooooooo.","...llll...","b..lssl..b","bb.lssl.bb",".bblllbbb.","..b.ll.b..","....ss....","....ss....","....ss...."],
'light':["....yy....","....yy....","...ywwy...","yyyywwyyyy",".yywwwwyy.","..ywwwwy..","..yywwyy..",".yyy..yyy.",".yy....yy.","y........y"]}
def bake(rows,s=2):
  a=np.zeros((10,10,4),np.uint8)
  for i,r in enumerate(rows):
    for j,ch in enumerate(r):
      if ch in PAL:q=PAL[ch];a[i,j]=(q[2],q[1],q[0],255)
  return np.kron(a,np.ones((s,s,1),np.uint8))
SPR={k:bake(v) for k,v in SP.items()}
R=[('snail','SNAIL',.33/120,0),('run','HUMAN',12.42,16.3),('cheetah','CHEETAH',98/3.6,18.3),('falcon','FALCON',389/3.6,21.8),('jet','JET',250.,24.0),('sound','SOUND',343.,24.7),('iss','ISS',7660.,32.4),('probe','PARKER',192222.,40.2),('light','LIGHT',299792458.,57.7)]
def WW(ct):return .3*10**(.1916*(max(1,ct)-1)) if ct<60 else .3*10**(.1916*59)
def fmt(d):return f'{d*100:.1f}cm' if d<1 else f'{d:.0f}m' if d<1000 else f'{d/1e3:.1f}km' if d<1e4 else f'{d/1e3:.0f}km' if d<1e6 else f'{d/1e6:.1f}Kkm'.replace('Kkm','k km') if d<1e9 else f'{d/1e9:.1f}M km'
def lab(m):return f'{m*100:g} cm' if m<1 else f'{m:g} m' if m<1000 else f'{m/1e3:,.0f} km' if m<1e9 else f'{m/1e9:,.0f} million km'
BASE=298;TOPY=140;LX=[15+i*30 for i in range(9)]
STARS=[(random.randrange(w),random.randrange(h),random.random()) for _ in range(120)]
G=[(0,(74,168,72)),(12,(74,168,72)),(17,(196,92,60)),(22,(196,92,60)),(25,(70,130,80)),(30,(56,110,190)),(33,(26,40,96)),(37,(8,8,24)),(60,(6,6,18))]
def gc(t):
  t=cl(t,0,60)
  for (a,p),(b,q) in zip(G,G[1:]):
    if a<=t<=b:k=(t-a)/(b-a);return [int((p[i]*(1-k)+q[i]*k)//8*8) for i in range(3)]
def blit(a,s,x,y):
  x,y=int(x),int(y);H1,W1=s.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(w,x+W1),min(h,y+H1)
  if x1<=x0 or y1<=y0:return
  q=s[y0-y:y1-y,x0-x:x1-x];m=q[...,3]>0;a[y0:y1,x0:x1][m]=q[m]
def frame(t):
  ct=t-T0;tt=int(t*12)/12;a=np.zeros((h,w,4),np.uint8);b=gc(ct);a[:]=(b[2],b[1],b[0],0);WI=WW(ct);span=BASE-TOPY
  # checker texture scrolling inward, lanes, stars
  if ct>31:
    for x,y,q in STARS:
      if q<ez((ct-31)/5):a[int((y+0)%h),x]=(255,255,255,0) if (q*97+tt*3)%5>1 else (150,150,170,0)
  s=C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_RGB24,w,h,w*4);c=C.Context(s);c.set_antialias(C.ANTIALIAS_NONE)
  for i in range(9):
    if i%2==0:c.set_source_rgba(1,1,1,.07);c.rectangle(i*30,0,30,h);c.fill()
  # distance rungs: powers of ten slide toward the start line as the camera zooms out
  p0=math.floor(math.log10(WI))-1
  for p in range(p0,p0+3):
    for m in(1,2,5):
      d=m*10.**p;y=BASE-d/WI*span
      if TOPY-20<y<BASE-9:
        al=cl((BASE-y)/40);c.set_source_rgba(1,1,1,.55*al);[c.rectangle(x,round(y),6,1) for x in range(0,w,12)];c.fill()
        if al>.35:pt(c,lab(d),w-4,y-3,9,(1,1,1),'r')
  # start line
  for x in range(0,w,6):
    for j in range(2):c.set_source_rgb(*((1,1,1) if (x//6+j)%2 else (.08,.08,.1)));c.rectangle(x,BASE+j*5,6,5);c.fill()
  s.flush();order=[]
  for i,(k,n,v,te) in enumerate(R):
    d=v*cl(ct,0,60);y=BASE-d/WI*span;x=LX[i]-10;bob=int(tt*8+i)%2 if 0<ct<60 or ct<0 else 0
    if y>=TOPY-22:
      if ct>0 and i and y<BASE-6:
        for q in range(6):
          yy=int(y+22+q*7+(tt*40)%7)
          if yy<BASE:a[yy:yy+3,x+9:x+11]=(255,255,255,0)
      if k=='light' and ct>50:a[max(0,int(y)+10):BASE,x+6:x+14]=(120,235,255,0)
      blit(a,SPR[k],x,y-20-bob)
    order.append((d,i,y))
  c=C.Context(s);c.set_antialias(C.ANTIALIAS_NONE)
  for d,i,y in order:
    k,n,v,te=R[i]
    if ct>.05 and y<TOPY-22 and ct<60:
      up=int(tt*6)%2;c.set_source_rgb(1,.86,.27);c.move_to(LX[i],TOPY-14-up);c.line_to(LX[i]+7,TOPY-4-up);c.line_to(LX[i]-7,TOPY-4-up);c.fill();pt(c,'?',LX[i],TOPY+9,10,(1,1,1))
  c.set_source_rgb(.05,.05,.1);c.rectangle(0,0,w,TOPY-32);c.fill();c.set_source_rgb(1,.86,.27);c.rectangle(0,TOPY-32,w,2);c.fill()
  if ct<0:
    pt(c,'THE 60 SECOND',135,76,26,(1,.86,.27));pt(c,'RACE',135,100,26,(1,1,1))
  elif ct<60:
    sec=int(ct);pt(c,f'0:{sec:02d}',135,86,40,(1,.35,.3) if ct>=50 else (1,1,1));pt(c,f'VIEW: {lab(float(f"{WI:.1g}"))}',135,101,10,(.6,.9,1))
  else:pt(c,'FINISH!',135,88,36,(1,.86,.27) if int(tt*4)%2 else (1,1,1))
  # name plates
  if ct<60.9:
    for i,(k,n,v,te) in enumerate(R):
      pt(c,n,min(max(LX[i],20),250),BASE+(21 if i%2==0 else 31),9,(1,.86,.27))
  a2=[(.4,4,'1ST: SNAIL ??'),(16.3,20,'HUMAN SPRINT 44.7 KM/H'),(20.4,23.9,'FALCON DIVE 389 KM/H'),(24.2,28.4,'JET 900 KM/H'),(29,33,'SNAIL: 8 CM'),(33.2,39,'ISS 27,600 KM/H'),(40.4,45.4,'PARKER 692,000 KM/H'),(57.6,60,'LIGHT!')]
  for p,q,tx in a2:
    if p<=ct<q and (ct-p>.5 or int(ct*12)%2):
      n=len(tx)*8+14;c.set_source_rgb(0,0,0);c.rectangle(135-n/2,166,n,22);c.fill();c.set_source_rgb(1,.86,.27);c.set_line_width(1);c.rectangle(135-n/2+1.5,167.5,n-3,19);c.stroke();pt(c,tx,135,181,12,(1,1,1),sh=0)
  if ct>=60.9:
    c.set_source_rgb(.05,.05,.12);c.rectangle(0,TOPY-30,w,228);c.fill();pt(c,'FINAL RESULTS',135,128,18,(.6,.9,1))
    rk=sorted(order,reverse=True);s.flush()
    for j,(d,i,y) in enumerate(rk):
      if ct<61.4+(j*.32 if j<2 else 3.2+j*.32 if j<8 else 8.2):continue
      yy=146+j*21;hl=(j==8);c.set_source_rgb(*((.16,.16,.28) if j%2 else (.10,.10,.2)));c.rectangle(14,yy-13,w-28,20);c.fill();s.flush();blit(a,SPR[R[i][0]],38,yy-14);c=C.Context(s);c.set_antialias(C.ANTIALIAS_NONE)
      col=(1,.86,.27) if j==0 or hl else (1,1,1);pt(c,str(j+1),26,yy+2,12,col);pt(c,R[i][1],66,yy+2,12,col,'l');pt(c,fmt(d),w-20,yy+2,12,col,'r')
  s.flush();big=cv2.resize(a,(W,H),interpolation=cv2.INTER_NEAREST)
  f=Fr(big);c=f.c
  if ct>71 and ct<77:
    for i in range(70):
      x=(i*157)%W;y=((i*233)%1500+(ct-71)*420)%1950;col=[(1,.35,.3),(1,.86,.27),(.4,.85,1),(.5,.95,.5)][i%4];c.set_source_rgb(*col);c.rectangle(x//8*8,y//8*8,16,16);c.fill()
  # scanlines
  caption(c,CH,ct,1410,(1,.86,.27));f.s.flush();f.a[::4]=(f.a[::4]*.86).astype(np.uint8);return f.a
run(N,frame,DUR)
