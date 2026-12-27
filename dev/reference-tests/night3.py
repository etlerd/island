import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image, ImageEnhance
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':390,'height':700});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ims=[]
    async def shot():
      await pg.wait_for_timeout(2200);await pg.screenshot(path='/tmp/x.png');im=Image.open('/tmp/x.png');im.load();ims.append(im)
    for h in [1.9,17.5]:
      await pg.goto(f'http://localhost:8765/ocean.html?h={h}&l={1 if h<6 else 0}');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
      await pg.evaluate('(()=>{__ctl.autoRotate=false;__ctl.maxDistance=500;__ctl.target.set(0,0,0);__cam.position.set(60,45,60);__ctl.update()})()');await shot()
      await pg.evaluate('''(()=>{const G=__GULLS,b=G[0];G.forEach(g=>{if(g.perch)g.perch.taken=null;g.perch=null;g.state='fly';g.until=1e9;g.g.position.set(0,40,0)});
        b.state='fly';b.until=1e9;b.g.position.set(0,9,30);b.vel.set(0,0,2.5);b.wp={x:0,y:9,z:400,distanceTo:()=>999};b.spd=.5;__birdView(b)})()''');await pg.wait_for_timeout(2500);await shot()
      await pg.click('#birdUI button');await pg.wait_for_timeout(1500)
    print(errs)
    W=Image.new('RGB',(390*len(ims),700));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];ImageEnhance.Brightness(W).enhance(2.2).save('/home/claude/night3.png');await b.close()
asyncio.run(main())
