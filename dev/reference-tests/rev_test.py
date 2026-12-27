import asyncio,base64
from playwright.async_api import async_playwright
from scr_test import ARGS
JS=r'''async(wetG)=>{const r=await fetch('star.mp3').then(r=>r.arrayBuffer());const tmp=new OfflineAudioContext(1,44100,44100);const buf=await tmp.decodeAudioData(r);
 const len=11.09+4.5,sr=44100,out={};
 for(const mode of ['dry','wet','mix']){const actx=new OfflineAudioContext(2,len*sr|0,sr);const src=actx.createBufferSource();src.buffer=buf;
  const g=actx.createGain();g.gain.value=.95;src.connect(g);if(mode!=='wet')g.connect(actx.destination);
  const T=4,pre=.035,n=sr*(T+pre)|0,ir=actx.createBuffer(2,n,sr);
  for(let ch=0;ch<2;ch++){const d=ir.getChannelData(ch);let lp=0;for(let i=sr*pre|0;i<n;i++){const t=i/sr-pre,k=Math.exp(-t*1.75),a=.5-.42*Math.min(1,t/T);lp+=((Math.random()*2-1)-lp)*a;d[i]=lp*k}}
  const cv=actx.createConvolver(),hp=actx.createBiquadFilter(),wet=actx.createGain();cv.buffer=ir;hp.type='highpass';hp.frequency.value=180;wet.gain.value=wetG;
  if(mode!=='dry'){g.connect(hp);hp.connect(cv);cv.connect(wet);wet.connect(actx.destination)}
  src.start(0,0,11.09);const res=await actx.startRendering();const L=res.getChannelData(0),R=res.getChannelData(1);let q=0,pk=0;for(let i=0;i<L.length;i++){q+=L[i]*L[i];pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]))}
  out[mode]={rms:20*Math.log10(Math.sqrt(q/L.length)),pk:20*Math.log10(pk)};
  if(mode==='mix'){const i16=new Int16Array(L.length*2);for(let i=0;i<L.length;i++){i16[2*i]=Math.max(-1,Math.min(1,L[i]))*32767;i16[2*i+1]=Math.max(-1,Math.min(1,R[i]))*32767}
   let b='';const u8=new Uint8Array(i16.buffer);for(let i=0;i<u8.length;i+=32768)b+=String.fromCharCode.apply(null,u8.subarray(i,i+32768));out.pcm=btoa(b)}}
 return out}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page();await pg.goto('http://localhost:8765/ocean.html?h=14');
    r=await pg.evaluate(JS,.42);open('/tmp/mix.pcm','wb').write(base64.b64decode(r.pop('pcm')));print(r);await b.close()
asyncio.run(main())
