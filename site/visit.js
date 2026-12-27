// Visit log: what one visitor does on the island, sent as one report when they leave the page.
// It stays off until TRACK_URL is set; see tracking/README.md and privacy.html. No cookies, no names; a random id for this one visit.
// Browsers that send Global Privacy Control or Do Not Track are not logged at all.
//
// To log something new anywhere in the site's code:   track('event-id', detail)   or   track.once('event-id', detail)
// detail is optional: a short string, a number, or a small object. Give the event a label in tracking/worker.js (LABELS) if you
// want nicer wording in the alert; an event without one is shown by its id.
(()=>{
 const TRACK_URL='';   // the relay's address once it exists, e.g. 'https://island-visits.YOURNAME.workers.dev/v'
 const id=Math.random().toString(36).slice(2,10),t0=Date.now(),log=[],seen={};let seq=0,sentLen=0;
 const secs=()=>Math.round((Date.now()-t0)/1000);
 function track(name,detail){if(log.length<400)log.push(detail===undefined?[secs(),name]:[secs(),name,detail])}
 track.once=(name,detail)=>{if(!seen[name]){seen[name]=1;track(name,detail)}};
 track.on=!!TRACK_URL&&!(navigator.globalPrivacyControl===true||navigator.doNotTrack==='1'||window.doNotTrack==='1');track.peek=()=>({id,secs:secs(),info,log:log.slice()});   // peek: for testing
 const ua=navigator.userAgent,dev=/iPad|Tablet/i.test(ua)||(navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform))?'tablet':/Mobi|Android|iPhone/i.test(ua)?'phone':'computer';
 const info={dev,screen:screen.width+'x'+screen.height,lang:navigator.language||'',hour:new Date().getHours(),entry:location.hash.slice(0,40),
  ref:(()=>{try{const r=new URL(document.referrer);return r.host===location.host?'':r.host}catch(e){return ''}})()};
 // the report goes when the page is hidden (tab closed or switched, phone locked, app left). If the visitor comes back and does
 // more, a second report carries everything, marking where the new part starts, so the alert can say "came back"
 const optOut=navigator.globalPrivacyControl===true||navigator.doNotTrack==='1'||window.doNotTrack==='1';
 function send(){if(!TRACK_URL||optOut||(seq&&log.length===sentLen))return;
  const body=JSON.stringify({v:1,id,seq,from:sentLen,secs:secs(),info,log});
  try{if(navigator.sendBeacon(TRACK_URL,new Blob([body],{type:'text/plain'}))){seq++;sentLen=log.length}}catch(e){}}
 document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')send()});
 addEventListener('pagehide',send);
 // every link and email address a visitor follows
 addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');
  track('link',h.startsWith('mailto:')?'email':h.startsWith('#')?h:(()=>{try{const u=new URL(h,location.href);return u.host===location.host?u.pathname:u.host+u.pathname}catch(e){return h}})())},true);
 // say so in the help panel once counting is switched on (the privacy policy link sits there already)
 if(TRACK_URL)addEventListener('DOMContentLoaded',()=>{const h=document.getElementById('help');if(h){const p=document.createElement('p');p.className='cr';p.textContent='Visits are logged with an approximate location (city and network). No cookies, no names.';h.appendChild(p)}});
 window.track=track;
})();
