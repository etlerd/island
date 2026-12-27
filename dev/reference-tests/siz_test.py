import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS+['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ocean.html?h=14&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.mouse.click(200,400);await pg.wait_for_timeout(300)
    await pg.evaluate('__grillView()');await pg.wait_for_function('__LID.a<-1.6',timeout=90000)
    print('grill open',await pg.evaluate('[!!__siz(),__LID.a]'))
    await pg.evaluate('__steal()');await pg.wait_for_function('__GULLS.some(g=>g.state==="steal"&&g.st&&g.st.got)',timeout=90000)
    thief=await pg.evaluate('__GULLS.findIndex(g=>g.state==="steal")');print('thief',thief)
    # tap the thief on screen, as Dave did
    xy=await pg.evaluate('(()=>{const g=__GULLS.find(g=>g.state==="steal");const v=g.g.position.clone().project(__cam);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight,v.z]})()');print(xy)
    await pg.mouse.click(xy[0],xy[1]);
    for k in range(5):
      await pg.wait_for_timeout(2000);print(await pg.evaluate('[__BIRD().on,!!__siz(),__siz()?+__siz().g.gain.value.toFixed(3):null,+__LID.a.toFixed(2),+__LID.t.toFixed(2),document.body.className]'))
    print(errs);await b.close()
asyncio.run(main())
