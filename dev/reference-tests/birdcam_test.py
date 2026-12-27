import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ocean.html?h=16&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    # put a gull in view and tap it for real
    await pg.evaluate('''(()=>{__ctl.autoRotate=false;__ctl.target.set(0,4,0);__cam.position.set(30,25,30);__ctl.update();const b=__GULLS[0];b.state='fly';b.until=1e9;b.g.position.set(14,11,8);b.vel.set(-3,0,-1)})()''');await pg.wait_for_timeout(400)
    xy=await pg.evaluate('''(()=>{const v=__GULLS[0].g.position.clone().project(__cam);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()''')
    await pg.mouse.click(xy[0]+10,xy[1]+8);ims=[]
    for k in range(3):
      await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/b.png');im=Image.open('/tmp/b.png');im.load();ims.append(im)
    st=await pg.evaluate('[__BIRD().on,__BIRD().b&&__BIRD().b.state]')
    # a perched bird's view
    await pg.evaluate('''(()=>{const G=__GULLS,b=G[1],q=__PERCH.find(q=>q.kind==='chimney');if(b.perch)b.perch.taken=null;b.perch=q;q.taken=b;b.state='perched';b.t=0;b.until=1e9;b.vel.set(0,0,0);__birdView(b)})()''')
    await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/b.png');im=Image.open('/tmp/b.png');im.load();ims.append(im)
    await pg.click('#birdUI button');await pg.wait_for_timeout(2000)
    print(st,await pg.evaluate('[__BIRD().on,document.body.className,__ctl.enabled]'),errs)
    W=Image.new('RGB',(1560,844));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];W.resize((1170,633)).save('/home/claude/birdcam.png');await b.close()
asyncio.run(main())
