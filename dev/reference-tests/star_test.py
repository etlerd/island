import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS+['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.add_init_script('''window.__starts=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(w,off,len){__starts.push([Math.round(performance.now()),this.buffer?+this.buffer.duration.toFixed(2):0,off,len]);return o.apply(this,arguments)}''')
    await pg.goto('http://localhost:8765/ocean.html?h=14&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.mouse.click(200,400);await pg.wait_for_timeout(300)
    # tap the chest for real: aim the camera at it, then click its screen position
    await pg.evaluate('''(()=>{__ctl.autoRotate=false;const V=__cam.position.constructor,T=__chest.localToWorld(new V(0,.25,0));__ctl.target.copy(T);__cam.position.copy(T).add(new V(3,2.5,3.5));__ctl.update()})()''');await pg.wait_for_timeout(1500)
    xy=await pg.evaluate('''(()=>{const v=__chest.localToWorld(new __cam.position.constructor(0,.25,0)).project(__cam);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()''')
    await pg.mouse.click(xy[0],xy[1]);ims=[];info=[]
    async def shot(cond,label):
      await pg.wait_for_function(cond,timeout=120000);await pg.screenshot(path='/tmp/s.png');im=Image.open('/tmp/s.png');im.load();ims.append(im)
      info.append((label,await pg.evaluate('[__STAR.ph,+__STAR.t.toFixed(2),__STAR.vis,!!__STAR.b,__STAR.cur?1:0,+__STAR.lvl.toFixed(2)]')))
    await shot('__STAR.ph=="dive"&&__STAR.t>.6','dive')
    await shot('__STAR.ph=="in"&&__STAR.t>1.2','tunnel')
    await shot('__STAR.ph=="in"&&__STAR.t>2.3','flash')
    await shot('__STAR.ph=="here"&&__STAR.t>1.5','here')
    await shot('__STAR.ph=="here"&&__STAR.t>5','here2')
    await pg.click('#starUI button')
    await shot('__STAR.ph=="out"&&__STAR.t>.6','out')
    await shot('!__STAR.on','back')
    for i in info:print(i)
    print([(s[1],s[2],s[3]) for s in await pg.evaluate('__starts')])
    print(errs[:6])
    W=Image.new('RGB',(390*len(ims),844));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];W.resize((390*len(ims)*3//4,633)).save('/home/claude/star.png');await b.close()
asyncio.run(main())
