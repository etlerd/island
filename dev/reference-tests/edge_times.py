import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':560,'height':360});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ims=[]
    for h in [11,17.5,19.2,21]:
      await pg.goto(f'http://localhost:8765/ocean.html?h={h}&l={1 if h>18 else 0}');await pg.wait_for_timeout(7000)
      await pg.evaluate('(()=>{__ctl.autoRotate=false;__ctl.maxDistance=500;__ctl.target.set(0,0,0);__cam.position.set(60,45,60);__ctl.update()})()')
      await pg.wait_for_timeout(2000);await pg.screenshot(path='/tmp/e.png');im=Image.open('/tmp/e.png');im.load();ims.append(im)
    # from the boat at the edge, at night
    await pg.evaluate('__startRide()');await pg.wait_for_timeout(4000);await pg.evaluate('__RIDE.x=80;__RIDE.z=0;__RIDE.h=0');await pg.wait_for_timeout(2500)
    await pg.screenshot(path='/tmp/e.png');im=Image.open('/tmp/e.png');im.load();ims.append(im);await pg.evaluate('__RIDE.look.yaw=3.14');await pg.wait_for_timeout(2000);await pg.screenshot(path='/tmp/e.png');im=Image.open('/tmp/e.png');im.load();ims.append(im)
    print(errs);W=Image.new('RGB',(1680,720));[W.paste(im,((i%3)*560,(i//3)*360)) for i,im in enumerate(ims)];W.save('/home/claude/edge_times.png');await b.close()
asyncio.run(main())
