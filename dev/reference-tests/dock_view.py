import asyncio,sys
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ocean.html?h=15&l=0');await pg.wait_for_timeout(8000);ims=[]
    # views given as [radius along the dock, sideways, height] for the eye and the target, in the dock's own frame
    for e,t in [([1.0,1.6,.4],[4.5,0,-.8]),([4.0,-2.2,-.9],[4.5,0,-1.2]),([3.0,.0,.3],[3.6,0,-.62]),([7.5,2,-.6],[6.5,0,-1.4])]:
      await pg.evaluate('''(([e,t])=>{__ctl.autoRotate=false;const th=Math.atan2(-2.95,.38);const V=__cam.position.constructor;''' 
        '''const thD=window.__thD,R0=window.__R0,U=new V(Math.cos(thD),0,Math.sin(thD)),T=new V(-Math.sin(thD),0,Math.cos(thD)),f=a=>U.clone().multiplyScalar(R0+a[0]).addScaledVector(T,a[1]).setY(a[2]);'''
        '''__ctl.minDistance=.1;__ctl.target.copy(f(t));__cam.position.copy(f(e));__ctl.update()})''',[e,t])
      await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/d.png');im=Image.open('/tmp/d.png');im.load();ims.append(im)
    print(errs[:4]);W=Image.new('RGB',(390*len(ims),844));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];W.save('/home/claude/dock.png');await b.close()
asyncio.run(main())
