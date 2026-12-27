import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS+['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script('''window.__starts=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(w,off,len){__starts.push([Math.round(performance.now()),+this.buffer.duration.toFixed(2),off,len]);return o.apply(this,arguments)}''')
    await pg.goto('http://localhost:8765/ocean.html?h=16&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.mouse.click(200,400);await pg.wait_for_timeout(500)
    t0=await pg.evaluate('''(()=>{__starts.length=0;const b=__GULLS[0];b.state='fly';b.until=1e9;b.nextCall=1;__birdView(b);return performance.now()})()''')
    log=[]
    for k in range(10):
      await pg.wait_for_timeout(2000)
      log.append(await pg.evaluate('(()=>{const w=__wind(),b=__BIRD().b;return [Math.round(performance.now()), b&&b.state, b&&+b.vel.length().toFixed(2), w?+w.g.gain.value.toFixed(3):null]})()'))
    # perch it
    await pg.evaluate('''(()=>{const b=__BIRD().b,q=__PERCH.find(q=>q.kind==='chimney'&&!q.taken);q.taken=b;b.perch=q;b.state='perched';b.t=0;b.until=1e9;b.vel.set(0,0,0)})()''')
    for k in range(3):
      await pg.wait_for_timeout(2000);log.append(await pg.evaluate('(()=>{const w=__wind(),b=__BIRD().b;return [Math.round(performance.now()), b&&b.state, 0, w?+w.g.gain.value.toFixed(3):null]})()'))
    await pg.click('#birdUI button');await pg.wait_for_timeout(5000)
    log.append(await pg.evaluate('[Math.round(performance.now()),"exited",0,__wind()?__wind().g.gain.value:null]'))
    for l in log:print(round((l[0]-t0)/1000,1),l[1:])
    st=await pg.evaluate('__starts');print([(round((s[0]-t0)/1000,1),s[1]) for s in st if 6.5<s[1]<7.5 ])
    print(errs);await b.close()
asyncio.run(main())
