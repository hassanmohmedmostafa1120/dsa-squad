// ================= SQUAD (group progress from public LeetCode data) =================
const SQ={data:null,sort:'week',sel:null,wk:null,hmode:'gain',me:(()=>{try{return localStorage.getItem('squadMe')||''}catch(e){return''}})()};
const PTS={E:1,M:3,H:5};
const PSET=Object.fromEntries(P.map(p=>[p.slug,p]));
const $=id=>document.getElementById(id);
const colOf=i=>i<8?`var(--s${i+1})`:'var(--mut)';
const initials=n=>String(n).replace(/\(.*?\)/g,'').trim().split(/\s+/).map(w=>w[0]||'').join('').slice(0,2).toUpperCase()||'?';
const av=(m,cls='')=>m.avatar&&!/default_avatar/.test(m.avatar)
 ?`<span class="av ${cls}" style="box-shadow:0 0 0 2px ${m.col}"><img src="${esc(m.avatar)}" alt="" loading="lazy" referrerpolicy="no-referrer"></span>`
 :`<span class="av ${cls}" style="background:${m.col}" aria-hidden="true">${esc(initials(m.name))}</span>`;
const ago=sec=>{const s=Math.max(0,Date.now()/1000-sec);if(s<3600)return Math.max(1,Math.round(s/60))+' min ago';if(s<86400)return Math.round(s/3600)+' h ago';const d=Math.round(s/86400);return d===1?'yesterday':d+' days ago'};
const mondayOf=d=>addDays(d,-((d.getDay()+6)%7));
function expectedToday(){if(!started())return 0;const cw=curWeek();const before=P.filter(p=>p.w<cw).length;
 const dayIn=Math.min(7,Math.floor((today()-weekStart(cw))/864e5)+1);return Math.min(500,before+Math.round(WK[cw].length*dayIn/7))}
function delta(m,since){const h=m.history||[];if(!h.length)return{all:0,E:0,M:0,H:0,pts:0,partial:true};
 let base=null;for(const r of h){if(r[0]<since)base=r;else break}
 const partial=!base;if(!base)base=h[0];const c=h[h.length-1];
 const d={all:c[1]-base[1],E:c[2]-base[2],M:c[3]-base[3],H:c[4]-base[4],partial};d.pts=d.E*PTS.E+d.M*PTS.M+d.H*PTS.H;return d}
function prep(data){
 const wkStart=ymd(started()?weekStart(curWeek()):mondayOf(today()));const mStart=ymd(addDays(today(),-29));
 data.members.forEach((m,i)=>{m.col=colOf(i);m.i=i;m.solved=m.solved||{};m.total=m.total||{all:0,E:0,M:0,H:0};
  m.road=Object.keys(m.solved).filter(s=>PSET[s]);m.roadN=m.road.length;
  m.wk=delta(m,wkStart);m.mo=delta(m,mStart);m.allPts=m.total.E*PTS.E+m.total.M*PTS.M+m.total.H*PTS.H});
 return data}
