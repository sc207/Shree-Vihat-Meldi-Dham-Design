/* ================= v12 (27 Nov 2026): every page checked against the live panel (development, 24 Nov) =================
   Adds the screens and dialogs the live panel has and the design lacked, and the rev 5 layout (day strip with that day's
   counts, sticky status column, filter count, day rings). Sample data only. Wording from the live panel's strings where it exists. */
Object.assign(IC,{
 globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
 key:'<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/>',
 shield:'<path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
 hist:'<path d="M4 12a8 8 0 1 0 2.3-5.6L4 8.7"/><path d="M4 4v4.7h4.7M12 8v4l3 2"/>',
 link:'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.2 1.2"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.2-1.2"/>',
 cam:'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 arch:'<path d="M4 5h16v4H4zM5 9v10h14V9M10 13h4"/>',
 users:'<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.4 2.6-5.5 6-5.5s6 2.1 6 5.5M16 6.5a3 3 0 0 1 0 5.5M18 14.8c2 .6 3.2 2.4 3.2 5.2"/>',
 grp:'<path d="M12 20s-6-5.2-6-10a6 6 0 0 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="10" r="2.5"/>',
 wifi:'<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r=".8"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 upl:'<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>',
 img:'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-8 8"/>',
 info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 eye:'<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 cols:'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M15 4v16"/>',
 refresh:'<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4"/>',
 map:'<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 phone:'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>'});
const X=(t,c)=>`<div class="card"><div class="ch"><h5>${t}</h5>${c&&c.r?c.r:''}</div>${c&&c.b!=null?c.b:c||''}</div>`;
const XC=(t,r,b)=>`<div class="card"><div class="ch"><h5>${t}</h5>${r||''}</div>${b}</div>`;
const XT=(cols,rows)=>`<div class="tblw"><table><thead><tr>${cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(c=>`<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const XP=(t,k)=>`<span class="pill ${k||''}"><i></i>${t}</span>`;
const XB=(t,k,a,ex)=>`<button class="btn ${k||'out'} sm" data-a="${a||'toast'}" ${ex||''}>${t}</button>`;
const XF=(l,c,h)=>`<label class="fl">${l}${c}${h?`<small class="note">${h}</small>`:''}</label>`;
const XI=(v,ph)=>`<input class="inp" ${v!=null?`value="${v}"`:''} ${ph?`placeholder="${ph}"`:''}>`;
const XSW=(on,lab)=>`<button class="sw" role="switch" aria-checked="${!!on}" aria-label="${lab||''}" data-a="toast" data-m="ડિઝાઇન: ફેરફાર ખાતરી પછી જ"></button>`;
const XN=(t,k)=>`<div class="x12n ${k||''}">${ic('info')}<span>${t}</span></div>`;
const XTabs=(T,cur,a)=>`<div class="tabs">${T.map(t=>`<button class="tab ${cur===t[0]?'on':''}" data-a="${a}" data-v="${t[0]}">${t[1]}</button>`).join('')}</div>`;
const XSB=(...b)=>`<div class="sbtns">${b.join('')}</div>`;

/* ---------- 01 · login: first sign-in steps the live panel has ---------- */
window.X12L={
 pwchange:()=>`<h3>નવો પાસવર્ડ નક્કી કરો</h3><p>સુપર એડમિને આપેલો કામચલાઉ પાસવર્ડ પહેલા લૉગિન પછી બદલવો ફરજિયાત છે. ઓછામાં ઓછા ૮ અક્ષર.</p>
  <label class="fl">હાલનો (કામચલાઉ) પાસવર્ડ<input class="inp" type="password" value="xxxxxxxx"></label><label class="fl">નવો પાસવર્ડ<input class="inp" type="password" value="xxxxxxxxxx"></label><label class="fl">નવો પાસવર્ડ ફરી લખો<input class="inp" type="password"></label>
  <button class="btn pri" data-a="toast" data-m="પાસવર્ડ બદલાયો">પાસવર્ડ બદલો</button><p class="lgfoot">આ ખાનગી વ્યવસ્થાપન ક્ષેત્ર છે. દરેક કાર્ય ઓડિટ ઇતિહાસમાં નોંધાય છે.</p>`,
 enrol:()=>`<h3>બે-પગલાંની ચકાસણી ચાલુ કરો</h3><ol class="x12ol"><li>ઓથેન્ટિકેટર એપ (જેમ કે Google Authenticator) ખોલો.</li><li>“ગુપ્ત કી દાખલ કરો” પસંદ કરી નીચેની કી લખો.</li><li>એપમાં દેખાતો ૬ અંકનો કોડ અહીં લખો.</li></ol>
  <div class="fl">ગુપ્ત કી<div class="x12key">JBSW Y3DP EHPK 3PXP<button class="lk" data-a="toast" data-m="કી નકલ થઈ">નકલ</button></div></div><input class="inp otp" inputmode="numeric" maxlength="6" placeholder="••••••" aria-label="ઓથેન્ટિકેટર ઍપનો ૬ અંકનો કોડ"><button class="btn pri" data-a="toast" data-m="ચાલુ થયું">ચાલુ કરો</button>`,
 codes:()=>`<h3>રિકવરી કોડ સાચવો</h3><div class="x12n w">${ic('alert')}<span>આ ૮ કોડ ફક્ત હમણાં જ દેખાય છે. દરેક કોડ ફક્ત એક જ વાર વાપરી શકાય. તેને સુરક્ષિત જગ્યાએ લખી રાખો.</span></div>
  <ul class="x12codes">${['4k7m-2qhd','9tpw-x3ae','b6nr-8zkc','q2fy-5mvu','h8ja-3cte','w5ux-7rgb','m3zd-9kqp','e7vc-4nhy'].map(c=>`<li>${c}</li>`).join('')}</ul><button class="btn pri" data-a="toast" data-m="આગળ વધો">મેં સાચવી લીધા છે</button>`};

/* ---------- 02 · dashboard: «ઝડપી કામ» and a search box, as in the live panel ---------- */
const scrDash12=scrDash;
scrDash=function(){let h=scrDash12();if(isMob())return h;
 const q=`<div class="card"><div class="ch"><h5>ઝડપી કામ</h5></div><div class="x12qa"><button data-a="nav" data-s="pad">${ic('plus')}<span>પધરામણીની વિનંતી નોંધો</span></button><button data-a="nav" data-s="dev">${ic('users')}<span>ભક્ત યાદી ખોલો</span></button><button data-a="nav" data-s="inv">${ic('send')}<span>નિમંત્રણ ઝુંબેશ ખોલો</span></button><button data-a="nav" data-s="search">${ic('search')}<span>બધા વિભાગમાં શોધો</span></button></div></div>`;
 const k=h.indexOf('<div class="card"><div class="ch"><h5>તૈયારીના તબક્કા');return k>0?h.slice(0,k)+q+h.slice(k):h+q};

/* ---------- 04 · registrations: rev 5 day strip with that day's counts; sticky status; filter count; bulk seva ---------- */
function x12DayStrip(){const d0=S.qday;const D=DAYS.map(d=>d[0]);const base=S.people.filter(p=>p.st!=='cancelled');
 const box=d=>{const L=base.filter(p=>p.avail[d]);const a=L.filter(p=>p.st==='accepted').length,n=L.filter(p=>p.st==='new').length;const mx=Math.max(1,...D.map(x=>base.filter(p=>p.avail[x]).length));
  return `<button class="x12d ${d0===d?'on':''}" data-a="qday" data-v="${d}"><span class="h"><b>${g(d)} ફેબ્રુ.</b><small>${DW[d][1]}</small><em>${g(L.length)} જણ</em></span><span class="bar"><i style="width:${a/mx*100}%"></i><i class="n" style="width:${n/mx*100}%"></i></span><span class="s">સ્વીકારી <b>${g(a)}</b> · નવી <b>${g(n)}</b></span></button>`};
 return `<div class="x12ds"><button class="x12d all ${!d0?'on':''}" data-a="qday" data-v="0"><span class="h"><b>બધા દિવસ</b></span><span class="s">કુલ <b>${g(base.length)}</b></span></button>${D.map(box).join('')}</div>`}
const scrRegs12=scrRegs;
scrRegs=function(){let h=scrRegs12();
 h=h.replace(/<div class="dsel">[\s\S]*?<\/div>/,x12DayStrip());
 if(!isMob()&&S.q==='new'&&S.picked.length)h=h.replace('data-a="bulkAccept">સ્વીકારો</button>','data-a="bulkAccept">સ્વીકારો</button><button class="btn" data-a="sheetX" data-v="bulkSeva">સેવા ફાળવો</button><button class="btn" data-a="toast" data-m="CSV ડાઉનલોડ શરૂ">CSV</button>');
 return h};

/* ---------- 05 · registration control: the parts of «નોંધણી સ્વીકાર» the live panel has ---------- */
const scrCtrl12=scrCtrl;
scrCtrl=function(){let h=scrCtrl12();if(S.ctrlTab==='avail')return head('સ્વયંસેવક ઉપલબ્ધતા','દરેક તારીખે કેટલા સ્વયંસેવક ઉપલબ્ધ · ફક્ત જોવા માટે')+x12CtrlTabs()+x12Avail();
 const warn=XC('ચેતવણી ક્યારે બતાવવી','',`<div class="x12row"><input type="range" min="50" max="95" value="80" aria-label="ચેતવણી %" style="flex:1"><b class="num">૮૦%</b></div><p class="note">ઉપયોગ આ ટકાથી વધે ત્યારે “લગભગ પૂર્ણ” દેખાશે.</p>`);
 const ovr=XC('ચોક્કસ તારીખ માટે અલગ મર્યાદા',XB('+ નવી તારીખ ઉમેરો','out','sheetX','data-v="ovr"'),XT(['ભારતીય તારીખ','દૈનિક મર્યાદા','કારણ','સ્થિતિ'],[['૧૪/૧૨/૨૦૨૬','<span class="num">૧૫૦</span>','રવિવાર — વધુ લોકો આવશે',XP('ચાલુ','ok')]])+'<p class="note">આ તારીખે સામાન્ય દૈનિક મર્યાદાને બદલે આ મર્યાદા લાગુ થશે.</p>');
 const rec=XC('ગણતરીની ચકાસણી',XB('ચકાસણી કરો'),`<p class="note">દરેક મર્યાદાનો ઉપયોગ નોંધણીઓ સાથે ફરી ગણીને મેળવે છે. કશું બદલાતું નથી.</p>${XN('બધી ગણતરી નોંધણીઓ સાથે મેળ ખાય છે.','ok')}`);
 const hist=XC('ફેરફાર ઇતિહાસ','',XT(['સમય','કોણ','શું બદલ્યું','જૂનું → નવું'],[['૨૬/૧૧ ૧૮:૨૦','સુપર એડમિન','દૈનિક મર્યાદા','<span class="num">૯૦ → ૧૨૦</span>'],['૨૪/૧૧ ૦૯:૦૫','સુપર એડમિન','ચેતવણીની સીમા','<span class="num">૭૫% → ૮૦%</span>'],['૨૦/૧૧ ૨૧:૧૦','એડમિન','૮ ફેબ્રુ. બપોર બંધ','ખુલ્લું → બંધ']]));
 const extra=`<div class="x12g2">${warn}${rec}</div>${ovr}${hist}`;
 const k=h.indexOf('<div class="card"');return k>0?h.slice(0,k)+x12CtrlTabs()+h.slice(k)+extra:x12CtrlTabs()+h+extra};
function x12CtrlTabs(){return isMob()?'':XTabs([['main','નોંધણી સ્વીકાર'],['avail','સ્વયંસેવક ઉપલબ્ધતા']],S.ctrlTab||'main','ctrlTab')}
function x12Avail(){const D=DAYS.map(d=>d[0]);const rows=D.map(d=>{const L=S.people.filter(p=>p.st!=='cancelled'&&p.avail[d]);const c={am:0,pm:0,full:0};L.forEach(p=>c[p.avail[d]]++);return [`<b>${g(d)} ફેબ્રુ.</b> <span class="note">${DW[d][2]}</span>`,`<span class="num">${g(c.am)}</span>`,`<span class="num">${g(c.pm)}</span>`,`<span class="num">${g(c.full)}</span>`,`<b class="num">${g(L.length)}</b>`]});
 return XC('તારીખ મુજબ ઉપલબ્ધતા','',XT(['તારીખ','સવાર','બપોર','આખો દિવસ','લોકો'],rows)+'<p class="note">આખો દિવસ સવાર અને બપોર બંનેમાં ગણાય. રદ થયેલી નોંધણી ગણાતી નથી.</p>')}

/* ---------- 06 · WhatsApp: campaigns and WhatsApp groups (live tabs) ---------- */
const scrMsgs12=scrMsgs;
scrMsgs=function(){if(S.waTab==='camp')return x12WaHead()+x12Camp();if(S.waTab==='grp')return x12WaHead()+x12Groups();let h=scrMsgs12();
 return h.replace(/(<div class="tabs">(?:(?!<\/div>)[\s\S])*?data-a="wtab"(?:(?!<\/div>)[\s\S])*?)<\/div>/,(m,a)=>a+x12WaExtraTabs()+'</div>')};
function x12WaExtraTabs(){return [['camp','ઝુંબેશો'],['grp','WhatsApp ગ્રુપ']].map(t=>`<button class="tab ${S.waTab===t[0]?'on':''}" data-a="wtab" data-v="${t[0]}">${t[1]}</button>`).join('')}
function x12WaHead(){const T=[['main','મોકલનાર અને મર્યાદા'],['queue','કતાર અને ફરી પ્રયાસ'],['tpl','ટેમ્પલેટ અને પોસ્ટર'],['cons','સંમતિ નોંધ'],['log','સંદેશ સ્થિતિ'],['camp','ઝુંબેશો'],['grp','WhatsApp ગ્રુપ']];
 return head('WhatsApp સંદેશા','મોકલનાર, કતાર, ટેમ્પલેટ, સંમતિ, ઝુંબેશ અને ગ્રુપ')+`<div class="tabs x12scroll">${T.map(t=>`<button class="tab ${S.waTab===t[0]?'on':''}" data-a="wtab" data-v="${t[0]}">${t[1]}</button>`).join('')}</div>`}
function x12Camp(){const st=['ડ્રાફ્ટ','મંજૂરી બાકી','મંજૂર','ચાલુ','થોભાવેલ','પૂર્ણ','રદ'];
 const steps=['નામ','ટેમ્પલેટ અને પોસ્ટર','સંપર્ક યાદી (CSV/xlsx)','સમીક્ષા','મંજૂરી','મોકલવું'];
 const list=XC('ઝુંબેશો',XB('+ નવી ઝુંબેશ','pri'),XT(['નંબર','નામ','ટેમ્પલેટ','લોકો','સ્થિતિ',''],[['<span class="rid">WAC-000003</span>','મહોત્સવ નિમંત્રણ — ગામ ૧','festival_invite_v2','<span class="num">૧૪૨</span>',XP('મંજૂરી બાકી','warn'),'<button class="lk">ખોલો</button>'],['<span class="rid">WAC-000002</span>','સ્વયંસેવક બેઠક','volunteer_meet','<span class="num">૫૮</span>',XP('પૂર્ણ','ok'),'<button class="lk">ખોલો</button>'],['<span class="rid">WAC-000001</span>','પરીક્ષણ યાદી','festival_invite_v2','<span class="num">૩</span>',XP('રદ','mut'),'<button class="lk">ખોલો</button>']]));
 const det=XC('WAC-000003 · મહોત્સવ નિમંત્રણ — ગામ ૧',XP('મંજૂરી બાકી','warn'),`<div class="x12steps">${steps.map((s,i)=>`<span class="${i<4?'done':i===4?'cur':''}"><i>${i<4?'✓':g(i+1)}</i>${s}</span>`).join('<em></em>')}</div>
  <div class="x12k4">${[['યાદીમાં','૧૫૦'],['યોગ્ય','૧૪૨'],['સંમતિ નથી / ના પાડી','૫'],['બેવડું / ખોટો નંબર','૩']].map(x=>`<div><small>${x[0]}</small><b class="num">${g(x[1])}</b></div>`).join('')}</div>
  ${XT(['પંક્તિ','નામ','મોબાઇલ','સંમતિ','સ્થિતિ',''],[['૧','રમેશભાઈ પટેલ','૯૮••••••૧૦',XP('હા','ok'),XP('યોગ્ય','ok'),'<button class="lk">બાકાત કરો</button>'],['૨','હીનાબેન શાહ','૯૯••••••૪૪',XP('ના','bad'),XP('ના પાડી','bad'),''],['૩','કિરણ ઠાકોર','૯૭••••••૦૨','—',XP('બેવડું','warn'),'<button class="lk">ઉકેલો</button>']])}
  ${XN('મંજૂરી બીજી વ્યક્તિ આપે છે (બનાવનાર પોતે નહીં). મંજૂર થયા પછી પણ મોકલવું મર્યાદા અને ઇમરજન્સી સ્ટોપને અનુસરે છે.')}
  <div class="x12row" style="justify-content:flex-end">${XB('થોભાવો')}${XB('રદ કરો','out')}${XB('મંજૂર કરો','pri')}</div>`);
 return `<div class="x12g2 w">${list}${det}</div>`}
function x12Groups(){const S2=[['જોડાયા','ok','૧૮'],['લિંક મોકલી','info','૬'],['લિંક મોકલવાની બાકી','warn','૪'],['જોડાયા નથી','mut','૨'],['બહાર નીકળ્યા','bad','૧']];
 const list=XC('WhatsApp ગ્રુપ',XB('+ નવું WhatsApp ગ્રુપ','pri'),XT(['ગ્રુપ','હેતુ','ટીમ / સેવા','લિંક','લોકો'],[['<b>પાર્કિંગ ટીમ ૨૦૨૭</b>','ટીમ','પાર્કિંગ વ્યવસ્થા','<span class="note">chat.whatsapp.com/••••••</span> <button class="lk">પૂરી લિંક જુઓ</button>','<span class="num">૧૨</span>'],['<b>ભોજન-પ્રસાદ સેવા</b>','સેવા','ભોજન-પ્રસાદ','<span class="note">chat.whatsapp.com/••••••</span> <button class="lk">પૂરી લિંક જુઓ</button>','<span class="num">૧૯</span>'],['<b>મહોત્સવ સમાચાર</b>','સમુદાય જાહેરાત','—','<span class="note">લિંક નથી</span> <button class="lk">લિંક નાખો</button>','<span class="num">—</span>']])+'<p class="note">લિંક જોવાની નોંધ ઓડિટમાં થાય છે. લિંક reset કરવાથી જૂની મોકલેલી લિંક «જૂની» તરીકે દેખાય છે.</p>');
 const mem=XC('પાર્કિંગ ટીમ ૨૦૨૭ · લોકો','',`<div class="x12chips">${S2.map(x=>`<span class="pill ${x[1]}"><i></i>${x[0]} ${g(x[2])}</span>`).join('')}</div>${XT(['નામ','ભૂમિકા','લિંક કેવી રીતે મોકલી','સ્થિતિ'],[['અશ્વિન ચૌધરી','લીડર','ટીમ લીડરે જાતે',XP('જોડાયા','ok')],['મિતલ રાવલ','નાયબ લીડર','રૂબરૂ',XP('જોડાયા','ok')],['નિકુંજ મકવાણા','સભ્ય','મંજૂર WhatsApp સંદેશથી',XP('લિંક મોકલી','info')],['હેતલ પંચાલ','સભ્ય','—',XP('લિંક મોકલવાની બાકી','warn')]])}
  ${XN('પેનલ ગ્રુપ બનાવતી નથી, કોઈને ઉમેરતી નથી અને સંદેશ મોકલતી નથી — સ્થિતિ ફક્ત વ્યક્તિ નોંધે છે.')}`);
 return `<div class="x12g2 w">${list}${mem}</div>`}

/* ---------- 08 · Padhramni: month view, «કેલેન્ડરમાં ઉમેરો», time conflict ---------- */
const scrPad12=scrPad;
scrPad=function(){let h;if(S.padMode==='month'){const keep=S.padMode;S.padMode='list';h=scrPad12();S.padMode=keep;
  h=h.replace(/<div class="(agenda|plist|lgrid2|padlist|pgrid)"[\s\S]*$/,'');h=h+x12Month()}else h=scrPad12();
 return h.replace(/(data-a="padM" data-v="week">[\s\S]*?<\/button>)/,`$1<button class="${S.padMode==='month'?'on':''}" data-a="padM" data-v="month">${ic('cal')}મહિનો</button>`)};
function x12Month(){const days=['રવિ','સોમ','મંગળ','બુધ','ગુરુ','શુક્ર','શનિ'];const start=0;const ev={3:[['c','૧૮:૦૦ જયેશ દેસાઈ']],5:[['r','સમય નક્કી નથી · હેતલ પટેલ']],9:[['c','૧૦:૩૦ મહેશ પટેલ'],['c','૧૭:૦૦ કિરણ શાહ']],12:[['d','૧૧:૦૦ પૂજા ઠાકોર']],16:[['x','૦૯:૦૦ રાજુભાઈ']],21:[['c','૧૯:૦૦ નયના પ્રજાપતિ']],27:[['r','સમય નક્કી નથી · વિપુલ રાવલ']]};
 let cells=days.map(d=>`<div class="hd">${d}</div>`).join('');for(let i=0;i<35;i++){const n=i-start+1;const inM=n>=1&&n<=31;cells+=`<div class="${inM?'':'o'} ${n===27?'td':''}"><span class="n">${g(inM?n:n<1?30+n:n-31)}</span>${(inM&&ev[n]||[]).map(e=>`<span class="ev ${e[0]}">${e[1]}</span>`).join('')}</div>`}
 return XC('ડિસેમ્બર ૨૦૨૬',`<span class="x12row">${XB('પાછળ')}${XB('આજે')}${XB('આગળ')}</span>`,`<div class="x12cal">${cells}</div><div class="x12leg"><span class="ev c">નક્કી</span><span class="ev r">વિનંતી (સમય નક્કી નથી)</span><span class="ev d">પૂર્ણ</span><span class="ev x">રદ</span><label class="note"><input type="checkbox"> રદ થયેલી પણ બતાવો</label></div>`)}

/* ---------- 09 · devotees: archive, similar devotees, linked registrations (live) ---------- */
const scrDev12=scrDev;
scrDev=function(){let h=scrDev12();if(isMob())return h;
 const sim=XC('સરખા લાગતા ભક્તોની તપાસ',XP('૨ જોડી','warn'),XT(['ભક્ત','સરખા લાગતા','કારણ',''],[['<b>રમેશભાઈ પટેલ</b><div class="note">DEV-000012 · સાણંદ</div>','<b>રમેશ પટેલ</b><div class="note">DEV-000031 · સાણંદ</div>','એ જ મોબાઇલ','<button class="lk">ખોલો</button> · <button class="lk">આ અલગ વ્યક્તિ છે</button>'],['<b>હીનાબેન શાહ</b><div class="note">DEV-000008 · ગેપ્પરા</div>','<b>હીના શાહ</b><div class="note">DEV-000044 · ગેપ્પરા</div>','મળતું નામ','<button class="lk">ખોલો</button> · <button class="lk">આ અલગ વ્યક્તિ છે</button>']]));
 return h+sim};

/* ---------- 12 · team detail (live #/teams/<id>) ---------- */
function x12TeamDet(){const D=DAYS.map(d=>d[0]);const need=[[6,6],[6,6],[8,8],[8,8],[10,10],[10,10],[12,12]],have=[[6,5],[6,6],[6,5],[8,8],[9,7],[10,10],[8,6]];
 const grid=`<div class="tblw"><table class="x12mx"><thead><tr><th>સમય</th>${D.map(d=>`<th>${g(d)} ${DW[d][1]}</th>`).join('')}</tr></thead><tbody>${['સવાર','બપોર'].map((s,si)=>`<tr><td><b>${s}</b></td>${D.map((d,i)=>{const n=need[i][si],a=have[i][si];return `<td><span class="x12cell ${a>=n?'ok':a>=n-1?'w':'bad'}">${g(a)} / ${g(n)}</span></td>`}).join('')}</tr>`).join('')}</tbody></table></div><p class="note">«ફાળવેલા / જરૂર». «—» એટલે જરૂરિયાત હજી નક્કી નથી. ${XB('જરૂરિયાત બદલો')}</p>`;
 const lead=XC('જવાબદાર વ્યક્તિઓ',XB('બદલો'),`<div class="x12kv">${[['ટીમ મેનેજર','કિરણભાઈ પટેલ · એડમિન ખાતું'],['ટીમ લીડર','અશ્વિન ચૌધરી · SEVA-000007'],['નાયબ લીડર','મિતલ રાવલ · SEVA-000008'],['ટીમ સંયોજક','નોંધણી વ્યવસ્થાપક (ખાતું) · ફક્ત જોડાયેલી ટીમ']].map(x=>`<div><small>${x[0]}</small><b>${x[1]}</b></div>`).join('')}</div><p class="note">લીડર બનાવવાથી એડમિન પેનલમાં પ્રવેશ મળતો નથી.</p>`);
 const roster=XC('સોંપાયેલા સ્વયંસેવકો · ૪ ફેબ્રુ. સવાર',`<span class="x12row">${XB('નંબર બતાવો')}${XB('+ સ્વયંસેવક સોંપો','pri')}</span>`,XT(['નામ','નોંધણી','દિવસ','હાજરી',''],[['અશ્વિન ચૌધરી','SEVA-000007','આખો દિવસ',XP('હાજરી બાકી','mut'),'<button class="lk">બીજી ટીમમાં ખસેડો</button> · <button class="lk">સોંપણી દૂર કરો</button>'],['નિકુંજ મકવાણા','SEVA-000006','સવાર',XP('હાજરી બાકી','mut'),'<button class="lk">બીજી ટીમમાં ખસેડો</button> · <button class="lk">સોંપણી દૂર કરો</button>'],['હેતલ પંચાલ','SEVA-000005','સવાર',XP('બેવડી ફરજ','warn'),'<button class="lk">બીજી ટીમમાં ખસેડો</button> · <button class="lk">સોંપણી દૂર કરો</button>']])+'<p class="note">વ્યક્તિ દીઠ એક સમય-ગાળો એક ટીમ. અપવાદ (બેવડી ફરજ) ફક્ત કારણ સાથે. મોબાઇલ નંબર કોણે જોયા તેની નોંધ ઓડિટમાં.</p>');
 const hist=XC('ઇતિહાસ','',`<div class="x12tl">${[['૨૬/૧૧ ૧૮:૦૨','હેતલ પંચાલ સોંપ્યા · બેવડી ફરજ · કારણ: પાર્કિંગમાં ઘટ'],['૨૫/૧૧ ૧૧:૧૦','લીડર નિમ્યા: અશ્વિન ચૌધરી'],['૨૪/૧૧ ૦૯:૩૦','જરૂરિયાત નક્કી: ૪ ફેબ્રુ. સવાર ૮']].map(x=>`<div><b>${x[1]}</b><small>${x[0]} · સુપર એડમિન</small></div>`).join('')}</div>`);
 return head('પાર્કિંગ વ્યવસ્થા','ટીમ વિગત · જરૂર, જવાબદાર, સોંપણી, હાજરી, ઇતિહાસ',`${XB('<span>હાજરી શીટ છાપો</span>','out')}${XB('ટીમ બંધ કરો','out','sheetX','data-v="teamClose"')}`)
  +`<div style="text-align:left;margin:-4px 0 8px"><button class="lk" data-a="nav" data-s="teams">← ટીમ યાદી</button></div>`+XC('જરૂરી સ્વયંસેવકો','',grid)+`<div class="x12g2">${lead}${hist}</div>`+roster}
const scrTeams12=scrTeams;
scrTeams=function(){if(S.teamDet)return x12TeamDet();let h=scrTeams12();if(isMob())return h;
 const att=XC('ધ્યાન આપવા જેવી સોંપણીઓ',XP('૨','warn'),XT(['સ્વયંસેવક','ટીમ','શું થયું',''],[['કિંજલબેન શાહ · SEVA-000012','સ્વાગત','નોંધણી રદ થઈ — સોંપણી હજી ચાલુ','<button class="lk">જોયું</button>'],['હિતેશ ઠાકોર · SEVA-000011','જળ સેવા','ઉપલબ્ધતા બદલાઈ — ૬ ફેબ્રુ. હવે નથી','<button class="lk">જોયું</button>']]));
 const ov=XC('આજની હાજરી · ટીમ પ્રમાણે','<span class="note">મહોત્સવ શરૂ થાય ત્યારે</span>',XT(['ટીમ','સમય','સોંપાયેલા','હાજર','ગેરહાજર','હાજરી બાકી'],[['પાર્કિંગ વ્યવસ્થા','સવાર','૮','—','—','૮'],['ભોજન-પ્રસાદ','સવાર','૧૦','—','—','૧૦']])+'<p class="note">આજે મહોત્સવનો દિવસ નથી; પહેલો દિવસ ૨ ફેબ્રુઆરી.</p>');
 return h+`<div class="x12g2">${att}${ov}</div>`};
window.X12S={teamdet:()=>{S.teamDet=1;return x12TeamDet()}};

/* ---------- 14 · festival day: rev 5 rings per day + QR scan ---------- */
const scrFest12=scrFest;
scrFest=function(){let h=scrFest12();const D=DAYS.map(d=>d[0]);const R=[95,80,80,70,88,100,76],SH=[1,6,25,9,4,0,10];
 const rings=`<div class="x12rings">${D.map((d,i)=>`<button class="x12rg ${S.fday===d?'on':''}" data-a="fday" data-v="${d}"><small>${DW[d][1]}</small><b>${g(d)}</b><span class="ring" style="--p:${R[i]}"><span class="num">${g(R[i])}%</span></span><span class="${SH[i]?'bad':'ok'}">${SH[i]?g(SH[i])+' ખૂટે':'પૂરું'}</span></button>`).join('')}</div>`;
 return h.replace(/<div class="dsel">[\s\S]*?<\/div>/,rings)};

/* ---------- 16 · settings: settings, site status, roles (live tabs) ---------- */
const scrSets12=scrSets;
const X12SET=[['conf','સેટિંગ'],['site','વેબસાઇટ સ્થિતિ'],['roles','ભૂમિકા અને પરવાનગી']];
scrSets=function(){const T=[['users','એડમિન અને ભૂમિકા'],['sessions','લૉગિન અને સત્રો'],['audit','ઓડિટ'],['account','મારું ખાતું'],...X12SET];
 const bar=`<div class="tabs x12scroll">${T.map(t=>`<button class="tab ${S.setTab===t[0]?'on':''}" data-a="stab" data-v="${t[0]}">${t[1]}</button>`).join('')}</div>`;
 if(X12SET.some(t=>t[0]===S.setTab))return head('સેટિંગ','એડમિન, ભૂમિકા, ઓડિટ, મારું ખાતું, સેટિંગ અને વેબસાઇટ સ્થિતિ')+bar+({conf:x12Conf,site:x12Site,roles:x12Roles})[S.setTab]();
 let h=scrSets12();return h.replace(/<div class="tabs">(?:(?!<\/div>)[\s\S])*?data-a="stab"[\s\S]*?<\/div>/,bar)};
function x12Conf(){const K=[['નિમંત્રણ પછી ફોલો-અપ','નિમંત્રણ આપ્યા પછી આટલા દિવસે ફરી સંપર્ક યાદીમાં આવે (૧–૬૦)','૩','દિવસ'],['પધરામણી સમયનો ટકરાવ','આટલી મિનિટની અંદર બીજી પધરામણી હોય તો ચેતવણી (૧–૬૦૦)','૬૦','મિનિટ'],['પધરામણી સંભવિત બેવડી વિનંતી','આટલા દિવસમાં એ જ ભક્તની બીજી વિનંતી હોય તો ચેતવણી (૧–૬૦)','૭','દિવસ'],['એક નોંધણીને વધુમાં વધુ સેવા','ખાલી રાખો તો મર્યાદા નથી (૧–૫૦)','','સેવા']];
 const k=XC('રોજિંદા કામ માટેના સામાન્ય મૂલ્યો','',K.map(x=>`<div class="x12set"><div><b>${x[0]}</b><small class="note">${x[1]}</small></div><span class="x12row"><input class="inp num" value="${x[2]}" style="width:84px" aria-label="${x[0]}"><span class="note">${x[3]}</span>${XB('સાચવો')}</span></div>`).join('')+'<p class="note">દરેક ફેરફાર જૂના → નવા મૂલ્ય સાથે ઓડિટમાં નોંધાય છે. બીજા કોઈએ હમણાં બદલ્યું હોય તો સાચવતાં પહેલાં જાણ થાય છે.</p>');
 const F=[['પૂરું નામ','હંમેશા જરૂરી',1,0],['મોબાઇલ નંબર','હંમેશા જરૂરી',1,0],['ગામ / શહેર','હંમેશા જરૂરી',1,0],['ફોટો','હંમેશા જરૂરી',1,0],['સેવાના દિવસ','હંમેશા જરૂરી',1,0],['દરેક દિવસનો સમય','શરતી (પસંદ કરેલા દિવસ માટે)',1,0],['ઉંમર','વૈકલ્પિક – છુપાવી શકાય',1,1],['સરનામું','વૈકલ્પિક – છુપાવી શકાય',0,1],['માહિતી સાચી છે – સંમતિ','સંમતિ – છુપાવી શકાતું નથી',1,0],['WhatsApp સંમતિ (વૈકલ્પિક)','સંમતિ – છુપાવી શકાતું નથી',1,0],['સેવા, ટીમ','ફૉર્મમાં નથી (સ્ટાફ ભરે)',0,0]];
 const f=XC('નોંધણી ફૉર્મમાં શું પુછાય છે','',XT(['ખાનું','પ્રકાર','ફૉર્મમાં'],F.map(x=>[`<b>${x[0]}</b>`,`<span class="note">${x[1]}</span>`,x[3]?`<span class="x12row">${XSW(x[2],x[0])}<span class="note">${x[2]?'દેખાય છે':'છુપાવેલ'}</span></span>`:(x[2]?XP('દેખાય છે','ok'):XP('ફૉર્મમાં નથી','mut'))]))+'<p class="note">ફક્ત «ઉંમર» અને «સરનામું» છુપાવી શકાય. સંમતિ અને જરૂરી ખાનાં બદલાતાં નથી.</p>');
 const more=XC('બીજા સેટિંગ ક્યાં છે','',`<div class="x12kv">${[['નોંધણીની મર્યાદા અને દિવસ','નોંધણી નિયંત્રણ'],['WhatsApp મર્યાદા અને મોડ','WhatsApp સંદેશા'],['વેબસાઇટ જાહેર/ખાનગી અને બધા ON/OFF','નિયંત્રણ કેન્દ્ર']].map(x=>`<div><small>${x[0]}</small><b>${x[1]}</b></div>`).join('')}</div>`);
 return `<div class="x12g2">${k}${more}</div>${f}`}
function x12Site(){const R=[['વેબસાઇટ','જાહેર','ok'],['સેવા નોંધણી સ્વિચ','ચાલુ','ok'],['સમારોહ પાનું','બંધ','mut'],['ઉદ્ઘાટન','બાકી','warn'],['સંમતિ લખાણ','મંજૂર · આવૃત્તિ ૩','ok']];
 const a=XC('હાલની સ્થિતિ',XP('ફક્ત જોવા માટે','info'),`<div class="x12kv">${R.map(x=>`<div><small>${x[0]}</small><b>${XP(x[1],x[2])}</b></div>`).join('')}</div><p class="note">અહીંથી કંઈ બદલાતું નથી. બદલવા: નિયંત્રણ કેન્દ્ર કે /website-control (અલગ લૉગિન).</p>`);
 const b=XC('તાજેતરના ફેરફાર','',XT(['સમય','શું','કોણ / ક્યાંથી'],[['૨૬/૧૧ ૧૯:૫૦','સેવા નોંધણી સ્વિચ ચાલુ','સુપર એડમિન · વેબસાઇટ કંટ્રોલ'],['૨૬/૧૧ ૦૧:૩૫','સેવા નોંધણી સ્વિચ બંધ','સુપર એડમિન · વેબસાઇટ કંટ્રોલ'],['૨૪/૧૧ ૧૦:૦૦','વેબસાઇટ જાહેર','સુપર એડમિન · નિયંત્રણ કેન્દ્ર']]));
 const fl=XC('સુવિધા (ફ્લેગ)','<span class="note">નામ અને ચાલુ/બંધ જ</span>',`<div class="x12chips">${[['ટીમ',1],['ભક્તો',1],['પધરામણી',1],['નિમંત્રણ',0],['WhatsApp વ્યવસ્થાપન',1],['WhatsApp ગ્રુપ',0],['સેવા નોંધણી v2',1]].map(x=>XP(x[0]+' · '+(x[1]?'ચાલુ':'બંધ'),x[1]?'ok':'mut')).join('')}</div>`);
 return `<div class="x12g2">${a}${fl}</div>${b}`}
function x12Roles(){const R=['સુપર એડમિન','એડમિન','નોંધણી વ્યવસ્થાપક','ટીમ સંયોજક','ફક્ત જોવા માટે'];const Y='<span class="x12y">✓</span>',N='<span class="x12no">—</span>',P='<span class="x12p">જોડાયેલી ટીમ</span>';
 const M=[['ડેશબોર્ડ, ઉપલબ્ધતા, કાર્યક્રમ',Y,Y,Y,Y,Y],['નોંધણી જુઓ (માસ્ક)',Y,Y,Y,N,N],['સંપર્ક / ફોટો ખોલો (ઓડિટ)',Y,Y,Y,N,N],['સ્વીકારો, રદ, સુધારો, નિકાસ, સેવા ફાળવો',Y,Y,Y,N,N],['ઓળખકાર્ડ, સંદેશ સ્થિતિ',Y,Y,Y,N,N],['અહેવાલ, એનાલિટિક્સ',Y,Y,Y,N,Y],['ક્ષમતા: તારીખ ખોલો/બંધ',Y,Y,Y,N,N],['કુલ/દૈનિક મર્યાદા, આખી નોંધણી બંધ',Y,N,N,N,N],['સેટિંગ, વેબસાઇટ સ્થિતિ',Y,Y,N,N,N],['વપરાશકર્તા, ઓડિટ, બધાં સત્રો',Y,N,N,N,N],['ભક્તો, પધરામણી, નિમંત્રણ',Y,Y,Y,N,N],['WhatsApp ઝુંબેશ મંજૂર, ટેમ્પલેટ, મોડ',Y,Y,N,N,N],['WhatsApp લાઇવ સ્વિચ',Y,N,N,N,N],['ટીમ જુઓ / સોંપણી / હાજરી',Y,Y,Y,P,N],['લીડર નિમણૂક',Y,Y,N,N,N]];
 return XC('ભૂમિકા અને પરવાનગી',XP('હંગામી — ટ્રસ્ટની અંતિમ મંજૂરી બાકી','warn'),XT(['કામ',...R],M)+'<p class="note">દરેક વિનંતી વખતે સર્વર ફરી પરવાનગી ચકાસે છે. «ફક્ત જોવા માટે» સિવાય બધાને બે-પગલાંની ચકાસણી ફરજિયાત.</p>')}

/* ---------- 17 · states: the live panel's system screens ---------- */
const scrStates12=scrStates;
scrStates=function(){let h=scrStates12();const c=(t,b)=>`<div class="card" style="display:grid;gap:10px"><div class="eyb">${t}</div>${b}</div>`;
 const add=`<div class="grid2c">`+c('સત્ર પૂરું થવાનું છે',`<b>૨ મિનિટમાં સત્ર પૂરું થશે</b><p class="note">નિષ્ક્રિય રહેવાથી ૩૦ મિનિટે સત્ર પૂરું થાય છે (વધુમાં વધુ ૮ કલાક).</p><div class="x12row">${XB('બહાર નીકળો')}${XB('ચાલુ રાખો','pri')}</div>`)
  +c('ઇન્ટરનેટ નથી',XN('ઇન્ટરનેટ જોડાણ નથી. ફેરફાર સાચવાયા નથી; જોડાણ આવે પછી ફરી પ્રયત્ન કરો.','w'))
  +c('બીજા કોઈએ બદલ્યું',XN('આ માહિતી બીજા કોઈએ હમણાં બદલી છે. પાનું ફરી લોડ કરીને જુઓ.','w')+`<div>${XB('ફરી લોડ કરો','pri')}</div>`)
  +c('સુવિધા બંધ',`<b>આ સુવિધા હાલ બંધ છે</b><p class="note">જરૂર હોય તો સુપર એડમિન નિયંત્રણ કેન્દ્રમાંથી ચાલુ કરી શકે.</p>`)
  +c('પાનું નથી',`<b>આ સરનામે કોઈ પાનું નથી</b><div>${XB('ડેશબોર્ડ પર જાઓ')}</div>`)
  +c('સચવાય છે / સચવાયું',`<div class="x12row"><span class="note">સચવાય છે…</span>${XP('સચવાયું','ok')}</div>`)+`</div>`;
 return h+add};

/* ---------- sheets (dialogs) ---------- */
Object.assign(XS,{
 bulkSeva:()=>[`<h5>પસંદ કરેલી ${g(S.picked.length||3)} નોંધણીને સેવા ફાળવો</h5><label class="fl">સેવા<select class="inp"><option>પાર્કિંગ વ્યવસ્થા</option><option>ભોજન-પ્રસાદ સેવા</option></select></label>
  <div class="fl">કેવી રીતે<div class="seg2"><button class="on">ઉમેરો</button><button>બદલો</button></div></div>${XN('ફક્ત સ્વીકારેલી નોંધણીને સેવા મળે છે. છોડેલી નોંધણીઓ કારણ સાથે પરિણામમાં દેખાશે. એક સાથે ૨૦ સુધી.')}${XSB(XB('રદ કરો','out','sclose'),XB('સેવા ફાળવો','pri'))}`],
 photoAdd:()=>[`<h5>ફોટો ઉમેરો</h5><div class="x12dz">${ic('img')}<b>ફોટો પસંદ કરો</b><small class="note">JPEG / PNG / WebP · નાનો કરીને સચવાય</small></div><label class="fl">સંમતિનો પુરાવો<select class="inp"><option>રૂબરૂ મૌખિક સંમતિ</option><option>લેખિત ફૉર્મ</option></select></label><label class="fl">સંદર્ભ (વૈકલ્પિક)<input class="inp" placeholder="દા.ત. કાઉન્ટર ૨"></label><label class="chkl"><input type="checkbox" checked> આ વ્યક્તિએ ફોટો માટે સંમતિ આપી છે</label>${XSB(XB('રદ કરો','out','sclose'),XB('ફોટો સાચવો','pri'))}`],
 noteAdd:()=>[`<h5>આંતરિક નોંધ</h5><textarea class="inp" rows="4" placeholder="ફોન નંબર કે અંગત માહિતી ન લખો"></textarea><p class="note">નોંધ ફક્ત એડમિન જુએ છે અને ઓડિટમાં રહે છે.</p>${XSB(XB('રદ કરો','out','sclose'),XB('નોંધ ઉમેરો','pri'))}`],
 ovr:()=>[`<h5>ચોક્કસ તારીખ માટે મર્યાદા</h5><label class="fl">તારીખ (ભારતીય સમય)<input class="inp" value="૧૪/૧૨/૨૦૨૬"></label><label class="fl">તે દિવસની મહત્તમ નવી નોંધણી<input class="inp num" value="૧૫૦"></label><label class="fl">કારણ<input class="inp" value="રવિવાર — વધુ લોકો આવશે"></label>${XN('મર્યાદા ઘટાડવા માટે પાસવર્ડ જરૂરી છે. ૦ = તે દિવસે નોંધણી બંધ.')}${XSB(XB('રદ કરો','out','sclose'),XB('સાચવો','pri'))}`],
 zero:()=>[`<h5>મર્યાદા ૦ કરવી છે?</h5><p>મર્યાદા ૦ સાચવવાથી નવી નોંધણી તરત બંધ થશે. પહેલેથી આવેલી નોંધણીઓ બદલાતી નથી.</p><div class="x12kv"><div><small>લાગુ</small><b>દરરોજ (સામાન્ય દૈનિક મર્યાદા)</b></div><div><small>હાલની મર્યાદા</small><b class="num">૧૨૦</b></div><div><small>નવી મર્યાદા</small><b class="num">૦</b></div></div>${XSB(XB('રદ કરો','out','sclose'),`<button class="btn pri sm" style="background:var(--bad)">હા, નોંધણી બંધ કરો</button>`)}`],
 calAdd:()=>[`<h5>કેલેન્ડરમાં ઉમેરો</h5><div style="display:grid;gap:8px"><button class="opt"><span class="grow">Google Calendar</span>${ic('chev')}</button><button class="opt"><span class="grow">ફોન કેલેન્ડર (.ics ફાઇલ)</span>${ic('dl')}</button></div>${XN('આ કેલેન્ડરમાં એક નકલ બને છે; પેનલમાં તારીખ/સમય બદલાય તો નકલ આપમેળે બદલાતી નથી. સંપર્ક વિગત કેલેન્ડરમાં જતી નથી.')}${XSB(XB('બંધ કરો','out','sclose'))}`],
 padConflict:()=>[`<h5>સમય ટકરાય છે</h5><p>આ સમયની ૬૦ મિનિટની અંદર ભુવાજીની બીજી પધરામણી છે:</p><div class="lrow" style="border:1px solid var(--line);border-radius:12px;padding:10px"><div class="av2">જ</div><div><div class="nm">જયેશ દેસાઈ</div><div class="mt">૩ ડિસે. · ૧૮:૦૦ · વાસ્તુ પૂજા · બાવળા</div></div></div><p class="note">છતાં આગળ વધશો તો તે ઓડિટમાં નોંધાશે.</p>${XSB(XB('સમય બદલો','out','sclose'),XB('છતાં આગળ વધો','pri'))}`],
 devArchive:()=>[`<h5>ભક્તને આર્કાઇવ કરવા?</h5><p>યાદીમાં હવે દેખાશે નહીં. માહિતી કાઢી નખાતી નથી; ગમે ત્યારે ફરી સક્રિય કરી શકાય.</p>${XSB(XB('રદ કરો','out','sclose'),XB('આર્કાઇવ કરો','pri'))}`],
 devLink:()=>[`<h5>નોંધણી જોડો</h5><label class="fl">નોંધણી નંબર<input class="inp" placeholder="SEVA-000123"></label><p class="note">એ જ વ્યક્તિની નોંધણી હોય તો જ જોડો. જોડવાથી નોંધણીમાં કશું બદલાતું નથી.</p>${XSB(XB('રદ કરો','out','sclose'),XB('નોંધણી જોડો','pri'))}`],
 qrScan:()=>[`<h5>QR સ્કેન કરો</h5><div class="x12cam"><span></span><small>ઓળખકાર્ડનો આગળનો QR કૅમેરા સામે રાખો</small></div><label class="fl">અથવા SEVA નંબર લખો<input class="inp" placeholder="SEVA-000007"></label>
  <div class="lrow" style="border:1px solid var(--line);border-radius:12px;padding:10px"><div class="av2">અ</div><div><div class="nm">અશ્વિન ચૌધરી</div><div class="mt">SEVA-000007 · પાર્કિંગ · ૪ ફેબ્રુ. સવાર</div></div><div class="rt">${XP('મળ્યું','ok')}</div></div><p class="note">સ્કેનથી કોઈ આપમેળે હાજર થતું નથી — «હાજર» દબાવો. દરેક સ્કેન નોંધાય છે.</p>${XSB(XB('ગેરહાજર','out'),XB('હાજર','pri'))}`],
 teamClose:()=>[`<h5>ટીમ બંધ કરવી છે?</h5><p>બંધ ટીમમાં નવી સોંપણી થતી નથી; જૂની સોંપણી પૂર્ણ ગણાય. ફરી ખોલી શકાય.</p><label class="fl">તમારો પાસવર્ડ<input class="inp" type="password"></label>${XSB(XB('રદ કરો','out','sclose'),XB('ટીમ બંધ કરો','pri'))}`],
 resetPw:()=>[`<h5>પાસવર્ડ ફરી સેટ કરવો?</h5><p>વપરાશકર્તાને નવો કામચલાઉ પાસવર્ડ મળશે; પહેલા લૉગિન પછી બદલવો ફરજિયાત. તેમનાં બધાં સત્રો પૂરાં થશે.</p><div class="x12key">K7mq-82Lx-Pd4w<button class="lk">નકલ</button></div><p class="note">આ પાસવર્ડ ફક્ત એક જ વાર દેખાય છે. સંદેશમાં નહીં, રૂબરૂ આપો.</p>${XSB(XB('બંધ કરો','out','sclose'))}`],
 recCodes:()=>[`<h5>નવા રિકવરી કોડ</h5>${XN('જૂના કોડ હવે ચાલશે નહીં. આ ૮ કોડ ફક્ત હમણાં જ દેખાય છે.','w')}<ul class="x12codes">${['r4k7-2qhd','t9pw-x3ae','u6nr-8zkc','a2fy-5mvu','s8ja-3cte','d5ux-7rgb','f3zd-9kqp','g7vc-4nhy'].map(c=>`<li>${c}</li>`).join('')}</ul>${XSB(XB('મેં સાચવી લીધા છે','pri','sclose'))}`]});

/* ---------- actions ---------- */
document.addEventListener('click',e=>{const el=e.target.closest('[data-a]');if(!el)return;const a=el.dataset.a;
 if(a==='sheetX'){S.sheet=el.dataset.v;render();e.stopImmediatePropagation()}
 if(a==='ctrlTab'){S.ctrlTab=el.dataset.v;render();e.stopImmediatePropagation()}
 if(a==='nav'){S.teamDet=0}},true);
