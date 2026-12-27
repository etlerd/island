#!/usr/bin/env python3
"""Make test copies of the page from src/index.src.html, for automated checks in a headless browser.

    python3 dev/make_test_page.py
    python3 -m http.server 8765          # run from the repository root
    open http://localhost:8765/site/_test.html?h=14&l=0     (h = hour of day, l=1 turns the lights on)

What the test copy changes:
- loads three.js from ./node_modules (npm install) instead of the CDN, and drops Google Fonts, so it works offline
- turns off adaptive quality and lets ?h= and ?l= fix the time of day and the lights
- exposes internals on window for tests: __cam, __ctl (orbit controls), __HOT (tappable spots), __GULLS, __PERCH, __BIRD(),
  __birdView(b), __RIDE, __startRide(), __grillView(), __steal(), __LID, __siz(), __STAR, __enterStar(), __exitStar(),
  __chest, __thD/__R0 (dock direction and start radius), __scene, __ren (renderer) and more; see the replacements below
- _capture.html also hides all the interface, for still images (poster-wide.jpg, poster-tall.jpg)
Both files are git-ignored.
"""
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(os.path.join(ROOT,'src','index.src.html'),encoding='utf-8').read()
s=s.replace('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..800&display=swap" rel="stylesheet">','')
s=s.replace('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js','../node_modules/three/build/three.module.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js','../node_modules/three/build/three.module.js').replace('https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/','../node_modules/three/examples/jsm/')
s=s.replace('let frames=0;','window.__cam=camera;window.__ctl=controls;window.__HOT=HOT;window.__lvl=applyLevel;window.__boat=boat;window.__floorY=floorY;window.__blocked=blocked;window.__RIDE=RIDE;window.__ren=renderer;window.__actx=()=>actx;window.__seaG=()=>seaGain;window.__startRide=startRide;window.__scene=scene;Object.defineProperty(window,"__GULLS",{get:()=>GULLS});Object.defineProperty(window,"__PERCH",{get:()=>PERCHES});window.__perchPos=q=>perchPos(q);window.__gUpd=(a,b)=>gullsUpd(a,b);window.__gFloor=r=>gullFloor(r);window.__gCall=b=>gullCall(b);window.__pick=()=>pickPerch();window.__birdView=b=>birdView(b);window.__BIRD=()=>BIRD;window.__gBuf=()=>gullBuf;window.__eng=()=>engine;window.__grillView=()=>grillView();window.__steal=()=>stealDog();window.__grill=()=>grill;Object.defineProperty(window,"__LID",{get:()=>LID});window.__siz=()=>sizzle;window.__lidplayed=[];{const _ls=lidSound;}Object.defineProperty(window,"__GPOSE",{get:()=>GPOSE});let frames=0;')
q='<script>window.__noAdapt=true;const q=new URLSearchParams(location.search);if(q.has("h"))window.__testData={hour:+q.get("h"),lights:q.get("l")=="1",spin:false}</script><script src="content.js"></script>'
s=s.replace('<script src="content.js"></script>',q,1)
s=s.replace('start({});','start(window.__testData||{});')
# extra hooks for the star creature, the chest and the dock
a="function chestStep(";assert s.count(a)==1
s=s.replace(a,"window.__STAR=STAR;window.__enterStar=enterStar;window.__exitStar=exitStar;window.__chest=chest;window.__starCam=starCam;window.__TUN=TUN;"+a)
a="const Rth0=Rf(th0),thD=thS,thL=thS+.32;";assert s.count(a)==1
s=s.replace(a,a+"window.__thD=thD;window.__R0=Rf(thD);")
open(os.path.join(ROOT,'site','_test.html'),'w',encoding='utf-8').write(s)
cap=s.replace('if(tNow>=h.next)burst(h);','if(tNow>=h.next&&!window.__capture)burst(h);').replace('<script>window.__noAdapt=true;','<style>header,nav,#tod,#help,#poster,#card,#tip,#burger,#menu{display:none!important}#app{opacity:1!important}</style><script>window.__noAdapt=true;window.__capture=true;',1)
open(os.path.join(ROOT,'site','_capture.html'),'w',encoding='utf-8').write(cap)
print('wrote site/_test.html and site/_capture.html')
