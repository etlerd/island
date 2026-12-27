import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    for target in ["tower","chest"]:
      pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('http://localhost:8765/ocean.html?h=14&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
      await pg.evaluate('__birdView(__GULLS[1])');await pg.wait_for_function('__BIRD().on',timeout=30000);await pg.wait_for_timeout(800)
      # freeze the bird and turn the view toward the target so its spot is on screen, then tap it
      xy=await pg.evaluate('''(id=>{const h=__HOT.find(h=>h.id===id),bb=new __cam.position.constructor();h.hit.getWorldPosition(bb);const g=__BIRD().b;g.state='fly';
        g.g.position.copy(bb).add(new bb.constructor(3,2,3));g.vel.copy(bb).sub(g.g.position).normalize().multiplyScalar(.01);g.yaw=Math.atan2(-g.vel.z,g.vel.x);return 0})''',target)
      await pg.wait_for_timeout(600)
      xy=await pg.evaluate('''(id=>{const h=__HOT.find(h=>h.id===id),v=new __cam.position.constructor();h.hit.getWorldPosition(v);v.project(__cam);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight,v.z]})''',target)
      await pg.mouse.click(xy[0],xy[1]);await pg.wait_for_timeout(4000)
      r=await pg.evaluate('[__BIRD().on,document.body.className,__RIDE?__RIDE.on:null,__STAR.on,document.getElementById("card").className+"|"+document.getElementById("cardT").textContent]')
      print(target,[round(v) for v in xy[:2]],r,errs[:3]);await pg.close()
    await b.close()
asyncio.run(main())