const SORTS=[['week','This week',m=>m.wk.pts],['month','30 days',m=>m.mo.pts],['total','All time',m=>m.allPts],['road','Roadmap',m=>m.roadN],['streak','Streak',m=>m.streak||0],['rating','Contest',m=>m.rating||0]];
function sqRender(){const D=SQ.data;
 if(!D||!D.members||!D.members.length){$('sqUpd').textContent='';$('sqBanner').innerHTML=`<div class="banner"><b>No squad data yet.</b> Add your LeetCode usernames to <code>friends.json</code>, then run the “Update squad data” workflow on GitHub (see the README). The roadmap tabs work already.</div>`;['sqTiles','sqTable','sqRace','sqFeed','sqMember','sqWk','sqHistLeg'].forEach(id=>$(id).innerHTML='');todayRender();hdrRender();return}
 const M=D.members;if(D.squadName){$('squadName').textContent=D.squadName;document.title=D.squadName+': 7-month LeetCode roadmap'}
 $('sqBanner').innerHTML=D.demo?`<div class="banner"><b>Demo data.</b> These members are made up so you can see the site working. Put your real usernames in <code>friends.json</code> and run the workflow, and the demo data is replaced.</div>`:'';
 $('sqUpd').textContent=`Updated ${ago(Date.parse(D.updatedAt)/1000)} · ${M.length} members · refreshes every 2 hours`;
 // me selector
 $('sqMe').innerHTML='<option value="">(choose)</option>'+M.map(m=>`<option value="${esc(m.username)}"${m.username===SQ.me?' selected':''}>${esc(m.name)}</option>`).join('');
 const me=M.find(m=>m.username===SQ.me);
 // tiles
 const wkSum=M.reduce((a,m)=>a+Math.max(0,m.wk.all),0);const union=new Set(M.flatMap(m=>m.road));
 const top=[...M].sort((a,b)=>b.wk.pts-a.wk.pts)[0];const stk=[...M].sort((a,b)=>(b.streak||0)-(a.streak||0))[0];
 const exp=expectedToday();const onPace=M.filter(m=>m.roadN>=exp).length;
 $('sqTiles').innerHTML=[[wkSum,'solved by the squad this week'],[union.size+'<small class="mut" style="font-size:16px">/500</small>','roadmap problems solved by someone'],[top&&top.wk.pts?top.wk.pts+' pts':'–',top&&top.wk.pts?`${esc(top.name)} leads this week`:'no points yet this week'],[stk&&stk.streak?stk.streak+' d':'–',stk&&stk.streak?`longest streak: ${esc(stk.name)}`:'no active streaks'],[started()?`${onPace}/${M.length}`:'7 Dec',started()?`on pace with the plan (${exp} by today)`:'the plan starts Monday']].map(t=>`<div class="tile"><b>${t[0]}</b><span>${t[1]}</span></div>`).join('');
 // leaderboard
 $('sqSort').innerHTML=SORTS.map(s=>`<button data-sqs="${s[0]}" aria-pressed="${SQ.sort===s[0]}">${s[1]}</button>`).join('');
 const key=SORTS.find(s=>s[0]===SQ.sort)[2];const L=[...M].sort((a,b)=>key(b)-key(a)||b.allPts-a.allPts);
 const plus=n=>n>0?'+'+n:String(n);
 $('sqTable').dataset.sort=SQ.sort;
 $('sqTable').innerHTML=`<thead><tr><th class="n">#</th><th>Member</th><th class="n">This week</th><th class="n">30 days</th><th class="n">All time</th><th class="n">Roadmap</th><th class="n">Streak</th><th class="n">Contest</th></tr></thead><tbody>`+
 L.map((m,k)=>`<tr class="${m.username===SQ.me?'me':''}"><td class="n"><span class="rank">${k+1}</span></td>
 <td><div class="who" data-sqm="${esc(m.username)}" role="button" tabindex="0">${av(m)}<div><b>${esc(m.name)}</b>${m.username===SQ.me?' <span class="chip b">you</span>':''}<br><span class="small mut">@${esc(m.username)}</span>${m.error?`<div class="err">Last update failed: ${esc(m.error)}</div>`:''}</div></div></td>
 <td class="n"><b>${m.wk.pts} pts</b><br><span class="small mut">${plus(m.wk.all)} solved</span></td>
 <td class="n"><b>${m.mo.pts} pts</b><br><span class="small mut">${plus(m.mo.all)} solved</span></td>
 <td class="n"><b>${m.total.all}</b><div class="ebar" style="margin-left:auto" title="${m.total.E} Easy, ${m.total.M} Medium, ${m.total.H} Hard">${['E','M','H'].map(d=>m.total[d]?`<i style="flex:${m.total[d]};background:var(--${d.toLowerCase()})"></i>`:'').join('')}</div><span class="small mut">${m.total.E} / ${m.total.M} / ${m.total.H}</span></td>
 <td class="n"><b>${m.roadN}</b><span class="small mut">/500</span>${started()?`<br><span class="small ${m.roadN>=exp?'':'mut'}">${m.roadN>=exp?'on pace':(exp-m.roadN)+' behind'}</span>`:''}</td>
 <td class="n">${m.streak?`<b>${m.streak}</b> d`:'<span class="mut">0</span>'}<br><span class="small mut">best ${m.maxStreak||0}</span></td>
 <td class="n">${m.rating?`<b>${m.rating}</b><br><span class="small mut">${m.contests} contests</span>`:'<span class="mut">–</span>'}</td></tr>`).join('')+'</tbody>';
 // race
 const R=[...M].sort((a,b)=>b.roadN-a.roadN);const rmax=Math.max(exp,...R.map(m=>m.roadN),10);const scale=Math.min(500,Math.ceil(rmax*1.15/10)*10);
 $('sqRace').innerHTML=R.map(m=>`<div class="race"><span style="display:flex;gap:6px;align-items:center">${av(m,'')}<span>${esc(m.name)}</span></span><div class="tr" title="${m.roadN} of 500"><i style="width:${m.roadN/scale*100}%;background:${m.col}"></i>${started()?`<u style="left:${exp/scale*100}%" title="Plan: ${exp}"></u>`:''}</div><span class="mono small" style="text-align:right">${m.roadN}</span></div>`).join('')+
  `<p class="small mut" style="margin-top:8px">Scale 0 to ${scale}. ${started()?`Plan by today: ${exp} (week ${curWeek()}).`:'The plan line appears once the plan starts on 7 December.'} Problems solved before someone joined only count if they list them under “backfill” in friends.json.</p>`;
 drawHist();
 // weekly matrix
 if(SQ.wk==null)SQ.wk=started()?curWeek():1;const w=SQ.wk;const ps=WK[w];
 $('sqWkTitle').innerHTML=`Week ${w}: ${esc(WEEKMETA[w][0])} <span class="row" style="display:inline-flex;margin-left:8px;vertical-align:middle"><button data-sqw="-1" aria-label="Previous week" ${w<=1?'disabled':''}>◀</button><button data-sqw="1" aria-label="Next week" ${w>=30?'disabled':''}>▶</button></span>`;
 $('sqWkNote').textContent=`${fmt(weekStart(w))} – ${fmt(addDays(weekStart(w),6))} · ${ps.length} problems${started()&&w===curWeek()?' · this week':''}. A tick means LeetCode shows it accepted.`;
 $('sqWk').innerHTML=`<thead><tr><th class="ti">Problem</th>${M.map(m=>`<th title="${esc(m.name)}">${av(m)}</th>`).join('')}<th class="n">Done</th></tr></thead><tbody>`+
  ps.map(p=>{const who=M.filter(m=>m.solved[p.slug]);return `<tr><td class="ti"><a href="https://leetcode.com/problems/${p.slug}/" target="_blank" rel="noopener">${esc(p.title)}</a> <span class="d d${p.d}">${p.d}</span>${p.f.includes('s')?' <span class="chip">stretch</span>':''}</td>${M.map(m=>m.solved[p.slug]?`<td class="y" title="${esc(m.name)}: solved">✓</td>`:`<td class="no" title="${esc(m.name)}: not yet">·</td>`).join('')}<td class="n mono">${who.length}/${M.length}</td></tr>`}).join('')+
  `<tr><td class="ti"><b>Week total</b></td>${M.map(m=>`<td class="mono"><b>${ps.filter(p=>m.solved[p.slug]).length}</b></td>`).join('')}<td></td></tr></tbody>`;
 // feed
 const F=M.flatMap(m=>(m.feed||[]).map(f=>[f[0],f[1],f[2],m])).sort((a,b)=>b[0]-a[0]).slice(0,15);
 $('sqFeed').innerHTML=F.length?F.map(([ts,slug,title,m])=>{const p=PSET[slug];return `<div class="feed">${av(m)}<div><b>${esc(m.name)}</b> solved <a href="https://leetcode.com/problems/${esc(slug)}/" target="_blank" rel="noopener">${esc(title)}</a>${p?` <span class="d d${p.d}">${p.d}</span> <a class="chip b" href="#m${monthOf(p.w).n}" data-wk="${p.w}">week ${p.w}</a>`:''}</div><span class="small mut" style="white-space:nowrap">${ago(ts)}</span></div>`}).join(''):'<p class="mut">Nothing yet. Accepted solutions show up here within about 2 hours.</p>';
 // member detail
 if(!SQ.sel||!M.find(m=>m.username===SQ.sel))SQ.sel=(me||L[0]).username;memberRender(M.find(m=>m.username===SQ.sel));
 // badges on roadmap rows
 document.querySelectorAll('[data-sqb]').forEach(el=>{const who=M.filter(m=>m.solved[el.dataset.sqb]);el.innerHTML=who.slice(0,6).map(m=>`<span title="${esc(m.name)} solved this">${av(m)}</span>`).join('')+(who.length>6?`<span class="small mut">+${who.length-6}</span>`:'')});
 $('syncMsg').textContent=me?'':'Pick who you are on the Squad tab first.';
 todayRender();hdrRender();
}
function memberRender(m){
 const days=182;const now=Math.floor(Date.now()/864e5);const cal=m.calendar||{};const byDay={};for(const k in cal)byDay[Math.floor(+k/86400)]=(byDay[Math.floor(+k/86400)]||0)+cal[k];
 const startDay=now-days-((new Date((now-days)*864e5).getUTCDay()+6)%7);let cells='';for(let d=startDay;d<=now;d++){const c=byDay[d]||0;const lv=c?Math.min(4,Math.ceil(c/2)):0;cells+=`<i title="${new Date(d*864e5).toISOString().slice(0,10)}: ${c} submissions" style="${lv?`background:color-mix(in srgb,var(--co) ${20+lv*20}%,var(--zone2))`:''}"></i>`}
 const byMonth=MONTHS.map(mo=>{const ps=P.filter(p=>p.w>=mo.w[0]&&p.w<=mo.w[1]);const s=ps.filter(p=>m.solved[p.slug]).length;return `<div class="wk"><a href="#m${mo.n}" style="color:inherit;text-decoration:none">Month ${mo.n}: ${esc(mo.title)}</a><div class="bar"><i style="width:${s/ps.length*100}%;background:${m.col}"></i></div><span class="mono small" style="text-align:right">${s}/${ps.length}</span></div>`}).join('');
 $('sqMember').innerHTML=`<div class="row" style="gap:12px">${av(m)}<div><h3>${esc(m.name)}</h3><a class="small" href="https://leetcode.com/u/${encodeURIComponent(m.username)}/" target="_blank" rel="noopener">@${esc(m.username)} on LeetCode</a>${m.ranking?` <span class="small mut">· global rank ${m.ranking.toLocaleString('en')}</span>`:''}</div></div>
 ${m.error?`<p class="err">Last update failed: ${esc(m.error)}</p>`:''}
 <div class="tiles" style="margin-top:12px;grid-template-columns:repeat(4,minmax(0,1fr))">${[[m.total.all,'solved'],[m.total.E,'Easy'],[m.total.M,'Medium'],[m.total.H,'Hard'],[m.roadN,'roadmap'],[m.streak||0,'day streak'],[m.activeDays||0,'active days (year)'],[m.rating||'–','contest rating']].map(t=>`<div class="tile"><b>${t[0]}</b><span>${t[1]}</span></div>`).join('')}</div>
 <h4 style="margin:16px 0 6px">Last 6 months of submissions</h4><div class="heat" role="img" aria-label="Submission calendar">${cells}</div>
 <h4 style="margin:16px 0 6px">Roadmap by month</h4>${byMonth}
 <p class="small mut" style="margin-top:10px">Tracked since ${esc(m.since||'–')}. Click another name in the leaderboard to switch.</p>`}
