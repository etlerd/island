import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ocean.html?h=15&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.evaluate('__grillView()');await pg.wait_for_timeout(6000);await pg.screenshot(path='/tmp/s0.png')
    # tap a hot dog through the real pick path: project a dog to screen and click there
    xy=await pg.evaluate('''(()=>{const d=__grill().userData.dogs.children[1],v=d.getWorldPosition(d.position.clone()).project(__cam);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()''')
    await pg.mouse.click(xy[0],xy[1]);ims=[Image.open('/tmp/s0.png')]
    # step the clock by hand: stop the frame loop's own gull update cost isn't an issue; take frames as it plays
    for k in range(7):
      await pg.wait_for_timeout(350);await pg.screenshot(path='/tmp/s.png');im=Image.open('/tmp/s.png');im.load();ims.append(im)
    st=await pg.evaluate('__GULLS.map(g=>g.state)');print(st,errs)
    W=Image.new('RGB',(390*4,844*2));[W.paste(im,((i%4)*390,(i//4)*844)) for i,im in enumerate(ims)];W.resize((780,844)).save('/home/claude/steal.png');await b.close()
asyncio.run(main())
