import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS+['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('response',lambda r:r.status>=400 and errs.append(r.url))
    await pg.goto('http://localhost:8765/ocean.html?h=15&l=0');await pg.wait_for_timeout(7000);await pg.mouse.click(200,400);await pg.wait_for_timeout(800)
    await pg.evaluate('''(()=>{__ctl.autoRotate=false;__ctl.minDistance=.2;__ctl.target.set(-2.95,3.6,2.88);__cam.position.set(-1.6,4.6,5.2);__ctl.update()})()''')
    await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/a.png');ims=[Image.open('/tmp/a.png')];ims[0].load()
    st=[]
    await pg.evaluate('window.__lidplayed=[];');await pg.evaluate('__grillView()')
    for k in range(5):
      await pg.wait_for_timeout(700);st.append(await pg.evaluate('[+__LID.a.toFixed(2),!!__siz(),__siz()?+__siz().g.gain.value.toFixed(2):0]'))
    await pg.screenshot(path='/tmp/b.png');im=Image.open('/tmp/b.png');im.load();ims.append(im)
    await pg.click('#grillUI button')
    for k in range(4):
      await pg.wait_for_timeout(500);st.append(await pg.evaluate('[+__LID.a.toFixed(2),!!__siz()]'))
    await pg.evaluate('''(()=>{__ctl.target.set(-2.95,3.6,2.88);__cam.position.set(-1.6,4.6,5.2);__ctl.update()})()''');await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/c.png');im=Image.open('/tmp/c.png');im.load();ims.append(im)
    await pg.wait_for_timeout(6000);st.append(await pg.evaluate('[+__LID.a.toFixed(3),!!__siz(),__lidplayed]'));print(st,errs)
    W=Image.new('RGB',(1170,844));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];W.save('/home/claude/lid.png');await b.close()
asyncio.run(main())
