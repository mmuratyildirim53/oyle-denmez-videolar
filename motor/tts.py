import numpy as np,soundfile as sf,json,sys
# usage: python3 tts.py [name ...]
from kokoro_onnx import Kokoro
from lines import L
k=Kokoro('../k.onnx','../v.bin'); out={}
for n,v in (('light','am_michael'),('ocean','bm_george'),('drive','am_puck'),('minute','af_heart')):
  if sys.argv[1:] and n not in sys.argv[1:]:continue
  d=L[n];sr=24000;tot=np.zeros(int((d['T0']+d['end']+1)*sr),np.float32);r=[]
  for i,(t,s) in enumerate(d['lines']):
    a,_=k.create(s,voice=v,speed=1.05 if n=='ocean' else 1.08,lang='en-gb' if n=='ocean' else 'en-us')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    p=int((d['T0']+t)*sr);tot[p:p+len(a)]+=a
    nx=d['lines'][i+1][0] if i+1<len(d['lines']) else d['end']
    e=t+len(a)/sr;print(n,t,round(e,2),'OVERLAP' if e>nx else '',s[:40]);r.append((t,e,s))
  sf.write(n+'_vo.wav',tot,sr);out[n]=r
json.dump(out,open('timing.json','w'))
