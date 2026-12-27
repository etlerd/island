import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':390,'height':844});await pg.goto('http://localhost:8765/ocean.html?h=14');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.evaluate('__birdView(__GULLS[0])');await pg.wait_for_timeout(3000)
    # compare: the gull's own up vector (its wings' tilt) against the camera's up, both measured sideways across the view
    for k in range(6):
      r=await pg.evaluate('''(()=>{const b=__BIRD().b,V=__cam.position.constructor,up=new V(0,1,0).applyQuaternion(b.g.quaternion),f=new V(1,0,0).applyQuaternion(b.g.quaternion),side=new V().crossVectors(f,new V(0,1,0)).normalize();
        return [+b.roll.toFixed(3),+up.dot(side).toFixed(3),+__cam.up.dot(side).toFixed(3)]})()''');print(r);await pg.wait_for_timeout(1500)
    await b.close()
asyncio.run(main())
