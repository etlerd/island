import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    ims=[]
    for h,l in [(14,0),(21.5,1)]:
      pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(f'http://localhost:8765/ocean.html?h={h}&l={l}');await pg.wait_for_timeout(8000)
      for cam in ['[2.2,1.4,2.6]','[-1.2,1.0,-1.8]']:
        await pg.evaluate('''(c=>{__ctl.autoRotate=false;const T=__chest.localToWorld(new __cam.position.constructor(0,.25,0));__ctl.target.copy(T);__cam.position.copy(T).add(new __cam.position.constructor(...c));__ctl.minDistance=.3;__ctl.update()})('''+cam+')')
        await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/c.png');im=Image.open('/tmp/c.png');im.load();ims.append(im)
      print(h,errs[:5]);await pg.close()
    W=Image.new('RGB',(390*4,844));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];W.resize((1170,633)).save('/home/claude/chest.png');await b.close()
asyncio.run(main())
