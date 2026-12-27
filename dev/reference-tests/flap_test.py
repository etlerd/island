import asyncio
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS+['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script('''window.__starts=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(w,off,len){if(this.buffer&&Math.abs(this.buffer.duration-9.44)<.05)__starts.push([performance.now(),off,len]);return o.apply(this,arguments)};
      const st=AudioBufferSourceNode.prototype.stop;AudioBufferSourceNode.prototype.stop=function(w){if(this.buffer&&Math.abs(this.buffer.duration-9.44)<.05)__starts.push([performance.now(),'stop']);return st.apply(this,arguments)}''')
    await pg.goto('http://localhost:8765/ocean.html?h=16&l=0');await pg.wait_for_timeout(7000);await pg.wait_for_function('__GULLS.length==4',timeout=60000)
    await pg.mouse.click(200,400);await pg.wait_for_timeout(500)
    # ride gull 0, send it to land on the dock perch from 10 units out
    res=await pg.evaluate('''(async()=>{const b=__GULLS[0],q=__PERCH.find(q=>q.kind==='dock'&&!q.taken);if(b.perch)b.perch.taken=null;
      const P=__perchPos(q);b.g.position.set(P.x+2.5,P.y+1.5,P.z+1);b.vel.set(-1.5,0,-.6);b.perch=q;q.taken=b;b.state='approach';b.t=0;b.flapped=false;__birdView(b);
      const t0=performance.now(),log=[];while(performance.now()-t0<25000){await new Promise(r=>setTimeout(r,100));log.push([Math.round(performance.now()-t0),b.state,+b.g.position.distanceTo(__perchPos(q)).toFixed(2),+b.vel.length().toFixed(2)]);if(b.state==='perched'&&log.filter(l=>l[1]==='perched').length>10)break}
      return {log:log.filter((l,i)=>i%3==0||l[1]==='perched').slice(0,60),t0}})()''')
    st=await pg.evaluate('__starts');print([ (round(s[0]-res['t0']),)+tuple(s[1:]) for s in st])
    print(res['log']);print(errs);await b.close()
asyncio.run(main())
