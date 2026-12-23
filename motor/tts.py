import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
from lines import L
k=Kokoro('../k.onnx','../v.bin'); out={}
for n,v in (('light','am_michael'),('ocean','bm_george')):
  d=L[n];sr=24000;tot=np.zeros(int((d['T0']+d['end']+1)*sr),np.float32);r=[]
  for i,(t,s) in enumerate(d['lines']):
    a,_=k.create(s,voice=v,speed=1.08 if n=='light' else 1.05,lang='en-us' if n=='light' else 'en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    p=int((d['T0']+t)*sr);tot[p:p+len(a)]+=a
    nx=d['lines'][i+1][0] if i+1<len(d['lines']) else d['end']
    e=t+len(a)/sr;print(n,t,round(e,2),'OVERLAP' if e>nx else '',s[:40]);r.append((t,e,s))
  sf.write(n+'_vo.wav',tot,sr);out[n]=r
json.dump(out,open('timing.json','w'))
