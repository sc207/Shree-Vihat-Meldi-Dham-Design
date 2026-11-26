import json,re,base64,html,datetime
D='/tmp/claude-0/-home-claude/fe141f9b-e999-59e4-a83a-3304a2bf8ef4/scratchpad/'
OUT=D+'canvas12/project/'
EMB='data:image/png;base64,'+base64.b64encode(open(D+'master/emb-light.png','rb').read()).decode()
EMBR='data:image/png;base64,'+base64.b64encode(open(D+'master/emb-red.png','rb').read()).decode()
BL='/_blob/2e23a18f4a68ff8d5e46c74a88c59816'; BR='/_blob/9e50edfea13f204d36f90e306782e750'
# css
s=open(D+'v12/master12.html',encoding='utf-8').read()
css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
assert EMB not in css
css+='''
/* ===== canvas boards: one screen per artboard (no device bezel) ===== */
.A.bd{border-radius:0!important;border:0!important;box-shadow:none!important;margin:0!important}
.A.bd.full{height:auto!important}
.A.bd.full .content,.A.bd.full .main,.A.bd.full .trow,.A.bd.full .col{overflow:visible!important;flex:none!important;height:auto!important;max-height:none!important}
.A.bd.full .trow{display:flex}.A.bd.full .main,.A.bd.full .col{flex:1 1 auto!important}
.A.bd.detfull>.content,.A.bd.detfull>.tabbar,.A.bd.detfull>.mtop,.A.bd.detfull>.col>.content,.A.bd.detfull>.col>.mtop,.A.bd.detfull>.rail{display:none!important}
.A.bd.detfull .mdet{position:relative!important;inset:auto!important;top:auto!important;height:auto!important;flex:none!important}
.A.bd.detfull .mdet .db{overflow:visible!important;flex:none!important;height:auto!important;max-height:none!important}
'''
open(OUT+'admin.css','w',encoding='utf-8').write(css)
idx=json.load(open(D+'v12/out/index.json'))
OLDK=['login','dash','regs','ctrl','msgs','inv','pad','dev','sevas','plan','teams','cards','fest','reps','sets','more']
PAGES=[('login','01 · લૉગિન'),('dash','02 · ડેશબોર્ડ, સૂચનાઓ, શોધ'),('cc','03 · નિયંત્રણ કેન્દ્ર'),('regs','04 · નોંધણી'),('ctrl','05 · નોંધણી નિયંત્રણ'),('msgs','06 · WhatsApp સંદેશા અને કતાર'),('inv','07 · નિમંત્રણ'),('pad','08 · પધરામણી'),('dev','09 · ભક્ત યાદી'),('sevas','10 · સેવા યાદી'),('plan','11 · ક્ષમતા પ્લાનર'),('teams','12 · ટીમ'),('cards','13 · ઓળખકાર્ડ'),('fest','14 · મહોત્સવ દિવસ · હાજરી'),('reps','15 · અહેવાલ'),('sets','16 · સેટિંગ'),('more','17 · વધુ અને સ્થિતિઓ')]
PID={k:'p%02d'%i for i,k in enumerate(OLDK)};PID['cc']='p16'
pagemap={'states':'more'}
COLX={'port':0,'land':470,'tport':1394,'tland':2308,'desk':3582}
FLOW={'login':'લૉગિન → બીજું પગલું (ઓથેન્ટિકેટર) → ડેશબોર્ડ. કોડ ખોવાયો હોય તો રિકવરી કોડ. પહેલું લૉગિન: કામચલાઉ પાસવર્ડ બદલો → ઓથેન્ટિકેટર ચાલુ કરો → ૮ રિકવરી કોડ સાચવો (v12).',
'dash':'ડેશબોર્ડ પરથી દરેક કામ એક ટૅપમાં: તબક્કા, આજનું કામ, પધરામણી, ઝડપી કામ (v12). ઘંટડી = સૂચનાઓ, 🔍 = શોધ.'.replace('🔍','શોધ બટન'),
'regs':'યાદી → નોંધણી ખોલો → સ્વીકારો / રદ કરો. વિગત કે ઉપલબ્ધતા સુધારવા કારણ જરૂરી. v12: દિવસ-પટ્ટીમાં દરેક દિવસના જણ, સ્વીકારી અને નવી; પસંદ કરેલીને સેવા ફાળવો; ફોટો ઉમેરો (સંમતિ પુરાવો); આંતરિક નોંધ.',
'ctrl':'નોંધણીની દૈનિક મર્યાદા WhatsApp થી સ્વતંત્ર: WhatsApp ક્ષમતા પૂરી થાય તો પણ નોંધણી ચાલુ રહે. ON/OFF સ્વિચ નિયંત્રણ કેન્દ્રમાં. v12: ચેતવણી %, ચોક્કસ તારીખની મર્યાદા, ગણતરીની ચકાસણી, ફેરફાર ઇતિહાસ, ૦ મર્યાદાની ખાતરી, સ્વયંસેવક ઉપલબ્ધતા.',
'cc':'દરેક ON/OFF અહીં જ ટૉગલથી: ટૉગલ → ખાતરી (કારણ; માલિક સ્તર અને મોડ્યુલ માટે સુપર એડમિનનો ચકાસણી કોડ; જરૂરી હોય ત્યાં "હા" / "રોકો") → સ્થિતિ બદલાય → ઓડિટ. નામ દબાવો → વિગત અને ઇતિહાસ. તાળાવાળો ટૉગલ કારણ બતાવે.',
'msgs':'મોકલનાર અને મર્યાદા → ટેમ્પલેટ → સંમતિ નોંધ → સંદેશ સ્થિતિ. કતાર: નોંધણી સચવાય → સંમતિ તપાસ → કતાર → ક્ષમતા મુજબ મોકલવું → પહોંચ્યો / ફરી પ્રયાસ / નિષ્ફળ. અજાણ્યું પરિણામ આપમેળે ફરી નહીં. v12: ઝુંબેશો (CSV યાદી → સમીક્ષા → બીજી વ્યક્તિની મંજૂરી → મોકલવું) અને WhatsApp ગ્રુપ (પેનલ ગ્રુપ બનાવતી કે સંદેશ મોકલતી નથી).',
'inv':'૬ પગલાં: યાદી → સંમતિ → તપાસ → મંજૂરી → મોકલવું (રોજ ૧૫૦ સુધી) → કાર્ડ વિતરણ.',
'pad':'વિનંતી → તારીખ નક્કી (ટકરાવની ચેતવણી) → પૂર્ણ. ફરી સંપર્ક અને રદ કારણ સાથે. v12: મહિનો દેખાવ, કેલેન્ડરમાં ઉમેરો (Google / .ics), સમય ટકરાય છે.',
'dev':'ભક્ત ઉમેરો, જુઓ, બદલો. પધરામણી અને નિમંત્રણમાં વપરાય. v12: સરખા લાગતા ભક્તોની તપાસ, આર્કાઇવ, નોંધણી જોડો.',
'sevas':'સેવા ઉમેરો: દિવસ અને દરેક સમય માટે કેટલા સ્વયંસેવક.',
'plan':'દિવસ અને સમય પસંદ કરો → જરૂર સામે ઉપલબ્ધ → ફાળવો.',
'teams':'દરેક સેવાની ટીમ: લીડર અને નાયબ લીડર. v12: ટીમ વિગત (જરૂર × દિવસ, જવાબદાર, સોંપણી, ઇતિહાસ, ટીમ બંધ), ધ્યાન આપવા જેવી સોંપણીઓ, આજની હાજરી.',
'cards':'૮ સ્થિતિ: તૈયાર નથી → સમીક્ષા → મંજૂર → છપાયું → લેવા તૈયાર → લઈ લીધું (+ ફરી છાપવું, રદ).',
'fest':'દિવસ અને સમય → QR સ્કેન કે હાજર / ગેરહાજર (કારણ) → ટીમ પ્રમાણે હાજરી શીટ છાપો. v12: દરેક દિવસ પર રિંગ (કેટલું ભરાયું, કેટલા ખૂટે); QR સ્કેનથી કોઈ આપમેળે હાજર થતું નથી.',
'reps':'નોંધણી, એડમિન એનાલિટિક્સ, વેબસાઇટ એનાલિટિક્સ.',
'sets':'એડમિન અને ભૂમિકા, લૉગિન અને સત્રો, ઓડિટ, મારું ખાતું. v12: સેટિંગ (સામાન્ય મૂલ્યો, ફૉર્મ ખાનાં), વેબસાઇટ સ્થિતિ (ફક્ત જોવા), ભૂમિકા અને પરવાનગી, પાસવર્ડ ફરી સેટ, નવા રિકવરી કોડ.',
'more':'ફોનની નીચેની પટ્ટીમાં ન હોય તે બધું "વધુ"માં. સ્થિતિઓ: લોડિંગ, ખાલી, ભૂલ, પરવાનગી નથી, ઑફલાઇન, સત્ર. v12: સત્ર પૂરું થવાનું છે, ઇન્ટરનેટ નથી, બીજા કોઈએ બદલ્યું, સુવિધા બંધ, પાનું નથી, સચવાયું.'}
TPL='''<!doctype html>
<html lang="gu">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="./admin.css">
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hind+Vadodara:wght@400;500;600;700&amp;family=Noto+Serif+Gujarati:wght@600;700&amp;display=swap">
<style>
body{{margin:0;background:#f6efe2}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''
boards={};order=[];notes={}
rows={}
for x in idx:
    pg=pagemap.get(x['page'],x['page']); rows.setdefault(pg,[]).append(x)
files=[]
for pg,_ in PAGES:
    L=rows.get(pg,[]); y=0
    ids=[];[ids.append(x['id']) for x in L if x['id'] not in ids]
    notes['t_'+PID[pg]]={'x':0,'y':-300,'text':dict(PAGES)[pg],'kind':'title1','maxW':5022,'page':PID[pg]}
    notes['f_'+PID[pg]]={'x':5142,'y':0,'text':'પ્રવાહ (flow): '+FLOW[pg]+'\n\nકૉલમ: ફોન ઊભો 390 · ફોન આડો 844 · ટૅબ્લેટ ઊભું 834 · ટૅબ્લેટ આડું 1194 · લેપટોપ 1440.','w':360,'page':PID[pg],'fill':'orange','size':'m'}
    for i in ids:
        R=[x for x in L if x['id']==i]; mh=0
        for x in R:
            raw=open(D+'v12/out/raw/'+x['file']+'.html',encoding='utf-8').read()
            raw=raw.replace(EMB,BL).replace(EMBR,BR).replace('{{','{<!-- -->{').replace('}}','}<!-- -->}')
            assert 'data:image' not in raw, x['file']
            name='Main.dc.html' if x['file']=='A-dash-port' else x['file']+'.dc.html'
            title=f"{x['title']} · {x['devl']} {x['w']}"
            open(OUT+name,'w',encoding='utf-8').write(TPL.format(title=html.escape(title),body=raw,w=x['w'],h=x['h']))
            boards[name]={'x':COLX[x['dev']],'y':y,'w':x['w'],'h':x['h'],'title':title,'page':PID[pg]}
            order.append(name); files.append(name); mh=max(mh,x['h'])
        y+=mh+200
    if pg=='cards':
        boards['IdCardDesign.dc.html']={'x':0,'y':y,'w':1440,'h':2050,'title':'સ્વયંસેવક ઓળખકાર્ડ — આગળ, પાછળ, રંગ અને ફોટો બાકી (મંગલારોહણ)','page':PID[pg]}
        boards['IdCardSheet.dc.html']={'x':1560,'y':y,'w':794,'h':1123,'title':'ઓળખકાર્ડ — A4 છાપવાનું પાનું (૯ કાર્ડ)','page':PID[pg],'paper':'a4'}
        order+=['IdCardDesign.dc.html','IdCardSheet.dc.html']
order.remove('Main.dc.html'); order.insert(0,'Main.dc.html')
old=json.load(open(D+'canvas11/project/canvas.json'))
cj={'v':3,'createdOnFiles':old['createdOnFiles'],'title':'શ્રી વિહત મેલડી ધામ — એડમિન પેનલ · સંપૂર્ણ ડિઝાઇન','launch':{'view':'canvas','page':PID['dash']},
 'pages':[{'id':PID[k],'name':n} for k,n in PAGES],'boards':boards,'order':order,'notes':notes,'designSystems':old.get('designSystems',[])}
if 'attachments' in old: cj['attachments']=old['attachments']
if 'noteOrder' in old: cj['noteOrder']=old['noteOrder']
json.dump(cj,open(OUT+'canvas.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(files,open(D+'v12/newfiles.json','w'))
print(len(files),'boards', len(boards),'total size',sum(len(open(OUT+f,encoding='utf-8').read().encode()) for f in files)//1024,'KB css',len(css.encode())//1024)