function drawHist(){const svg=$('sqHist'),M=SQ.data.members;const W=svg.clientWidth,H=svg.clientHeight;if(!W)return;
 const dates=[...new Set(M.flatMap(m=>(m.history||[]).map(r=>r[0])))].sort();
 $('sqHistLeg').innerHTML=`<span class="row" style="gap:4px;margin-right:8px"><button data-sqh="gain" aria-pressed="${SQ.hmode==='gain'}" style="min-height:30px;padding:2px 10px;font-size:13px">Gained</button><button data-sqh="total" aria-pressed="${SQ.hmode==='total'}" style="min-height:30px;padding:2px 10px;font-size:13px">Total</button></span>`+M.map(m=>`<span><i style="background:${m.col};height:3px"></i>${esc(m.name)}</span>`).join('');
 $('sqHistNote').textContent=SQ.hmode==='gain'?'Problems gained since each person was first tracked, from the daily snapshots.':'All LeetCode problems solved, from the daily snapshots.';
 if(dates.length<2){svg.innerHTML=`<text x="${W/2}" y="${H/2}" text-anchor="middle">The chart fills in after the second day of snapshots.</text>`;return}
 const val=(m,r)=>SQ.hmode==='gain'?r[1]-m.history[0][1]:r[1];
 const all=M.flatMap(m=>(m.history||[]).map(r=>val(m,r)));let lo=Math.min(0,...all),hi=Math.max(...all,5);if(SQ.hmode==='total'){lo=Math.max(0,Math.floor(Math.min(...all)*0.9))}
 const pl=40,pr=12,pt=12,pb=26;const x=i=>pl+(W-pl-pr)*i/(dates.length-1);const y=v=>pt+(H-pt-pb)*(1-(v-lo)/((hi-lo)||1));const di=Object.fromEntries(dates.map((d,i)=>[d,i]));
 let g='';const ticks=5;for(let k=0;k<=ticks;k++){const v=Math.round(lo+(hi-lo)*k/ticks);g+=`<line x1="${pl}" x2="${W-pr}" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)" stroke-width="1"/><text x="${pl-6}" y="${y(v)+4}" text-anchor="end">${v}</text>`}
 const step=Math.max(1,Math.ceil(dates.length/6));dates.forEach((d,i)=>{if(i%step===0||i===dates.length-1)g+=`<text x="${x(i)}" y="${H-6}" text-anchor="middle">${fmt(parse(d))}</text>`});
 M.forEach(m=>{const h=m.history||[];if(!h.length)return;const pts=h.map(r=>`${x(di[r[0]]).toFixed(1)},${y(val(m,r)).toFixed(1)}`).join(' ');g+=`<polyline points="${pts}" fill="none" stroke="${m.col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`});
 g+=`<line id="sqX" y1="${pt}" y2="${H-pb}" stroke="var(--mut)" stroke-width="1" visibility="hidden"/><g id="sqDots"></g><rect x="${pl}" y="0" width="${W-pl-pr}" height="${H}" fill="transparent" id="sqHit"/>`;
 svg.innerHTML=g;const tip=$('sqTip');
 const hit=$('sqHit');const move=ev=>{const r=svg.getBoundingClientRect();const i=Math.max(0,Math.min(dates.length-1,Math.round((ev.clientX-r.left-pl)/((W-pl-pr)/(dates.length-1)))));const d=dates[i];
  const rows=M.map(m=>{const row=(m.history||[]).find(q=>q[0]===d);return row?[m,val(m,row)]:null}).filter(Boolean).sort((a,b)=>b[1]-a[1]);
  const X=$('sqX');X.setAttribute('x1',x(i));X.setAttribute('x2',x(i));X.setAttribute('visibility','visible');
  $('sqDots').innerHTML=rows.map(([m,v])=>`<circle cx="${x(i)}" cy="${y(v)}" r="4.5" fill="${m.col}" stroke="var(--bg)" stroke-width="2"/>`).join('');
  tip.hidden=false;tip.innerHTML=`<b>${fmt(parse(d))}</b>`+rows.map(([m,v])=>`<div class="r"><span><span class="sw" style="background:${m.col}"></span> ${esc(m.name)}</span><span class="mono">${SQ.hmode==='gain'&&v>0?'+':''}${v}</span></div>`).join('');
  const tx=x(i)+14+170>W?x(i)-14-tip.offsetWidth:x(i)+14;tip.style.left=tx+'px';tip.style.top='10px'};
 hit.addEventListener('pointermove',move);hit.addEventListener('pointerleave',()=>{tip.hidden=true;$('sqX').setAttribute('visibility','hidden');$('sqDots').innerHTML=''})}
