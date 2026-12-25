import cairocffi as C,numpy as np,cv2,json,math,random,subprocess,sys
W,H,FPS=1080,1920,30
TM=json.load(open('timing.json'))
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ez(x):x=cl(x);return x*x*(3-2*x)
def win(t,a,b,f=.35):return ez((t-a)/f)*ez((b-t)/f)
class Fr:
  def __init__(s,bg):
    s.a=np.ascontiguousarray(bg.copy());s.s=C.ImageSurface.create_for_data(memoryview(s.a).cast("B"),C.FORMAT_RGB24,W,H,W*4);s.c=C.Context(s.s)
def text(c,s,x,y,size,col=(1,1,1),a=1,bold=True,al='c',fam='Poppins',stroke=0):
  c.select_font_face(fam,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(size)
  xb,yb,w,h,xa,ya=c.text_extents(s)
  px=x-xa/2 if al=='c' else x-xa if al=='r' else x
  if stroke:
    c.move_to(px,y);c.text_path(s);c.set_source_rgba(0,0,0,a*.85);c.set_line_width(stroke);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
  c.move_to(px,y);c.set_source_rgba(*col,a);c.show_text(s);c.new_path();return xa
def mono(c,s,x,y,size,col,a=1,stroke=0):
  # fixed-width digits so counters do not jitter
  c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
  dw=max(c.text_extents(d)[4] for d in '0123456789');ws=[dw if ch.isdigit() else c.text_extents(ch)[4] for ch in s];p=x-sum(ws)/2
  for ch,w in zip(s,ws):text(c,ch,p+w/2,y,size,col,a,stroke=stroke);p+=w
def rr(c,x,y,w,h,r):
  c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def circ(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,r,0,7);c.set_source_rgba(*col,a);c.fill()
def rad(c,x,y,r,stops):
  g=C.RadialGradient(x,y,0,x,y,r)
  for o,q in stops:g.add_color_stop_rgba(o,*q)
  c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def pill(c,s,x,y,size,col,a):
  if a<=0:return
  c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)[4]
  rr(c,x-w/2-26,y-size*.95,w+52,size*1.45,size*.5);c.set_source_rgba(0,0,0,.62*a);c.fill();text(c,s,x,y+size*.13,size,col,a)
def chunks(name):
  out=[]
  for t0,t1,s in TM[name]:
    ws=s.split();g=[];cur=[]
    for w in ws:
      cur.append(w)
      if len(' '.join(cur))>=17 or w[-1] in '.?!,':g.append(' '.join(cur));cur=[]
    if cur:g.append(' '.join(cur))
    wt=[len(x)+(5 if x[-1] in '.?!' else 3 if x[-1]==',' else 1) for x in g];p=t0
    for x,w in zip(g,wt):d=(t1-t0)*w/sum(wt);out.append((p,p+d,x));p+=d
  return out
def caption(c,ch,t,y,accent,fam='Poppins',col=(1,1,1),st=(0,0,0),size=74):
  for a,b,s in ch:
    if a<=t<b+.06:
      sz=size*(.92+.08*ez((t-a)/.12))
      c.select_font_face(fam,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
      if w>900:sz*=900/w
      c.set_font_size(sz);w=c.text_extents(s)[4];x=W/2-w/2;c.move_to(x,y);c.text_path(s);c.set_source_rgba(*st,.92);c.set_line_width(17);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
      c.move_to(x,y);c.set_source_rgb(*(accent if any(q.isdigit() for q in s) else col));c.show_text(s);c.new_path();return
def run(name,frame,dur):
  if sys.argv[1]=='still':
    for t in map(float,sys.argv[2:]):cv2.imwrite(f'st_{name}_{t:g}.png',frame(t)[:,:,:3])
    ims=[cv2.resize(cv2.imread(f'st_{name}_{t}.png'),(360,640),interpolation=cv2.INTER_AREA) for t in [f'{float(x):g}' for x in sys.argv[2:]]]
    while len(ims)%5:ims.append(ims[0]*0)
    cv2.imwrite(f'sheet_{name}.jpg',np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]));return
  k,n=int(sys.argv[2]),int(sys.argv[3]);N=int(dur*FPS);cv2.setNumThreads(1)
  p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',f'{name}_{k}.tmp.mp4'],stdin=subprocess.PIPE)
  for i in range(N*k//n,N*(k+1)//n):p.stdin.write(frame(i/FPS).tobytes())
  p.stdin.close();assert p.wait()==0;import os;os.replace(f'{name}_{k}.tmp.mp4',f'{name}_{k}.mp4')
