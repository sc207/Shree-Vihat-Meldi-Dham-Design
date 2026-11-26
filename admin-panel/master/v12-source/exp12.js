const {chromium}=require('playwright');const fs=require('fs');
const fontsCss=fs.readFileSync('site/fonts/fonts.css','utf8').replace(/url\(\/fonts\//g,'url(http://localhost:8765/fonts/');
const OUT='../v12/out';const ONLY=process.argv[2]?process.argv[2].split(','):null;const DEVS_ONLY=process.argv[3]?process.argv[3].split(','):null;
const DEV={port:[390,844,'ફોન ઊભો'],land:[844,390,'ફોન આડો'],tport:[834,1194,'ટૅબ્લેટ ઊભું'],tland:[1194,834,'ટૅબ્લેટ આડું'],desk:[1440,900,'લેપટોપ']};
const ALL=['port','land','tport','tland','desk'],PH=['port','land','desk'];
const PADF={req:'મહેશ પટેલ',mob:'9876543210',pur:'ઘર પ્રવેશ',venue:'',addr:'શાંતિનગર, સાણંદ',rq:'૨૦/૧૧',rt:'સવારે',fol:false,fd:'',fn:'',notes:'',dev:null,same:true,cn:''};
// [id, page, title, r(screen,sel,sheet,flag5,auth6,inv7), extra, devices]
const SP=[
['login','login','લૉગિન',['dash',null,null,0,'login'],null,ALL],
['login-otp','login','બીજું પગલું · ઓથેન્ટિકેટર કોડ',['dash',null,null,0,'otp'],null,['port','land','desk']],
['login-rec','login','રિકવરી કોડ',['dash',null,null,0,'recovery'],null,['port','desk']],
['login-forgot','login','પાસવર્ડ ખોવાયો',['dash',null,null,0,'forgot'],null,['port','desk']],
['login-err','login','ખોટો પાસવર્ડ',['dash',null,null,0,'login'],{lgErr:'વપરાશકર્તા નામ કે પાસવર્ડ ખોટો છે.'},['port']],
['dash','dash','ડેશબોર્ડ',['dash',null,null,0],null,ALL],
['bell','dash','સૂચનાઓ',['dash',null,'bell',0],null,PH],
['search','dash','શોધ',['search',null,null,0],{sq:'પટેલ'},ALL],
['regs','regs','નોંધણી યાદી',['regs',null,null,0],null,ALL],
['regs-detail','regs','નોંધણી વિગત',['regs','first',null,0],null,ALL],
['regs-filt','regs','ફિલ્ટર',['regs',null,'filt',0],null,PH],
['regs-edit','regs','વિગત સુધારો',['regs','first','edit',0],null,PH],
['regs-avail','regs','ઉપલબ્ધતા સુધારો',['regs','first','avail',0],null,PH],
['cc','cc','નિયંત્રણ કેન્દ્ર',['cc',null,null,0],null,ALL],
['cc-estop-on','cc','નિયંત્રણ કેન્દ્ર · ઇમરજન્સી સ્ટોપ ચાલુ',['cc',null,null,0],{cc11:{paused:false,estop:true,exhausted:false,filter:'all',qf:'all',secs:{hist:true,darshan:true,gallery:true,newtemple:true,seva:true,community:true,contact:true},mod:{SEVA_V2:true,TEAMS:true,DEVOTEES:true,PADHRAMNI:true,INVITATIONS:true,WHATSAPP_MGMT:true,CEREMONY_REHEARSAL:false},live:false,cer:false,emerg:false}},['port','land','desk']],
['cc-info','cc','વિગત · માલિક સ્તરનો ટૉગલ',['cc',null,'ccInfo',0],{ccK:'site'},PH],
['cc-info-dep','cc','વિગત · બંધ ટૉગલ (સર્વર મર્યાદા)',['cc',null,'ccInfo',0],{ccK:'m_CEREMONY_REHEARSAL'},PH],
['cc-confirm','cc','ખાતરી · નોંધણી સ્વીકાર બંધ',['cc',null,'ccConfirm',0],{ccK:'intake',ccR:{r:'',w:'',c:''}},PH],
['cc-estop','cc','ખાતરી · ઇમરજન્સી સ્ટોપ',['cc',null,'ccConfirm',0],{ccK:'estop',ccR:{r:'',w:'',c:''}},PH],
['cc-site','cc','ખાતરી · વેબસાઇટ જાહેર/ખાનગી (માલિક સ્તર)',['cc',null,'ccConfirm',0],{ccK:'site',ccR:{r:'',w:'',c:''}},PH],
['cc-mod','cc','ખાતરી · મોડ્યુલ બંધ (પધરામણી)',['cc',null,'ccConfirm',0],{ccK:'m_PADHRAMNI',ccR:{r:'',w:'',c:''}},PH],
['cc-mod-f','cc','નિયંત્રણ કેન્દ્ર · મોડ્યુલ ફિલ્ટર',['cc',null,null,0],{cc11:{paused:false,estop:false,exhausted:false,filter:'flag',qf:'all',secs:{hist:true,darshan:true,gallery:true,newtemple:true,seva:true,community:true,contact:true},mod:{SEVA_V2:true,TEAMS:true,DEVOTEES:true,PADHRAMNI:true,INVITATIONS:true,WHATSAPP_MGMT:true,CEREMONY_REHEARSAL:false},live:false,cer:false,emerg:false}},['port','desk']],
['msgs-queue','msgs','WhatsApp · કતાર અને ફરી પ્રયાસ',['msgs',null,null,0],{waTab:'queue'},ALL],
['msgs-queue-full','msgs','WhatsApp · ક્ષમતા પૂરી, નોંધણી ચાલુ',['msgs',null,null,0],{waTab:'queue',cc11:{paused:false,estop:false,exhausted:true,filter:'all',qf:'wait',secs:{hist:true,darshan:true,gallery:true,newtemple:true,seva:true,community:true,contact:true},mod:{SEVA_V2:true,TEAMS:true,DEVOTEES:true,PADHRAMNI:true,INVITATIONS:true,WHATSAPP_MGMT:true,CEREMONY_REHEARSAL:false},live:false,cer:false,emerg:false}},['port','land','desk']],
['msgs-qmsg','msgs','સંદેશની વિગત · ફરી પ્રયાસ નક્કી',['msgs',null,'qMsg',0],{waTab:'queue',qId:'$q_retry'},PH],
['msgs-qmsg-unk','msgs','સંદેશની વિગત · પરિણામ અજાણ્યું',['msgs',null,'qMsg',0],{waTab:'queue',qId:'$q_unk'},PH],
['msgs-qmsg-fail','msgs','સંદેશની વિગત · નિષ્ફળ',['msgs',null,'qMsg',0],{waTab:'queue',qId:'$q_fail'},['port','desk']],
['ctrl','ctrl','નોંધણી નિયંત્રણ',['ctrl',null,null,0],null,ALL],
['msgs','msgs','WhatsApp · મોકલનાર અને મર્યાદા',['msgs',null,null,0],{waTab:'main'},ALL],
['msgs-tpl','msgs','WhatsApp · ટેમ્પલેટ અને પોસ્ટર',['msgs',null,null,0],{waTab:'tpl'},ALL],
['msgs-cons','msgs','WhatsApp · સંમતિ નોંધ',['msgs',null,null,0],{waTab:'cons'},ALL],
['msgs-log','msgs','WhatsApp · સંદેશ સ્થિતિ',['msgs',null,null,0],{waTab:'log'},ALL],
['inv1','inv','નિમંત્રણ · ૧ યાદી',['inv',null,null,0,null,1],null,ALL],
['inv2','inv','નિમંત્રણ · ૨ સંમતિ',['inv',null,null,0,null,2],null,ALL],
['inv3','inv','નિમંત્રણ · ૩',['inv',null,null,0,null,3],null,ALL],
['inv4','inv','નિમંત્રણ · ૪',['inv',null,null,0,null,4],null,ALL],
['inv5','inv','નિમંત્રણ · ૫ મોકલવું',['inv',null,null,0,null,5],null,ALL],
['inv6','inv','નિમંત્રણ · ૬ કાર્ડ વિતરણ',['inv',null,null,0,null,6],null,ALL],
['inv-prog','inv','નિમંત્રણ · મહોત્સવ કાર્યક્રમ',['inv',null,null,0],{invTab:'prog'},ALL],
['pad','pad','પધરામણી યાદી',['pad',null,null,0],null,ALL],
['pad-week','pad','પધરામણી · અઠવાડિયું',['pad',null,null,0],{padMode:'week'},ALL],
['pad-detail','pad','પધરામણી વિગત',['pad','pad',null,0],null,ALL],
['pad-new','pad','નવી વિનંતી',['pad',null,'padNew',0],null,PH],
['pad-review','pad','નવી વિનંતી · તપાસો',['pad',null,'padNew',0],{padF:PADF,padRev:true},PH],
['pad-dup','pad','આવી જ વિનંતી પહેલેથી',['pad',null,'padDup',0],{padF:Object.assign({},PADF,{req:'હેતલ પટેલ'})},PH],
['pad-sched','pad','તારીખ અને સમય નક્કી',['pad','pad2','padSched',0],null,PH],
['pad-fol','pad','ફરી સંપર્ક',['pad','pad','padFol',0],null,PH],
['pad-done','pad','પધરામણી પૂર્ણ',['pad','pad','padDone',0],null,PH],
['pad-cancel','pad','પધરામણી રદ',['pad','pad','padCancel',0],null,PH],
['pad-purp','pad','પધરામણીના હેતુઓ',['pad',null,'padPurp',0],null,PH],
['dev','dev','ભક્ત યાદી',['dev',null,null,0],null,ALL],
['dev-add','dev','ભક્ત ઉમેરો',['dev',null,'devAdd',0],null,PH],
['dev-view','dev','ભક્તની વિગત',['dev',null,'devView',0],{devSel:'$dev0'},PH],
['sevas-empty','sevas','સેવા યાદી · ખાલી',['sevas',null,null,0],null,['port','desk']],
['sevas','sevas','સેવા યાદી',['sevas',null,null,1],null,ALL],
['sevas-add','sevas','નવી સેવા',['sevas',null,'seva',1],null,PH],
['plan','plan','ક્ષમતા પ્લાનર',['plan',null,null,1],null,ALL],
['plan-assign','plan','ફાળવો',['plan',null,'assign',1],null,PH],
['teams','teams','ટીમ',['teams',null,null,1],null,ALL],
['teams-set','teams','ટીમ ગોઠવો',['teams',null,'team',1],null,PH],
['cards','cards','ઓળખકાર્ડ',['cards',null,null,1],null,ALL],
['cards-prev','cards','કાર્ડ પ્રિવ્યૂ',['cards','card','cardPrev',1],null,PH],
['cards-a4','cards','A4 શીટ · ૯ કાર્ડ',['cards',null,'a4',1],null,PH],
['cards-collect','cards','લેવા માટે તૈયાર',['cards','card','cardCollect',1],null,PH],
['cards-reprint','cards','ફરી છાપવું',['cards','card','cardReprint',1],null,PH],
['fest','fest','મહોત્સવ દિવસ · હાજરી',['fest',null,null,1],null,ALL],
['fest-absent','fest','ગેરહાજરી નોંધો',['fest',null,'attAbsent',1],{attFor:'$acc0'},PH],
['fest-sheet','fest','હાજરી શીટ (A4)',['fest',null,'attSheet',1],null,PH],
['reps','reps','અહેવાલ · નોંધણી',['reps',null,null,0],{repTab:'reg'},ALL],
['reps-admin','reps','અહેવાલ · એડમિન એનાલિટિક્સ',['reps',null,null,0],{repTab:'admin'},ALL],
['reps-web','reps','અહેવાલ · વેબસાઇટ એનાલિટિક્સ',['reps',null,null,0],{repTab:'web'},['port','land','desk']],
['sets','sets','સેટિંગ · એડમિન અને ભૂમિકા',['sets',null,null,0],{setTab:'users'},ALL],
['sets-sess','sets','સેટિંગ · લૉગિન અને સત્રો',['sets',null,null,0],{setTab:'sessions'},ALL],
['sets-audit','sets','સેટિંગ · ઓડિટ',['sets',null,null,0],{setTab:'audit'},ALL],
['sets-acct','sets','સેટિંગ · મારું ખાતું',['sets',null,null,0],{setTab:'account'},ALL],
['sets-user','sets','નવો એડમિન વપરાશકર્તા',['sets',null,'userAdd',0],null,PH],
['more','more','વધુ',['more',null,null,0],null,['port','land','tport']],
['states','states','સ્થિતિઓ · લોડિંગ, ખાલી, ભૂલ',['states',null,null,0],null,ALL],
['login-pw','login','પહેલું લૉગિન · નવો પાસવર્ડ',['dash',null,null,0,'pwchange'],null,['port','land','desk']],
['login-enrol','login','બે-પગલાંની ચકાસણી ચાલુ કરો',['dash',null,null,0,'enrol'],null,['port','land','desk']],
['login-codes','login','રિકવરી કોડ સાચવો (૮)',['dash',null,null,0,'codes'],null,['port','land','desk']],
['regs-bulk','regs','પસંદ કરેલીને સેવા ફાળવો',['regs',null,'bulkSeva',0],null,PH],
['regs-photo','regs','ફોટો ઉમેરો (સંમતિ પુરાવો)',['regs','first','photoAdd',0],null,PH],
['regs-note','regs','આંતરિક નોંધ',['regs','first','noteAdd',0],null,PH],
['ctrl-avail','ctrl','સ્વયંસેવક ઉપલબ્ધતા',['ctrl',null,null,0],{ctrlTab:'avail'},ALL],
['ctrl-ovr','ctrl','ચોક્કસ તારીખ માટે મર્યાદા',['ctrl',null,'ovr',0],null,PH],
['ctrl-zero','ctrl','મર્યાદા ૦ કરવી છે?',['ctrl',null,'zero',0],null,PH],
['msgs-camp','msgs','WhatsApp · ઝુંબેશો',['msgs',null,null,0],{waTab:'camp'},ALL],
['msgs-grp','msgs','WhatsApp ગ્રુપ',['msgs',null,null,0],{waTab:'grp'},ALL],
['pad-month','pad','પધરામણી · મહિનો',['pad',null,null,0],{padMode:'month'},ALL],
['pad-cal','pad','કેલેન્ડરમાં ઉમેરો',['pad','pad','calAdd',0],null,PH],
['pad-conflict','pad','સમય ટકરાય છે',['pad',null,'padConflict',0],null,PH],
['dev-archive','dev','ભક્તને આર્કાઇવ કરવા?',['dev',null,'devArchive',0],null,PH],
['dev-link','dev','નોંધણી જોડો',['dev',null,'devLink',0],null,PH],
['teams-det','teams','ટીમ વિગત',['teams',null,null,1],{teamDet:1},ALL],
['teams-close','teams','ટીમ બંધ કરવી',['teams',null,'teamClose',1],{teamDet:1},PH],
['fest-qr','fest','QR સ્કેન',['fest',null,'qrScan',1],null,PH],
['sets-conf','sets','સેટિંગ · સામાન્ય મૂલ્યો અને ફૉર્મ ખાનાં',['sets',null,null,0],{setTab:'conf'},ALL],
['sets-site','sets','સેટિંગ · વેબસાઇટ સ્થિતિ',['sets',null,null,0],{setTab:'site'},ALL],
['sets-roles','sets','સેટિંગ · ભૂમિકા અને પરવાનગી',['sets',null,null,0],{setTab:'roles'},['land','tland','desk']],
['sets-reset','sets','પાસવર્ડ ફરી સેટ',['sets',null,'resetPw',0],null,PH],
['sets-codes','sets','નવા રિકવરી કોડ',['sets',null,'recCodes',0],{setTab:'account'},PH],
];
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1600,height:1200},deviceScaleFactor:1});
await c.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.fulfill({status:200,contentType:'text/css',body:fontsCss}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/master12.html',{waitUntil:'networkidle'});await p.waitForTimeout(1500);
await p.addStyleTag({content:`#exp{position:absolute;left:0;top:0;z-index:99999;background:#fff}
.A.bd{border-radius:0!important;border:0!important;box-shadow:none!important;margin:0!important}
.A.bd.full{height:auto!important}
.A.bd.full .content,.A.bd.full .main,.A.bd.full .trow,.A.bd.full .col{overflow:visible!important;flex:none!important;height:auto!important;max-height:none!important}
.A.bd.full .trow{display:flex}
.A.bd.detfull>.content,.A.bd.detfull>.tabbar,.A.bd.detfull>.mtop,.A.bd.detfull>.col>.content,.A.bd.detfull>.col>.mtop,.A.bd.detfull>.rail{display:none!important}
.A.bd.detfull .mdet{position:relative!important;inset:auto!important;top:auto!important;height:auto!important;flex:none!important}
.A.bd.detfull .mdet .db{overflow:visible!important;flex:none!important;height:auto!important;max-height:none!important}.A.bd.full .main,.A.bd.full .col{flex:1 1 auto!important}`});
const data=await p.evaluate(()=>window.__exp.data());
const acc=data.people.find(x=>x.st==='accepted');const QQ=await p.evaluate(()=>window.__q?window.__q():[]);const qf=st=>(QQ.find(x=>x.st===st)||{}).id;
const res=[];
for(const [id,page,title,r,extra0,devs] of SP){ if(ONLY&&!ONLY.includes(id))continue;
 let extra=extra0?JSON.parse(JSON.stringify(extra0)):null;
 if(extra){for(const k in extra){if(extra[k]==='$dev0')extra[k]=data.devs[0];if(extra[k]==='$acc0')extra[k]=acc.id;if(typeof extra[k]==='string'&&extra[k].startsWith('$q_'))extra[k]=qf(extra[k].slice(3))}}
 for(const d of devs){ if(DEVS_ONLY&&!DEVS_ONLY.includes(d))continue;
  const [W,H,dl]=DEV[d];
  const mob=(d==='port'||d==='land');const detfull=!!(mob&&r[1]&&!r[2]);const overlay=!!(r[2]||r[4]||(r[1]&&!mob));
  const info=await p.evaluate(({d,r,extra,W,H,overlay,detfull})=>{let ex=document.getElementById('exp');if(!ex){ex=document.createElement('div');ex.id='exp';document.body.appendChild(ex)}
    ex.innerHTML=window.__exp.snap(d,[r[0],r[1],r[2],'','',r[3],r[4],r[5]],extra);const A=ex.querySelector('.A');ex.innerHTML='';ex.appendChild(A);
    A.querySelectorAll('.isl,.cam').forEach(x=>x.remove());
    A.classList.add('bd');if(!overlay)A.classList.add('full');if(detfull)A.classList.add('detfull');A.style.width=W+'px';A.style.height=overlay?H+'px':'';A.style.minHeight=H+'px';
    return true},{d,r,extra,W,H,overlay,detfull});
  await p.waitForTimeout(120);
  const hgt=await p.evaluate(()=>document.querySelector('#exp .A').offsetHeight);
  const file=`A-${id}-${d}`;
  await p.locator('#exp .A').screenshot({path:`${OUT}/png/${file}.png`});
  const html=await p.evaluate(()=>document.querySelector('#exp .A').outerHTML);
  fs.writeFileSync(`${OUT}/raw/${file}.html`,html);
  res.push({file,id,page,title,dev:d,devl:dl,w:W,h:hgt,overlay});
 }}
fs.writeFileSync(`${OUT}/index${ONLY?'-part':''}.json`,JSON.stringify(res,null,1));
console.log('boards',res.length,'errors',errs.slice(0,5));await b.close()})();
