import asyncio,json
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    ctx=await b.new_context(viewport={'width':390,'height':844});pg=await ctx.new_page();errs=[];beacons=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));
    async def cap(route):
      beacons.append(route.request.post_data_buffer);await route.fulfill(status=204)
    await ctx.route('**/v',cap)
    await pg.goto('http://localhost:8765/ocean.html?h=15&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.evaluate("window.UI.open('lounge')");await pg.wait_for_timeout(500);await pg.evaluate("window.UI.close()")
    await pg.click('#bA');await pg.wait_for_timeout(300)
    await pg.evaluate('__grillView()');await pg.wait_for_timeout(5000);await pg.wait_for_function('__LID.a<-1.55',timeout=30000);await pg.evaluate('__steal()');await pg.wait_for_timeout(500);await pg.click('#grillUI button')
    await pg.wait_for_timeout(4000);await pg.evaluate('__startRide()');await pg.wait_for_timeout(3000);await pg.keyboard.press('Escape');await pg.wait_for_timeout(1500)
    print(json.dumps(await pg.evaluate('track.peek()')))
    # leaving: hide the page
    await pg.evaluate("Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'))");await pg.wait_for_timeout(800)
    print('beacons',len(beacons),[x.decode()[:400] if x else None for x in beacons],errs);await b.close()
asyncio.run(main())