async function sqLoad(){try{const r=await fetch('data/squad.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)throw 0;SQ.data=prep(await r.json())}catch(e){SQ.data=SQ.data||null}sqRender()}
document.addEventListener('click',e=>{
 const s=e.target.closest('[data-sqs]');if(s){SQ.sort=s.dataset.sqs;sqRender();return}
 const m=e.target.closest('[data-sqm]');if(m){SQ.sel=m.dataset.sqm;memberRender(SQ.data.members.find(x=>x.username===SQ.sel));$('sqMember').scrollIntoView({behavior:'smooth',block:'nearest'});return}
 const w=e.target.closest('[data-sqw]');if(w){SQ.wk=Math.max(1,Math.min(30,SQ.wk+ +w.dataset.sqw));sqRender();return}
 const h=e.target.closest('[data-sqh]');if(h){SQ.hmode=h.dataset.sqh;drawHist();return}
});
document.addEventListener('keydown',e=>{const m=e.target.closest&&e.target.closest('[data-sqm]');if(m&&(e.key==='Enter'||e.key===' ')){e.preventDefault();m.click()}});
$('sqMe').addEventListener('change',e=>{SQ.me=e.target.value;try{localStorage.setItem('squadMe',SQ.me)}catch(_){}if(SQ.me)SQ.sel=SQ.me;sqRender()});
$('syncGo').onclick=()=>{const me=SQ.data&&SQ.data.members.find(m=>m.username===SQ.me);if(!me){$('syncMsg').textContent='Pick who you are on the Squad tab first.';return}
 let n=0;for(const slug of me.road){const x=S.p[slug]||{};if(SOLVED.includes(x.s))continue;const ts=me.solved[slug][0];x.s='alone';x.d=ts?ymd(new Date(ts*1000)):ymd(today());x.ok=0;x.st=1;x.due=ymd(addDays(today(),3));S.p[slug]=x;n++}
 save();refresh();$('syncMsg').textContent=n?`Marked ${n} problem${n>1?'s':''} as “Solved alone”. Change any you solved with a hint or the editorial.`:'Already up to date.'};
window.addEventListener('resize',()=>{if(SQ.data)drawHist()});
window.addEventListener('hashchange',()=>{if(location.hash==='#squad'||location.hash===''||location.hash==='#')setTimeout(()=>SQ.data&&drawHist(),0)});
sqLoad();setInterval(sqLoad,10*60*1000);
// ================= TODAY (home page) =================
const skipped=()=>{try{return localStorage.getItem('squadSkip')==='1'}catch(e){return false}};
const meMember=()=>SQ.data&&SQ.data.members.find(m=>m.username===SQ.me);
const startOfToday=()=>today().getTime()/1000;
const solvedByMe=(p,me)=>isSub(p)||!!(me&&me.solved[p.slug]);
const solvedToday=(p,me)=>{const x=st(p.slug);if(SOLVED.includes(x.s)&&x.d===ymd(today()))return true;const s=me&&me.solved[p.slug];return !!(s&&s[0]>=startOfToday())};
const DIFFW={E:'Easy',M:'Medium',H:'Hard'};
function greet(){const h=new Date().getHours();return h<5?'Up late':h<12?'Good morning':h<18?'Good afternoon':'Good evening'}
function hdrRender(){const me=meMember();const el=$('hdrMe');if(!el)return;
 if(!me){el.innerHTML=SQ.data&&SQ.data.members.length?`<a class="btn" href="#today" style="background:#fff;color:#1240e0;border-color:#fff">Pick your name</a>`:'';return}
 el.innerHTML=`${av(me)}<div><b>${esc(me.name)}</b><span class="s">${me.streak?me.streak+'-day streak · ':''}${me.roadN} roadmap solved</span></div>`}
function todayRender(){
 const D=SQ.data,M=D&&D.members||[];const me=meMember();
 // welcome
 if(!me&&!skipped()){
  $('tdWelcome').innerHTML=`<div class="panel" style="padding:24px">
  <h2>Welcome to ${esc((D&&D.squadName)||'the squad')} 👋</h2>
  <p class="lead">We're solving the same 500 LeetCode problems over 7 months, a few each day, and cheering each other on.</p>
  ${M.length?`<h3 style="margin-top:18px">Who are you?</h3><p class="small mut">Pick your name so this page can show your plan. You can change it any time.</p>
  <div class="pick">${M.map(m=>`<button data-pickme="${esc(m.username)}">${av(m)}<span>${esc(m.name)}</span></button>`).join('')}</div>
  <p class="small" style="margin-top:12px"><a href="#today" data-skipme="1">I'm just looking</a> · Not on the list? Ask the person who runs the site to add your LeetCode username.</p>`:''}
  <div class="howto"><div><b>1. Solve today's problems</b><span class="small">This page lists 2 to 3 problems a day. Click “Open on LeetCode” and solve them there.</span></div>
  <div><b>2. Your progress updates itself</b><span class="small">The site checks everyone's public LeetCode profile every 2 hours. No need to log anything.</span></div>
  <div><b>3. Keep up with friends</b><span class="small">See who's ahead on the Squad page, and help each other on the problems you've already solved.</span></div></div></div>`;
  $('tdMain').innerHTML='';return}
 $('tdWelcome').innerHTML='';
 const cw=started()?curWeek():1;const wk=WK[cw];const goal=Math.ceil(wk.length/7);
 const pool=P.filter(p=>p.w<=cw);
 const doneT=pool.filter(p=>solvedToday(p,me));
 const next=pool.filter(p=>!solvedByMe(p,me));
 const list=doneT.concat(next.slice(0,Math.max(0,goal-doneT.length)));
 const extra=doneT.length>=goal&&next.length?next[0]:null;
 const myRoad=P.filter(p=>solvedByMe(p,me)).length;const exp=expectedToday();
 const wkDone=wk.filter(p=>solvedByMe(p,me)).length;const pct=wkDone/wk.length;
 const behind=started()?exp-myRoad:0;const catchUp=next.filter(p=>p.w<cw).length;
 const name=me?esc(me.name.split(' ')[0]):'there';
 const status=!started()?`The plan starts on <b>Monday 7 December</b>. Want a head start? Here's where week 1 begins.`
  :behind>0?`Week ${cw} of 30: <b>${esc(WEEKMETA[cw][0])}</b>. You're ${behind} problem${behind>1?'s':''} behind the plan. The list below starts with what you missed.`
  :`Week ${cw} of 30: <b>${esc(WEEKMETA[cw][0])}</b>. You're on pace. Nice work.`;
 const whoSolved=p=>M.filter(m=>m.solved&&m.solved[p.slug]&&m!==me);
 const todoRow=(p,i)=>{const d=solvedToday(p,me)||solvedByMe(p,me);const w=whoSolved(p);
  return `<div class="todo${d?' done':''}"><span class="num">${d?'✓':i+1}</span><div><a class="tt" href="https://leetcode.com/problems/${p.slug}/" target="_blank" rel="noopener" style="color:inherit;text-decoration:none">${esc(p.title)}</a>
  <div class="small mut" style="margin-top:3px"><span class="d d${p.d}">${DIFFW[p.d]}</span> · ${esc(p.pat)}${p.w<cw?` · <span class="pill bad">from week ${p.w}</span>`:''}</div>
  ${w.length?`<div class="small mut" style="margin-top:6px;display:flex;gap:6px;align-items:center">${w.slice(0,4).map(m=>av(m)).join('')} <span>${w.length===1?esc(w[0].name)+' solved this. Ask them for a hint.':w.length+' friends solved this'}</span></div>`:''}</div>
  <div class="acts">${d?'<span class="pill ok">Done</span>':`<a class="btn go" href="https://leetcode.com/problems/${p.slug}/" target="_blank" rel="noopener">Open on LeetCode ↗</a><button data-donetoday="${p.slug}" title="Mark it solved now. LeetCode will confirm it within 2 hours.">I solved it</button>`}</div></div>`};
 const C=2*Math.PI*40;const anyToday=doneT.length>0||!!(me&&(me.feed||[]).some(f=>f[0]>=startOfToday()));
 const todayFeed=M.flatMap(m=>(m.feed||[]).filter(f=>f[0]>=startOfToday()).map(f=>m));const cnt={};todayFeed.forEach(m=>cnt[m.username]=(cnt[m.username]||0)+1);
 const top3=[...M].sort((a,b)=>b.wk.pts-a.wk.pts).slice(0,3);const myRank=me?[...M].sort((a,b)=>b.wk.pts-a.wk.pts).indexOf(me)+1:0;
 $('tdMain').innerHTML=`<div class="hero">
  <div class="hello"><p class="small mut" style="margin:0">${new Date().toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'})}</p><h2>${greet()}${me?', '+name:''}</h2><p class="lead">${status}</p>
  ${me?'':'<p class="small"><a href="#today" data-unskip="1">Pick your name</a> to see your own progress and the squad.</p>'}</div>
  <div class="panel ring"><svg viewBox="0 0 100 100" role="img" aria-label="${wkDone} of ${wk.length} done this week"><circle cx="50" cy="50" r="40" fill="none" stroke="var(--zone2)" stroke-width="10"/>${pct>0?`<circle cx="50" cy="50" r="40" fill="none" stroke="var(--co)" stroke-width="10" stroke-linecap="round" stroke-dasharray="${C*pct} ${C}" transform="rotate(-90 50 50)"/>`:''}<text x="50" y="56" text-anchor="middle" style="font:600 22px 'Space Grotesk',sans-serif;fill:var(--ink)">${wkDone}/${wk.length}</text></svg>
  <div><b style="font:600 20px 'Space Grotesk',sans-serif">Week ${cw} progress</b><p class="small" style="margin:4px 0">${myRoad} of 500 roadmap problems solved${started()?`, plan says ${exp} by today`:''}.</p>
  ${me?`<p class="small" style="margin:0">${me.streak?`🔥 ${me.streak}-day streak${anyToday?'':'. Solve one today to keep it'}`:(anyToday?'Streak starts today':'Solve one today to start a streak')}${myRank?` · #${myRank} in the squad this week`:''}</p>`:''}</div></div>
 </div>
 <div class="grid g2 wide sec">
  <div class="plain"><div class="row" style="justify-content:space-between"><h3>Today's problems</h3><span class="small mut">Goal: ${goal} a day</span></div>
   ${list.length?list.map(todoRow).join(''):'<p class="lead" style="margin-top:12px">🎉 You have finished every problem up to this week. Look ahead in the Roadmap, or re-solve an old one from My progress.</p>'}
   ${extra?`<p class="small" style="margin-top:12px">🎉 Goal reached for today. Feeling good? Next up: <a href="https://leetcode.com/problems/${extra.slug}/" target="_blank" rel="noopener">${esc(extra.title)}</a>.</p>`:''}
   <p class="small mut" style="margin-top:10px">Stuck for more than 20 minutes? Read the <a href="#method">How to study</a> page, or watch the idea animated in the <a href="#lab">Visual lab</a>.${catchUp>goal?` You have ${catchUp} problems from earlier weeks to catch up on.`:''}</p></div>
  <div class="plain"><h3>Squad today</h3>
   ${M.length?(Object.keys(cnt).length?M.filter(m=>cnt[m.username]).sort((a,b)=>cnt[b.username]-cnt[a.username]).map(m=>`<div class="feed" style="grid-template-columns:auto minmax(0,1fr)">${av(m)}<span><b>${esc(m.name)}</b> solved ${cnt[m.username]} today</span></div>`).join(''):'<p class="mut small">Nobody has solved anything today yet. Be the first!</p>')
   +`<h4 style="margin:18px 0 6px">Top this week</h4>${top3.map((m,i)=>`<div class="feed" style="grid-template-columns:1.5em auto minmax(0,1fr) auto"><span class="rank" style="font-size:16px">${i+1}</span>${av(m)}<b>${esc(m.name)}</b><span class="small mono">${m.wk.pts} pts</span></div>`).join('')}<p style="margin-top:12px"><a class="btn" href="#squad">See the full leaderboard</a></p>`
   :'<p class="mut small">No squad data yet. Once the site owner adds usernames, friends show up here.</p>'}
   ${me?`<p class="small mut" style="margin-top:14px">Not ${esc(me.name)}? <a href="#today" data-unskip="1">Switch</a></p>`:''}</div>
 </div>`}
document.addEventListener('click',e=>{
 const pk=e.target.closest('[data-pickme]');if(pk){SQ.me=pk.dataset.pickme;SQ.sel=SQ.me;try{localStorage.setItem('squadMe',SQ.me);localStorage.removeItem('squadSkip')}catch(_){}sqRender();window.scrollTo(0,0);return}
 const sk=e.target.closest('[data-skipme]');if(sk){e.preventDefault();try{localStorage.setItem('squadSkip','1')}catch(_){}todayRender();return}
 const us=e.target.closest('[data-unskip]');if(us){e.preventDefault();SQ.me='';try{localStorage.removeItem('squadMe');localStorage.removeItem('squadSkip')}catch(_){}sqRender();window.scrollTo(0,0);return}
 const dt=e.target.closest('[data-donetoday]');if(dt){setStatus(dt.dataset.donetoday,'alone');todayRender();return}
});
