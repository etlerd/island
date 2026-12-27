import asyncio
from playwright.async_api import async_playwright
ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def shot(b,name,q,vp,js=None,wait=9000,after=0):
  pg=await b.new_page(viewport=vp);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and '404' not in m.text and errs.append(m.text[:300]))
  await pg.goto('http://localhost:8765/site.html?'+q);await pg.wait_for_timeout(wait)
  if js:await pg.evaluate(js);await pg.wait_for_timeout(after)
  await pg.screenshot(path=f'/home/claude/s_{name}.png');print(name,errs);await pg.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    D={'width':900,'height':560}
    close="__cam.position.set(-0.4,5.6,0.6);__ctl.target.set(-0.15,4.0,6.1);__ctl.update()"
    await shot(b,'day','h=17&l=0',D)
    await shot(b,'night','h=21&l=1',D,wait=11000)
    await shot(b,'close','h=21&l=1',D,close,wait=9000,after=4000)
    await shot(b,'closeday','h=15&l=0',D,close,wait=9000,after=4000)
    await b.close()
if __name__=="__main__":asyncio.run(main())
