cd /home/claude/test && python3 - <<'PY'
s=open('/home/claude/island/index.html').read()
s=s.replace('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..800&display=swap" rel="stylesheet">','')
s=s.replace('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js','/node_modules/three/build/three.module.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js','/node_modules/three/build/three.module.js').replace('https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/','/node_modules/three/examples/jsm/')
s=s.replace('let frames=0;','window.__cam=camera;window.__ctl=controls;window.__HOT=HOT;window.__lvl=applyLevel;window.__boat=boat;window.__floorY=floorY;window.__blocked=blocked;window.__RIDE=RIDE;window.__ren=renderer;window.__actx=()=>actx;window.__seaG=()=>seaGain;window.__startRide=startRide;window.__scene=scene;Object.defineProperty(window,"__GULLS",{get:()=>GULLS});Object.defineProperty(window,"__PERCH",{get:()=>PERCHES});window.__perchPos=q=>perchPos(q);window.__gUpd=(a,b)=>gullsUpd(a,b);window.__gFloor=r=>gullFloor(r);window.__gCall=b=>gullCall(b);window.__pick=()=>pickPerch();window.__birdView=b=>birdView(b);window.__BIRD=()=>BIRD;window.__gBuf=()=>gullBuf;window.__eng=()=>engine;window.__grillView=()=>grillView();window.__steal=()=>stealDog();window.__grill=()=>grill;Object.defineProperty(window,"__LID",{get:()=>LID});window.__siz=()=>sizzle;window.__lidplayed=[];{const _ls=lidSound;}Object.defineProperty(window,"__GPOSE",{get:()=>GPOSE});let frames=0;')
q='<script>window.__noAdapt=true;const q=new URLSearchParams(location.search);if(q.has("h"))window.__testData={hour:+q.get("h"),lights:q.get("l")=="1",spin:false}</script><script src="content.js"></script>'
s=s.replace('<script src="content.js"></script>',q,1)
s=s.replace('start({});','start(window.__testData||{});')
open('ocean.html','w').write(s)
cap=s.replace('if(tNow>=h.next)burst(h);','if(tNow>=h.next&&!window.__capture)burst(h);').replace('<script>window.__noAdapt=true;','<style>header,nav,#tod,#help,#poster,#card,#tip,#burger,#menu{display:none!important}#app{opacity:1!important}</style><script>window.__noAdapt=true;window.__capture=true;',1)
open('capture.html','w').write(cap)
PY
