import numpy as np,soundfile as sf,json,os,sys
from kokoro_onnx import Kokoro
from lines import L
k=Kokoro('../k.onnx','../v.bin');out=json.load(open('timing.json')) if os.path.exists('timing.json') else {}
for n in (sys.argv[1:] or L):
  d=L[n];v=d['voice'];sr=24000;tot=np.zeros(int((d['T0']+d['end']+3)*sr),np.float32);r=[]
  for i,(t,s) in enumerate(d['lines']):
    a,_=k.create(s,voice=v,speed=d.get('speed',1.08),lang='en-gb' if v[0]=='b' else 'en-us')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    p=int((d['T0']+t)*sr);tot[p:p+len(a)]+=a
    nx=d['lines'][i+1][0] if i+1<len(d['lines']) else d['end'];e=t+len(a)/sr
    if e>nx-.05 or i==len(d['lines'])-1:print(n,t,round(e,2),'next',nx,s[:50])
    r.append((t,e,s))
  sf.write(n+'_vo.wav',tot,sr);out[n]=r
json.dump(out,open('timing.json','w'))
