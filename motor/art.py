import sys;sys.argv=['x','none']
import common;common.run=lambda *a:None
import light as L
from common import *
def big(w,h):
  a=np.zeros((h,w,4),np.uint8);s=C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_RGB24,w,h,w*4);return a,s,C.Context(s)
def dial(c,x,y,r,lw):
  for i in range(60):
    an=-math.pi/2+i*math.pi/30;q=i<48;c.new_path();c.set_source_rgba(*((1,.83,.3) if q else (1,1,1)),1 if q else .28);c.set_line_width(lw);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x+r*math.cos(an),y+r*math.sin(an));k=r*(1.17 if i%5==0 else 1.1);c.line_to(x+k*math.cos(an),y+k*math.sin(an));c.stroke()
def sunon(a,x,y,r):
  S=cv2.resize(L.SUN,(2*r,2*r),interpolation=cv2.INTER_AREA);h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];d=np.hypot(xx-x,yy-y);g=np.clip(1-(d-r)/(r*.95),0,1)**3
  b=a.astype(np.float32);b[...,2]+=225*g;b[...,1]+=105*g;b[...,0]+=22*g;a[:]=np.clip(b,0,255)
  o=a[y-r:y+r,x-r:x+r];o[:]=np.clip(o*(1-S[...,3:]/255.)+S,0,255)
a,s,c=big(800,800);a[...,0]=22;a[...,1]=8;a[...,2]=10;sunon(a,400,400,232);dial(c,400,400,300,13)
text(c,'60',400,488,250,(1,1,1),1,stroke=30);s.flush();cv2.imwrite('avatar.png',a[...,:3])
w,h=2048,1152;a,s,c=big(w,h);a[...,0]=20;a[...,1]=8;a[...,2]=10
random.seed(3)
for _ in range(520):cv2.circle(a,(random.randrange(w),random.randrange(h)),random.choice([1,1,2]),(200,190,180) if random.random()<.3 else (100,90,85),-1,cv2.LINE_AA)
sunon(a,590,576,92);dial(c,590,576,116,5)
text(c,'60',590,610,96,(1,1,1),1,stroke=15);text(c,'SIXTY SECONDS OUT',760,572,68,(1,1,1),1,al='l',stroke=8);text(c,'How far? How deep? How big? One minute at a time.',762,628,33,(1,.83,.3),1,bold=False,al='l',stroke=5)
for x,n in((1640,'Moon'),):pass
s.flush();cv2.imwrite('banner.jpg',a[...,:3],[1,93])
