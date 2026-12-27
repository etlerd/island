// Island visit relay (a Cloudflare Worker). The site sends one report per visit when the visitor leaves; this turns it into one
// readable alert and pushes it to your phone with ntfy (https://ntfy.sh). Setup: tracking/README.md.
//
// Settings (Worker > Settings > Variables and secrets):
//   NTFY_TOPIC    secret: your private ntfy topic name (long and unguessable; anyone who knows it can read your alerts)
//   NTFY_SERVER   optional, default https://ntfy.sh
//   NTFY_TOKEN    optional secret, if your ntfy topic is protected with an access token
//   ALLOW_ORIGIN  your site's address, e.g. https://davidtetler.com (reports from anywhere else are refused)
//   MIN_SECS      optional, default 8: a visit shorter than this with nothing done sends no alert
// Optional storage: bind a KV namespace as VISITS and every report is kept for 90 days, for a digest or a dashboard later.
// The visitor's IP address is never read or stored. From Cloudflare's own lookup of it, only the approximate place (city, state or
// region, country) and the name of the network (an internet provider, a university, a company) are used.

// Wording for each event the site logs. An event that isn't listed here still appears, by its id, so a new trick added to the site
// shows up in alerts without touching this file; add a line here only to word it better.
const CARDS={lounge:'Podcast',screen:'Video',fire:'Voice',shed:'Tools',tower:'About',bench:'Contact'};   // card ids in content.js → their menu names
const LABELS={
 live:()=>'3D island started',
 still:()=>'Device too slow: shown the still picture',
 menu:()=>'Opened the menu',
 card:d=>'Read the '+(CARDS[d]||d)+' card',
 help:()=>'Opened help',
 sound:d=>'Sound '+d,
 lights:d=>'Lights '+d,
 spin:d=>'Spin '+d,
 time:d=>'Set the time to '+d,
 ride:()=>'Took the boat out',
 rideEnd:d=>'Back at the dock after '+dur(d.secs)+(d.aground?', ran aground '+d.aground+'×':'')+(d.far?', went '+d.far+' m out':''),
 grill:()=>'Opened the grill',
 hotdog:()=>'Lost a hot dog to a gull',
 bird:()=>'Rode along with a gull',
 chest:()=>'Opened the treasure chest and met the star creature',
 textPage:()=>'Opened the text-only version',
 link:d=>d==='email'?'Clicked your email address':'Followed a link: '+d,
};

const dur=s=>s<60?s+' s':Math.round(s/60)+' min';
const clock=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
function line([t,name,d]){const f=LABELS[name];let txt;try{txt=f?f(d):name+(d===undefined?'':' '+JSON.stringify(d))}catch(e){txt=name}return [clock(t),txt]}

// one line per event, with repeats in a row folded into "×3"
function lines(log){const out=[];for(const e of log){const [t,txt]=line(e),last=out[out.length-1];if(last&&last.txt===txt){last.n++;continue}out.push({t,txt,n:1})}
 return out.map(o=>o.t+'  '+o.txt+(o.n>1?' ×'+o.n:''))}

function cors(env){return {'Access-Control-Allow-Origin':env.ALLOW_ORIGIN||'*','Access-Control-Allow-Methods':'POST, OPTIONS','Access-Control-Allow-Headers':'Content-Type'}}

export default {
 async fetch(req,env,ctx){
  const url=new URL(req.url);
  if(req.method==='OPTIONS')return new Response(null,{status:204,headers:cors(env)});
  if(req.method!=='POST'||url.pathname!=='/v')return new Response('',{status:404});
  const origin=req.headers.get('Origin');if(env.ALLOW_ORIGIN&&origin&&origin!==env.ALLOW_ORIGIN)return new Response('',{status:403});
  const text=await req.text();if(text.length>60000)return new Response('',{status:413});
  let r;try{r=JSON.parse(text)}catch(e){return new Response('',{status:400})}
  if(!r||r.v!==1||typeof r.id!=='string'||!Array.isArray(r.log)||typeof r.secs!=='number')return new Response('',{status:400});
  const log=r.log.filter(e=>Array.isArray(e)&&typeof e[0]==='number'&&typeof e[1]==='string').slice(0,400),from=Math.max(0,Math.min(log.length,r.from|0));
  const info=r.info||{},cf=req.cf||{},country=cf.country||'',place=[cf.city,cf.region,country].filter(Boolean).join(', '),net=cf.asOrganization||'',back=r.seq>0;
  if(!back&&r.secs<(+env.MIN_SECS||8)&&!log.some(e=>e[1]!=='live'))return new Response(null,{status:204,headers:cors(env)});

  const title=(back?'Island visitor came back':'Island visit')+': '+dur(r.secs)+(info.dev?', '+info.dev:'')+(place?' — '+place:'');
  const head=[];if(net)head.push('Network: '+net);if(info.ref)head.push('Came from '+info.ref);if(info.entry)head.push('Arrived at '+info.entry);
  if(typeof info.hour==='number')head.push('Their local time: '+info.hour+':00');
  const body=[...head,...(head.length?['']:[]),...(back?['New since last time:']:[]),...lines(log.slice(back?from:0))].join('\n')||'Looked around without tapping anything.';

  const server=(env.NTFY_SERVER||'https://ntfy.sh').replace(/\/$/,''),hdr={'Content-Type':'application/json'};if(env.NTFY_TOKEN)hdr.Authorization='Bearer '+env.NTFY_TOKEN;
  const jobs=[];
  if(env.NTFY_TOPIC)jobs.push(fetch(server,{method:'POST',headers:hdr,body:JSON.stringify({topic:env.NTFY_TOPIC,title,message:body.slice(0,3900),tags:['desert_island']})}));
  if(env.VISITS)jobs.push(env.VISITS.put('visit:'+new Date().toISOString()+':'+r.id+':'+(r.seq|0),JSON.stringify({...r,log,place,net}),{expirationTtl:90*86400}));
  ctx.waitUntil(Promise.all(jobs).catch(()=>{}));
  return new Response(null,{status:204,headers:cors(env)});
 }
};
