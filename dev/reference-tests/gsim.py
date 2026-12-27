import asyncio,json
from playwright.async_api import async_playwright
from scr_test import ARGS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
    pg=await b.new_page(viewport={'width':400,'height':300});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ocean.html?h=11&l=0');await pg.wait_for_timeout(8000)
    r=await pg.evaluate('''()=>{const G=__GULLS,SK=[5.39,5.74,10.13,11.65,12.32,12.14,12.02,8.84,5.45,3.73,5.98,5.71,6.43,7.32,7.17,7.14,6.91,6.03,3.58,-0.42,-0.41,-9,-9,-9,-9,-9,5.36,5.36,.12,.12,-9],log={stuckK:{},insideK:{},inside:0,insideApp:0,lands:{},minClear:99,nan:0,states:{},maxR:0,maxY:-9,minY:99,stuck:0,maxSpd:0,landTimes:[]};let t=1000;const prev=G.map(b=>b.state);
     for(let i=0;i<36000;i++){t+=.05;__gUpd(.05,t);G.forEach((b,k)=>{const p=b.g.position;if(!isFinite(p.x+p.y+p.z))log.nan++;
       const r=Math.hypot(p.x,p.z);log.maxR=Math.max(log.maxR,r);log.maxY=Math.max(log.maxY,p.y);log.minY=Math.min(log.minY,p.y);log.maxSpd=Math.max(log.maxSpd,b.vel.length());
       const sk=r<30?SK[Math.round(r)]:-9;if(p.y<sk-.3){if(b.state==='fly'||b.state==='takeoff')log.inside++;else if(b.state==='approach'&&p.distanceTo(b.perch.p)>2){log.insideApp++;log.insideK[b.perch.kind]=(log.insideK[b.perch.kind]||0)+1}}if(b.state==='fly')log.minClear=Math.min(log.minClear,p.y-__gFloor(r));log.states[b.state]=(log.states[b.state]||0)+1;
       if(b.state==='perched'&&prev[k]!=='perched'){const q=b.perch,key=q.obj?'buoy':q.base?'palm':q.p.y>6?'chimney':'dock';log.lands[key]=(log.lands[key]||0)+1}
       if(prev[k]==='approach'&&b.state==='fly'){log.stuck++;const kk=b._lastK;log.stuckK[kk]=(log.stuckK[kk]||0)+1}if(b.perch)b._lastK=b.perch.kind+':'+b.perch.p.toArray().map(v=>v.toFixed(0)).join(',');prev[k]=b.state})}
     for(const k in log.states)log.states[k]=+(log.states[k]/36000/4*100).toFixed(1);return log}''')
    print(json.dumps(r));print(errs[:5]);await b.close()
asyncio.run(main())
