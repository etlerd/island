import asyncio,json
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    out={}
    for name,w,h in [('wide',1200,500),('tall',630,700)]:
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('http://localhost:8765/ocean.html?h=17.5&l=1');await pg.wait_for_timeout(8000)
      await pg.evaluate('__lvl(3)');await pg.wait_for_timeout(6000)
      await pg.add_style_tag(content='*{visibility:hidden!important} canvas{visibility:visible!important}')
      await pg.wait_for_timeout(800)
      await pg.screenshot(path=f'/home/claude/poster-{name}.png',timeout=280000)
      out[name]=await pg.evaluate('''(()=>{const r={};const ids=['fire','lounge','screen','bench','shed','tower'];const H=window.__HOT||[];return null})()''')
      print(name,errs,await pg.evaluate('[__cam.position.toArray().map(v=>+v.toFixed(2)),__ctl.target.toArray().map(v=>+v.toFixed(2))]'))
      await pg.close()
    await b.close()
asyncio.run(main())
