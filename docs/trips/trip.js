// WingAway Weekends multi-stop trip planner (prototype). Each trip page sets window.TRIP before loading this file.
(function(){
// Route config comes from the page: window.TRIP = {id, route:[[slug, nights, [alternatives]]], regions:[...], season:{slug:[months]}, defaultSeason:[months]}
const T=window.TRIP;const ROUTE=T.route;
const SEASON=T.season||{};const DEF=T.defaultSeason||[5,6,7,8,9,10];
const MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
const PREVIEW=/[?&]preview=1/.test(location.search);const ALL=(window.WINGAWAY_DESTINATIONS||[]).filter(d=>d.guide&&(PREVIEW||!d.draft)&&isFinite(d.lat));
const BY={};ALL.forEach(d=>BY[d.guide.replace(/\/$/,'')]=d);
function SD(s){const d=BY[s.slug];if(!s.ap||!d||!d.alts)return d;const a=d.alts.find(x=>x.code===s.ap);return a?Object.assign({},d,{airport:a.code,lat:a.lat,lon:a.lon,rwy:a.rwy,altOf:d.airport}):d;}
const CUSTOM=!!T.custom;const NE=CUSTOM?ALL:ALL.filter(d=>T.regions.includes(d.region));
function labelOf(d){return d.name+(d.stateCode?', '+d.stateCode:'')+' ('+d.airport+')';}
const SLUG=d=>d.guide.replace(/\/$/,'');
function pickHTML(kind,i,from,prompt){const used=new Set(stops.map(s=>s.slug));const list=NE.filter(d=>!used.has(SLUG(d))).map(d=>[d,nm(from,d)]).sort((a,b)=>a[1]-b[1]);const id='dl-'+kind+'-'+i;
  return '<label for="in-'+kind+'-'+i+'">'+prompt+'</label> <span class="tp-pick"><input id="in-'+kind+'-'+i+'" data-'+kind+'="'+i+'" list="'+id+'" placeholder="Town, state or airport code" autocomplete="off" spellcheck="false"><button type="button" data-go="'+kind+'" data-i="'+i+'">Add</button></span><datalist id="'+id+'">'+list.map(([d,n])=>'<option value="'+esc(labelOf(d))+'" label="'+Math.round(n)+' nm"></option>').join('')+'</datalist>';}
function resolve(text){const t=(text||'').trim().toLowerCase();if(!t)return null;const used=new Set(stops.map(s=>s.slug));const pool=NE.filter(d=>!used.has(SLUG(d)));
  let m=pool.find(d=>labelOf(d).toLowerCase()===t);if(m)return m;
  const code=t.toUpperCase();m=pool.find(d=>d.airport===code||d.airport==='K'+code);if(m)return m;
  if(/^[a-z0-9]{3,4}$/i.test(t)){const ap=(window.WINGAWAY_AIRPORTS||[]).find(a=>a[0]===code||a[1]===code||a[0]==='K'+code);if(ap){const o={lat:ap[5],lon:ap[6]};const near=pool.map(d=>[d,nm(o,d)]).sort((a,b)=>a[1]-b[1])[0];if(near&&near[1]<=40){resolveNote=ap[0]+' ('+ap[2]+') is '+Math.round(near[1])+' nm from our '+near[0].name+' guide, which uses '+near[0].airport+'. Added '+near[0].name+'; the legs are figured to '+near[0].airport+'.';return near[0];}}}
  const starts=pool.filter(d=>d.name.toLowerCase().startsWith(t));if(starts.length)return starts[0];
  const has=pool.filter(d=>labelOf(d).toLowerCase().includes(t)||(d.state||'').toLowerCase()===t);return has.length===1?has[0]:null;}
function nearAlts(slug){const o=BY[slug];return NE.filter(d=>d!==o).map(d=>[d.guide.replace(/\/$/,''),nm(o,d)]).sort((a,b)=>a[1]-b[1]).slice(0,4).map(x=>x[0]);}
const AP=window.WINGAWAY_AIRPORTS||[];const APX=new Map();AP.forEach(a=>{APX.set(a[0],a);if(a[1])APX.set(a[1],a)});
const A=window.WingAwayAircraft;const FUEL=window.WINGAWAY_FUEL||[];
const $=id=>document.getElementById(id);
let stops=[],home=null;
const R=3440.065,rad=x=>x*Math.PI/180;
function nm(a,b){const h=Math.sin(rad(b.lat-a.lat)/2)**2+Math.cos(rad(a.lat))*Math.cos(rad(b.lat))*Math.sin(rad(b.lon-a.lon)/2)**2;return 2*R*Math.asin(Math.sqrt(h));}
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function season(slug){return SEASON[slug]||DEF;}
function lookup(code){code=(code||'').trim().toUpperCase();const a=APX.get(code)||APX.get('K'+code);return a?{code:a[0],name:a[2],city:a[3]+', '+a[4],st:a[4],lat:+a[5],lon:+a[6]}:null;}
function profile(){const v=$('ac').value;if(v==='saved')return A.load();if(v==='default')return null;return A.PRESETS.find(p=>p.id===v)||null;}
function fmtDate(d){return d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'});}
function addDays(d,n){const x=new Date(d);x.setDate(x.getDate()+n);return x;}
function ymd(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
// Pick a fuel stop from FAA data: an airport with the right fuel, both sub-legs within range, as balanced and direct as possible.
// Country of a point: fuel stops stay in the departure country, so a leg never crosses a border just for fuel.
const CAPROV=/^(AB|BC|MB|NB|NL|NS|NT|NU|ON|PE|QC|SK|YT)$/;
function country(x){const c=codeOf(x)||'';if(x.region==='Canada'||CAPROV.test(x.st||'')||/^C[A-Z0-9]{3}$/.test(c))return 'CA';if(x.region==='Bahamas'||/^MY/.test(c))return 'BS';return 'US';}
function fuelStop(a,b,p){const jet=p&&/jet a|tbm|turbine/i.test(p.label),need=jet?2:1,d=nm(a,b),home=country(a);let best=null,bs=1e9,far=null,fs=-1;
  for(const f of FUEL){const unv=f[8]===1;if(!unv&&!(f[6]&need))continue;if((CAPROV.test(f[3])?'CA':'US')!==(home==='BS'?'US':home))continue;const c={lat:f[4],lon:f[5]};const d1=nm(a,c),d2=nm(c,b);if(d1<20||d2<20||d1+d2>d*1.15)continue;
    const ok1=!A.estimate(d1,p).stop;if(!ok1)continue;
    if(!A.estimate(d2,p).stop){const s=Math.max(d1,d2)+(d1+d2-d)*2-(f[7]>=4000?15:0)+(unv?40:0);if(s<bs){bs=s;best=f;}}
    else{const prog=d-d2;if(prog>fs){fs=prog;far=f;}}}
  return best?{f:best,one:true}:(far?{f:far,one:false}:null);}
function fuelText(r){const f=r.f;return esc(f[0])+' ('+esc(f[1])+', '+esc(f[2])+', '+esc(f[3])+') · '+(f[8]===1?'fuel not in our data: confirm 100LL or Jet A in the Canada Flight Supplement':f[6]===3?'100LL and Jet A':f[6]===1?'100LL':'Jet A')+' · '+f[7].toLocaleString()+'-ft runway';}
function startHome(){return $('mode').value!=='stop';}
// State in the URL so a trip can be shared.
function fromURL(){const q=new URLSearchParams(location.search);const s=q.get('stops');
  if(s){const out=[];s.split(',').forEach(t=>{const [slug,n,ap]=t.split(':');const r=ROUTE.find(x=>x[0]===slug||x[2].includes(slug));if(BY[slug])out.push({slug,ap:(BY[slug]&&(BY[slug].alts||[]).some(x=>x.code===ap))?ap:null,nights:Math.min(4,Math.max(1,+n||1)),alts:r?[r[0],...r[2]].filter(x=>x!==slug):(CUSTOM?nearAlts(slug):[])});});if(out.length)stops=out;}
  if(q.get('home'))$('home').value=q.get('home');if(q.get('start'))$('start').value=q.get('start');if(q.get('ac')&&[...$('ac').options].some(o=>o.value===q.get('ac')))$('ac').value=q.get('ac');if(q.get('pace'))$('pace').value=q.get('pace');if(q.get('from')==='stop')$('mode').value='stop';}
function toURL(){const q=new URLSearchParams();q.set('stops',stops.map(s=>s.slug+':'+s.nights+(s.ap?':'+s.ap:'')).join(','));if(home)q.set('home',home.code);if($('start').value)q.set('start',$('start').value);q.set('ac',$('ac').value);q.set('pace',$('pace').value);if(!startHome())q.set('from','stop');if(PREVIEW)q.set('preview','1');history.replaceState(null,'','?'+q.toString());return location.href;}
function defaults(){if(CUSTOM){stops=[];return;}stops=ROUTE.filter(([slug])=>BY[slug]).map(([slug,n,alts])=>({slug,nights:n,alts:alts.filter(a=>BY[a])}));}
function legs(){if(!stops.length)return [];const S=stops.map(s=>SD(s));const pts=startHome()?[home,...S,home]:S;const p=profile(),pace=+$('pace').value;const out=[];
  for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];const d=nm(a,b);const e=A.estimate(d,p);out.push({d,e,long:e.hours>pace,a,b});}
  // No fuel at a stop: the next leg has to be flown on what you landed with, so check both legs together.
  for(let i=1;i<out.length;i++){const l=out[i];if(l.a&&l.a.nofuel&&!(l.a.nofuel==='avgas'&&p&&/jet a|tbm|turbine/i.test(p.label))){let t=l.d,j=i;while(j>0&&out[j].a.nofuel){t+=out[j-1].d;j--;}l.nofuel={d:t,e:A.estimate(t,p),from:out[j].a};}}
  return out;}
function draw(){
  home=lookup($('home').value)||lookup(T.home||'KMYR');
  const L=legs(),start=$('start').value?new Date($('start').value+'T12:00:00'):addDays(new Date(),7);
  const nights=stops.reduce((s,x)=>s+x.nights,0),totNm=L.reduce((s,l)=>s+l.d,0),totH=L.reduce((s,l)=>s+l.e.hours,0),fuel=L.filter(l=>l.e.stop).length;
  $('sum').innerHTML='<span><b>'+nights+'</b> nights · <b>'+stops.length+'</b> stop'+(stops.length===1?'':'s')+'</span><span><b>'+Math.round(totNm).toLocaleString()+'</b> nm total</span><span>About <b>'+A.formatTime(totH)+'</b> flying</span><span><b>'+fuel+'</b> leg'+(fuel===1?'':'s')+' likely need'+(fuel===1?'s':'')+' a fuel stop</span><span>'+esc(A.summary(profile()))+'</span>';
  if(!stops.length){$('sum').innerHTML='<span>Start by choosing your first stop below.</span><span>'+esc(A.summary(profile()))+'</span>';
    $('days').innerHTML='<li class="tp-home">Day 1 · '+fmtDate(start)+': depart '+esc(home.code)+' ('+esc(home.city)+')</li><li class="tp-add tp-first">'+pickHTML('first',0,home,'Choose your first stop:')+'<p>Closest first, from '+esc(home.code)+'. Then add more stops, set nights and see each leg.</p>'+regionHTML(home,'first')+'</li>';
    drawMap([]);toURL();return;}
  const H=startHome();let day=start,html=H?'<li class="tp-home">Day 1 · '+fmtDate(day)+': depart '+esc(home.code)+' ('+esc(home.city)+')</li>':'<li class="tp-home">Day 1 · '+fmtDate(day)+': trip starts at '+esc(SD(stops[0]).name)+' ('+esc(SD(stops[0]).airport)+')</li>';
  stops.forEach((s,i)=>{const d=SD(s),l=H?L[i]:L[i-1];
    if(l)html+=legHTML(l,day);
    const arrive=day,leave=addDays(day,s.nights),m=arrive.getMonth()+1,ok=season(s.slug).includes(m);
    const img=d.photo&&d.photo.remote?d.photo.remote+'&w=400&h=300&fit=crop&q=75':d.photo?'../../assets/destinations/'+d.photo.slug+'-480.jpg':'';
    const dm=BY[s.slug],apo=dm.alts&&dm.alts.length?'<label>Fly into <select data-ap="'+i+'"><option value="">'+esc(dm.airport)+' (main)</option>'+dm.alts.map(x=>'<option value="'+x.code+'"'+(x.code===s.ap?' selected':'')+'>'+esc(x.code)+' · '+esc(x.name)+'</option>').join('')+'</select></label>':'';
    const opts=[s.slug,...s.alts].map(x=>'<option value="'+x+'"'+(x===s.slug?' selected':'')+'>'+esc(BY[x].name)+' ('+esc(BY[x].airport)+')</option>').join('');
    html+='<li class="tp-stop"><img src="'+img+'" alt="'+esc(d.photo?d.photo.alt:'')+'" loading="lazy"><div><span class="when">Stop '+(i+1)+' · '+fmtDate(arrive)+' – '+fmtDate(leave)+'</span><h3><a href="../../'+d.guide+'">'+esc(d.name)+'</a></h3><p>'+esc(d.desc||'')+'</p>'+
      (ok?'':'<p class="tp-warn">Heads up: '+MON[m-1]+' is outside the usual season here. Check what’s open.</p>')+
      '<div class="tp-ctl"><label>Stop <select data-swap="'+i+'">'+opts+'</select></label>'+apo+'<label>Nights <select data-n="'+i+'">'+[1,2,3,4].map(n=>'<option'+(n===s.nights?' selected':'')+'>'+n+'</option>').join('')+'</select></label>'+(stops.length>(CUSTOM?0:2)?'<button data-rm="'+i+'">Remove stop</button>':'')+'<a href="../../'+d.guide+'">Open the guide</a><a href="'+s22(d,arrive,leave)+'" target="_blank" rel="sponsored noopener">Compare hotels for these dates →</a></div></div></li>';
    html+=addHTML(i);
    day=leave;});
  if(H){html+=legHTML(L[L.length-1],day);html+='<li class="tp-home">Day '+(nights+1)+' · '+fmtDate(day)+': home to '+esc(home.code)+'</li>';}
  else html+='<li class="tp-home">Day '+(nights+1)+' · '+fmtDate(day)+': trip ends at '+esc(SD(stops[stops.length-1]).name)+'</li>';
  $('days').innerHTML=html;
  drawMap(L);toURL();
}
// Per-leg heads-ups: Class B airspace near either end or the direct line, field elevations along the route, a high
// field and a short runway at the destination. Planning prompts only, never a briefing.
const CLASSB=[['KATL','Atlanta'],['KBOS','Boston'],['KCLT','Charlotte'],['KORD','Chicago'],['KMDW','Chicago'],['KCVG','Cincinnati'],['KCLE','Cleveland'],['KDFW','Dallas–Fort Worth'],['KDAL','Dallas–Fort Worth'],['KDEN','Denver'],['KDTW','Detroit'],['KIAH','Houston'],['KHOU','Houston'],['KMCI','Kansas City'],['KLAS','Las Vegas'],['KLAX','Los Angeles'],['KMEM','Memphis'],['KMIA','Miami'],['KMSP','Minneapolis'],['KMSY','New Orleans'],['KJFK','New York'],['KLGA','New York'],['KEWR','New York'],['KMCO','Orlando'],['KPHL','Philadelphia'],['KPHX','Phoenix'],['KPIT','Pittsburgh'],['KSTL','St. Louis'],['KSLC','Salt Lake City'],['KSAN','San Diego'],['KSFO','San Francisco'],['KOAK','San Francisco'],['KSEA','Seattle'],['KTPA','Tampa'],['KDCA','Washington'],['KIAD','Washington'],['KBWI','Washington']].map(([c,n])=>{const a=(window.WINGAWAY_AIRPORTS||[]).find(x=>x[0]===c);return a?{c,n,lat:a[5],lon:a[6]}:null}).filter(Boolean);
const HIGH=window.WINGAWAY_HIGH||[],ELEV=window.WINGAWAY_ELEV||{};
function codeOf(x){return x.code||x.airport;}
function along(a,b,step){const d=nm(a,b),n=Math.max(1,Math.ceil(d/step)),out=[];for(let i=0;i<=n;i++){const t=i/n;out.push({lat:a.lat+(b.lat-a.lat)*t,lon:a.lon+(b.lon-a.lon)*t,k:d*t,d});}return out;}
// Same CBP wording as tools/guides/border.py (CBP_RETURN / CBP_DEPART); keep them identical.
const CBP_RETURN="File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.",CBP_DEPART="File departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS Notification of Receipt email, before you leave the U.S.";
function advisories(l){const out=[],a=l.a,b=l.b,seen=new Set();
  {const ca=country(a),cb=country(b);if(ca!==cb){const hc=home?country(home):'US',t=(ca==='BS'||cb==='BS')?['../../flying-to-the-bahamas/','Flying to the Bahamas']:hc==='CA'?['../../flying-to-the-us-from-canada/','Flying to the U.S. from Canada']:['../../quebec-city/#border','the Flying to Canada checklist on our Canadian guides'];
    const see=' See <a href="'+t[0]+'">'+t[1]+'</a>.';
    if(cb==='US')out.push('<b>Entering the U.S.:</b> '+CBP_RETURN+' File a flight plan for the crossing.'+see);
    else out.push('<b>Crosses a border:</b> '+(ca==='US'?CBP_DEPART+' ':'')+'File a flight plan and land first at an airport of entry with customs service.'+see);}}
  for(const [pt,role] of [[a,'departure'],[b,'arrival']]){let best=null,bd=1e9;for(const c of CLASSB){const d=nm(pt,c);if(d<bd){bd=d;best=c;}}
    if(best&&bd<=30&&!seen.has(best.n)){seen.add(best.n);out.push(esc(codeOf(pt))+' is '+(bd<2?'inside':'about '+Math.round(bd)+' nm from '+best.c+', under or near')+' the '+best.n+' Class B: brief the '+role+' and the shelf altitudes.');}}
  const P=along(a,b,10).filter(p=>p.k>15&&p.d-p.k>15);
  for(const c of CLASSB){if(seen.has(c.n))continue;if(P.some(p=>nm(p,c)<=20)){seen.add(c.n);out.push('The direct line passes near the '+c.n+' Class B ('+c.c+'): route around it or plan for a clearance.');}}
  let hi=0,hiAp=null;if(HIGH.length){const box=P.length?P:[a,b];for(const h of HIGH){const o={lat:h[1],lon:h[2]};if(h[3]>hi&&box.some(p=>Math.abs(p.lat-o.lat)<0.3&&nm(p,o)<=15)){hi=h[3];hiAp=h[0];}}}
  if(hi>=4000)out.push('Higher terrain likely: airports within 15 nm of the direct line sit as high as '+hi.toLocaleString()+' ft ('+esc(hiAp)+'). Check MEFs, plan your altitude and an escape route.');
  const eb=ELEV[codeOf(b)];if(eb>=5000)out.push(esc(codeOf(b))+' field elevation '+eb.toLocaleString()+' ft: expect high density altitude on warm days.');
  if(b.rwy&&b.rwy<3500)out.push(esc(codeOf(b))+' runway '+b.rwy.toLocaleString()+' ft: check your landing and takeoff numbers.');
  return out;}
const IOS=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
function appLinks(l,r){const route=[codeOf(l.a),...(r?[r.f[0]]:[]),codeOf(l.b)];
  return '<span class="tp-apps">'+(IOS?'<a href="foreflightmobile://maps/search?q='+route.map(encodeURIComponent).join('+')+'">Open in ForeFlight</a>':'')+'<button type="button" class="tp-copy" data-copy="'+esc(route.join(' '))+'">Copy route</button></span>';}
function legHTML(l,dt){const p=profile();let w='';let fr=null;
  if(l.e.stop){const r=fr=fuelStop(l.a,l.b,p);w+=' <span class="tp-warn">'+(r?(r.one?'Fuel stop needed. Suggested: ':'Needs more than one fuel stop. First suggestion: ')+fuelText(r)+'. Confirm fuel and hours before you go.':'Likely fuel stop; no suitable fuel airport found along the route.')+'</span>';}
  else if(!p)w+=' <span>Set an aircraft to check fuel.</span>';
  if(l.nofuel){const z=l.nofuel,c=esc(codeOf(l.a));w+=' <span class="tp-warn">'+(l.a.nofuel==='avgas'?'No avgas':'No fuel')+' at '+c+': you fly this leg on the fuel you landed with. From your last fuel at '+esc(codeOf(z.from))+', that’s '+Math.round(z.d)+' nm'+(z.e.gal?', about '+Math.round(z.e.gal)+' gal':'')+(!p?'. Set an aircraft to check your range.':z.e.stop?', more than your range with reserves: buy fuel on the way in or reorder the stops.':', within your range with reserves if you fill up at '+esc(codeOf(z.from))+'. Confirm with your own numbers.')+'</span>';}
  if(l.long)w+=' <span class="tp-warn">Longer than your daily limit; plan an overnight on the way'+((l.a===home||l.b===home)?', or set “Trip starts” to the first stop':'')+'.</span>';
  return '<li class="tp-leg"><span aria-hidden="true">✈</span><span><b>'+esc(l.a.code||l.a.airport)+' → '+esc(l.b.code||l.b.airport)+'</b> · '+Math.round(l.d)+' nm · about '+A.formatTime(l.e.hours)+(l.e.gal?' · '+Math.round(l.e.gal)+' gal':'')+w+(dt?' <a class="tp-wx" href="../../wx/?'+new URLSearchParams({from:l.a.code||l.a.airport,to:l.b.code||l.b.airport,dep:ymd(dt)+'T10:00',ret:''})+'">Weather for this leg →</a>':'')+(()=>{const v=advisories(l);return v.length?'<ul class="tp-adv">'+v.map(x=>'<li>'+x+'</li>').join('')+'</ul>':''})()+appLinks(l,fr&&fr.one?fr:null)+'</span></li>';}
function s22(d,a,b){const q=new URLSearchParams({aid:'wingawayweekend',lat:d.lat,lng:d.lon,address:d.name.replace(/ & .*|,.*/,'')+', '+d.state,checkin:ymd(a),checkout:ymd(b),campaign:'trip-'+T.id});return 'https://www.stay22.com/allez/roam?'+q.toString();}

// Quick-start helpers for "Build your own": region buttons and nearby-stop buttons.
const short=d=>d.name.replace(/ & .*|,.*/,'');
function sugBtn(d,attrs,from){return '<button type="button" class="tp-q" '+attrs+' data-addslug="'+SLUG(d)+'">+ '+esc(short(d))+' <small>'+Math.round(nm(from,d))+' nm</small></button>';}
function regionHTML(from,ctx){const used=new Set(stops.map(x=>x.slug));const regs=[...new Set(NE.map(d=>d.region))].map(r=>[r,Math.min(...NE.filter(d=>d.region===r&&!used.has(SLUG(d))).map(d=>nm(from,d)))]).filter(x=>isFinite(x[1])).sort((a,b)=>a[1]-b[1]);
  return '<div class="tp-reg"><b>'+(ctx==='first'?'Not sure where to start? Pick a region:':'Or head to another region:')+'</b><div>'+regs.map(([r])=>'<button type="button" class="tp-q" data-reg="'+esc(r)+'" data-ctx="'+ctx+'">'+esc(r)+'</button>').join('')+'</div><div id="tp-sugg-'+ctx+'"></div></div>';}
function showRegion(r,ctx){const first=ctx==='first',from=first?(lookup($('home').value)||lookup(T.home||'KMYR')):SD(stops[insertAt!=null&&insertAt<stops.length?insertAt:+ctx]),used=new Set(stops.map(x=>x.slug));
  const all=NE.filter(d=>d.region===r&&!used.has(SLUG(d))&&nm(home,d)>=40).map(d=>[d,nm(from,d)]).sort((a,b)=>a[1]-b[1]),list=all.slice(0,10);
  $('tp-sugg-'+ctx).innerHTML='<p>'+esc(r)+', closest first from '+esc(first?from.code:short(from))+'. Tap one to '+(first?'make it your first stop':'add it next')+' (or tap a gold circle on the map):</p><div>'+list.map(([d])=>sugBtn(d,first?'data-first="1"':'data-after="'+ctx+'"',from)).join('')+'</div>'+(all.length>list.length?'<p>All '+all.length+' '+esc(r)+' destinations are on the map below.</p>':'');
  document.querySelectorAll('[data-reg][data-ctx="'+ctx+'"]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.reg===r));
  curReg=r;cand=all.map(x=>x[0]);candFirst=first;candRegion=!first;drawMap(lastL);}
function quickHTML(i,from,used){const near=NE.filter(d=>!used.has(SLUG(d))&&nm(home,d)>=40).map(d=>[d,nm(from,d)]).sort((a,b)=>a[1]-b[1]).slice(0,4);
  return near.length?'<div class="tp-near"><span>Nearby:</span> '+near.map(([d])=>sugBtn(d,'data-after="'+i+'"',from)).join('')+'</div>':'';}
function addHTML(i){const from=SD(stops[i]),used=new Set(stops.map(s=>s.slug));if(CUSTOM){if(i!==stops.length-1)return '<li class="tp-add tp-between"><button type="button" class="tp-q" data-insert="'+i+'">+ Add a stop between '+esc(short(from))+' and '+esc(short(SD(stops[i+1])))+'</button></li>';
  const ins=insertAt!=null&&insertAt<stops.length-1,f=ins?SD(stops[insertAt]):from,lab=ins?'Add a stop between '+esc(short(f))+' and '+esc(short(SD(stops[insertAt+1])))+':':'Add a stop:';
  return '<li class="tp-add tp-addlast'+(ins?' tp-inserting':'')+'">'+pickHTML('add',i,f,lab)+(ins?' <button type="button" class="tp-q" data-cancel="1">Cancel</button>':'')+quickHTML(i,f,used)+regionHTML(f,i)+'</li>';}
  const near=NE.filter(d=>!used.has(d.guide.replace(/\/$/,''))).map(d=>[d,nm(from,d)]).sort((a,b)=>a[1]-b[1]).slice(0,CUSTOM?20:10);
  return '<li class="tp-add"><label>Add a stop after '+esc(from.name)+': <select data-add="'+i+'"><option value="">Choose…</option>'+near.map(([d,n])=>'<option value="'+d.guide.replace(/\/$/,'')+'">'+esc(d.name)+' · '+Math.round(n)+' nm</option>').join('')+'</select></label></li>';}
let states=null;
let cand=[],candFirst=false,candRegion=false,lastL=[],curReg='',insertAt=null;
function target(def){if(insertAt!=null){const t=insertAt;insertAt=null;return t;}return def;}
function drawMap(L){lastL=L;if(!states)return;const svg=d3.select('#m');svg.selectAll('*').remove();
  if(CUSTOM&&!candFirst&&!candRegion){const last=stops.length?SD(stops[insertAt!=null&&insertAt<stops.length?insertAt:stops.length-1]):null,used=new Set(stops.map(x=>x.slug));cand=last?NE.filter(d=>!used.has(SLUG(d))&&nm(home,d)>=40).map(d=>[d,nm(last,d)]).sort((a,b)=>a[1]-b[1]).slice(0,6).map(x=>x[0]):[];}
  const H=startHome()||!stops.length;const pts0=H?[home,...stops.map(s=>SD(s))]:stops.map(s=>SD(s));const pts=pts0.concat(cand);if(!pts.length)return;
  const box=pts.length>1?pts:[{lon:pts[0].lon-6,lat:pts[0].lat-4},{lon:pts[0].lon+6,lat:pts[0].lat+4}];
  const fc={type:'FeatureCollection',features:box.map(p=>({type:'Feature',geometry:{type:'Point',coordinates:[p.lon,p.lat]}}))};
  const lo=d3.extent(box,p=>p.lon),la=d3.extent(box,p=>p.lat);const proj=d3.geoConicConformal().parallels([la[0],la[1]+0.01]).rotate([-(lo[0]+lo[1])/2,0]).fitExtent([[40,40],[860,580]],fc);const path=d3.geoPath(proj);
  svg.append('g').selectAll('path').data(states).join('path').attr('class','st').attr('d',path);
  const g=svg.append('g');
  L.forEach(l=>g.append('path').attr('class','leg').attr('d',path({type:'LineString',coordinates:[[l.a.lon,l.a.lat],[l.b.lon,l.b.lat]]})));
  if(H){const hp=proj([home.lon,home.lat]);g.append('circle').attr('class','home').attr('cx',hp[0]).attr('cy',hp[1]).attr('r',9);g.append('text').attr('x',hp[0]).attr('y',hp[1]+4).attr('text-anchor','middle').text('H');}
  stops.forEach((s,i)=>{const d=SD(s),p=proj([d.lon,d.lat]);g.append('circle').attr('class','stop').attr('cx',p[0]).attr('cy',p[1]).attr('r',10);
    g.append('text').attr('x',p[0]).attr('y',p[1]+4).attr('text-anchor','middle').text(i+1);
    const crowd=stops.some((o,j)=>{if(j===i)return false;const q=proj([SD(o).lon,SD(o).lat]);return q[0]>p[0]&&q[0]-p[0]<120&&Math.abs(q[1]-p[1])<16;});
    g.append('text').attr('class','nm').attr('x',crowd?p[0]-14:p[0]+14).attr('y',p[1]+4).attr('text-anchor',crowd?'end':'start').text(d.name.replace(/ & .*|,.*/,''));});
  const cr=cand.length>15?5.5:8,placed=cand.map(d=>proj([d.lon,d.lat])).filter(Boolean).map(p=>[p[0]-cr,p[1]-cr,p[0]+cr,p[1]+cr]);stops.forEach(x=>{const d=SD(x),q=proj([d.lon,d.lat]);if(q)placed.push([q[0]-12,q[1]-12,q[0]+16+short(d).length*7.4,q[1]+12]);});cand.forEach(d=>{const p=proj([d.lon,d.lat]);if(!p)return;const a=g.append('g').attr('class','cand').attr('tabindex',0).attr('role','button').attr('aria-label','Add '+short(d)).style('cursor','pointer')
    .on('click',()=>addCand(SLUG(d))).on('keydown',e=>{if(e.key==='Enter')addCand(SLUG(d))});
    a.append('title').text('Add '+short(d));a.append('circle').attr('cx',p[0]).attr('cy',p[1]).attr('r',cr);const lab='+ '+short(d),w=lab.length*7.2;for(const [x,y,an] of [[p[0]+cr+4,p[1]+4,'start'],[p[0]-cr-4,p[1]+4,'end'],[p[0],p[1]-cr-5,'middle'],[p[0],p[1]+cr+14,'middle']]){const x0=an==='start'?x:an==='end'?x-w:x-w/2,bx=[x0,y-12,x0+w,y+3];if(placed.some(q=>!(bx[2]<q[0]||bx[0]>q[2]||bx[3]<q[1]||bx[1]>q[3])))continue;placed.push(bx);a.append('text').attr('class','nm cn').attr('x',x).attr('y',y).attr('text-anchor',an).text(lab);break}});
}
function addCand(slug){if(candFirst||!stops.length)stops=[{slug,nights:2,alts:nearAlts(slug)}];else stops.splice(target(stops.length-1)+1,0,{slug,nights:1,alts:nearAlts(slug)});candFirst=false;candRegion=false;draw();}
// Controls
const acSel=$('ac');const saved=A.load();
acSel.innerHTML=(saved?'<option value="saved">My aircraft: '+esc(saved.label)+'</option>':'')+'<option value="default">Default (150 kt, no fuel check)</option>'+A.PRESETS.filter(p=>p.gear!=='float').map(p=>'<option value="'+p.id+'">'+esc(p.label)+'</option>').join('');
{const n=document.createElement('p');n.className='tp-acnote';n.style.cssText='margin:6px 0 0;font-size:.85rem;color:#5b6b76';n.textContent=(saved&&saved.gear==='float'?'Your saved aircraft is on floats, but this planner plans runway landings. ':'')+'Floatplanes not yet: fuel stops are at land airports.';acSel.insertAdjacentElement('afterend',n);}
const pref=['pa28','sr22'].find(id=>A.PRESETS.some(p=>p.id===id));acSel.value=saved?'saved':(pref||'default');
let hc='';try{hc=localStorage.getItem('wingaway-home')||''}catch(e){}$('home').value=hc||T.home||'KMYR';
if(window.WingAwaySuggest)WingAwaySuggest($('home'),$('home-list'),AP);
(function(){let d=addDays(new Date(),7);for(let k=0;k<400&&!DEF.includes(d.getMonth()+1);k++)d=addDays(d,1);while(d.getDay()!==5)d=addDays(d,1);$('start').value=ymd(d);})();
if(CUSTOM){const mp=document.querySelector('.tp-map'),dl=$('days');if(mp&&dl)dl.after(mp);}
if(CUSTOM){const _d=draw;draw=function(){{const m0=document.querySelector('.tp-map');if(m0&&m0.closest('#days'))$('days').after(m0);}_d();const ol=$('days'),add=ol.querySelector('.tp-first,.tp-addlast'),mp=document.querySelector('.tp-map');if(!add||!mp)return;
  let li=document.getElementById('tp-mapli');if(!li){li=document.createElement('li');li.id='tp-mapli';li.className='tp-mapli';}li.appendChild(mp);ol.prepend(li);ol.prepend(add);if(curReg&&stops.length&&$('tp-sugg-'+(stops.length-1)))showRegion(curReg,String(stops.length-1));};}
defaults();fromURL();
['home','start','ac','pace','mode'].forEach(id=>$(id).addEventListener('change',draw));
$('days').addEventListener('change',e=>{const t=e.target;
  if(t.dataset.ap!=null){stops[+t.dataset.ap].ap=t.value||null;}
  else if(t.dataset.swap!=null){const i=+t.dataset.swap,old=stops[i].slug;stops[i].ap=null;stops[i].alts=[old,...stops[i].alts].filter(x=>x!==t.value);stops[i].slug=t.value;}
  else if(t.dataset.n!=null)stops[+t.dataset.n].nights=+t.value;
  else if(t.tagName==='INPUT'&&(t.dataset.first!=null||t.dataset.add!=null)){pick(t);return;}
  else if(t.dataset.add!=null&&t.value){const i=+t.dataset.add,from=SD(stops[i]);const alts=NE.filter(d=>d.guide!==t.value+'/').map(d=>[d.guide.replace(/\/$/,''),nm(BY[t.value],d)]).sort((a,b)=>a[1]-b[1]).slice(1,5).map(x=>x[0]);stops.splice(i+1,0,{slug:t.value,nights:1,alts});}
  draw();});
let resolveNote='';
function pick(inp){resolveNote='';const d=resolve(inp.value);if(!d){if(inp.value.trim())say('No destination matches “'+inp.value.trim()+'”. Try a town, state or airport code.');return;}
  inp.value='';const slug=SLUG(d);if(inp.dataset.first!=null)stops=[{slug,nights:2,alts:nearAlts(slug)}];else stops.splice(target(+inp.dataset.add)+1,0,{slug,nights:1,alts:nearAlts(slug)});draw();if(resolveNote){say(resolveNote,9000);$("msg").scrollIntoView({block:'nearest',behavior:'smooth'});}}
$('days').addEventListener('keydown',e=>{const t=e.target;if(e.key==='Enter'&&t.tagName==='INPUT'){e.preventDefault();pick(t);}});
$('days').addEventListener('click',e=>{const cp=e.target.closest('.tp-copy');if(cp){const t=cp.dataset.copy;const done=()=>{cp.textContent='Copied: '+t;setTimeout(()=>cp.textContent='Copy route',2500);};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,()=>prompt('Copy this route:',t));else prompt('Copy this route:',t);return;}const q=e.target.closest('.tp-q');if(q){if(q.dataset.reg){showRegion(q.dataset.reg,q.dataset.ctx||'first');return;}if(q.dataset.addslug){const slug=q.dataset.addslug;candFirst=false;candRegion=false;if(q.dataset.first)stops=[{slug,nights:2,alts:nearAlts(slug)}];else stops.splice(target(+q.dataset.after)+1,0,{slug,nights:1,alts:nearAlts(slug)});draw();return;}
if(q.dataset.insert!=null){insertAt=+q.dataset.insert;curReg='';draw();const a=document.querySelector('.tp-addlast');if(a){a.scrollIntoView({behavior:'smooth',block:'start'});const inp=a.querySelector('input');if(inp)setTimeout(()=>inp.focus({preventScroll:true}),400);}return;}
if(q.dataset.cancel){insertAt=null;draw();return;}}const t=e.target;if(t.dataset.go){pick($('in-'+t.dataset.go+'-'+t.dataset.i));return;}if(t.dataset.rm!=null){stops.splice(+t.dataset.rm,1);draw();}});
function say(m,ms){$('msg').textContent=m;setTimeout(()=>{if($('msg').textContent===m)$('msg').textContent='';},ms||4000);}
function copy(t,m){(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>say(m),()=>{prompt('Copy this:',t);});}
$('share').onclick=()=>copy(toURL(),'Trip link copied.');
$('ff').onclick=()=>stops.length?copy((startHome()?[home.code,...stops.map(s=>SD(s).airport),home.code]:stops.map(s=>SD(s).airport)).join(' '),'Route copied. Paste it into ForeFlight’s route field.'):say('Add a stop first.');
$('print').onclick=()=>window.print();
$('reset').onclick=()=>{defaults();draw();};
$('ics').onclick=()=>{if(!stops.length){say('Add a stop first.');return;}const start=new Date($('start').value+'T12:00:00');let day=start;const ev=[],stamp=new Date().toISOString().replace(/[-:]/g,'').slice(0,15)+'Z';
  const f=d=>ymd(d).replace(/-/g,'');
  stops.forEach((s,i)=>{const d=SD(s),out=addDays(day,s.nights);
    ev.push('BEGIN:VEVENT\r\nUID:wingaway-'+f(day)+'-'+s.slug+'@wingawayweekends.com\r\nDTSTAMP:'+stamp+'\r\nDTSTART;VALUE=DATE:'+f(day)+'\r\nDTEND;VALUE=DATE:'+f(out)+'\r\nSUMMARY:'+d.name.replace(/[,;]/g,' ')+' ('+d.airport+')\r\nDESCRIPTION:WingAway Weekends guide: https://wingawayweekends.com/'+d.guide+'\r\nEND:VEVENT');day=out;});
  const blob=new Blob(['BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//WingAway Weekends//Trip//EN\r\n'+ev.join('\r\n')+'\r\nEND:VCALENDAR\r\n'],{type:'text/calendar'});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='wingaway-'+T.id+'-trip.ics';document.body.appendChild(a);a.click();a.remove();say('Calendar file downloaded.');};
document.addEventListener('click',e=>{const l=e.target.closest&&e.target.closest('a.tp-wx');if(l){try{sessionStorage.setItem('wa-wx-return',JSON.stringify({u:toURL(),t:(document.querySelector('h1')||{}).textContent||'trip'}));}catch(x){}}});
d3.json('../../map/states-10m.json').then(us=>{states=topojson.feature(us,us.objects.states).features;draw();});
draw();
})();
