from base import *

# ---------- sample data (invented; not real devotees) ----------
REGS = [
 ('ર','રમેશભાઈ પટેલ','સાણંદ','SEVA-000013','ffffhfh','સેવા બાકી','નવી','n','ગઈકાલે, ૯:૩૧ PM'),
 ('કિ','કિંજલબેન શાહ','ગેપ્પરા','SEVA-000012','ooffooo','સેવા બાકી','નવી','n','૨૪ નવે., ૧૨:૨૮ AM'),
 ('હિ','હિતેશ ઠાકોર','બોલ','SEVA-000011','ooffooo','સેવા બાકી','નવી','n','૨૪ નવે., ૧૨:૨૧ AM'),
 ('ભા','ભાવનાબેન દેસાઈ','વિરોચનનગર','SEVA-000010','oooooff','સ્વાગત · ટીમ ૧','સમીક્ષા થઈ','o','૨૩ નવે., ૭:૧૨ PM'),
 ('જ','જયેશ પ્રજાપતિ','અમદાવાદ','SEVA-000009','oooooof','સેવા બાકી','નવી','n','૨૩ નવે., ૭:૦૯ PM'),
 ('મિ','મિતલ રાવલ','કડી','SEVA-000008','ffoooof','સેવા બાકી','નવી','n','૨૩ નવે., ૭:૦૭ PM'),
 ('અ','અશ્વિન ચૌધરી','ચાંગોદર','SEVA-000007','fffffff','પાર્કિંગ · ટીમ ૨','સમીક્ષા થઈ','o','૨૨ નવે., ૪:૪૪ AM'),
 ('નિ','નિકુંજ મકવાણા','સાણંદ','SEVA-000006','fooooff','સેવા બાકી','નવી','n','૨૨ નવે., ૩:૩૦ PM'),
 ('હે','હેતલ પંચાલ','ગેપ્પરા','SEVA-000005','oooooho','સેવા બાકી','નવી','n','૨૧ નવે., ૧:૦૩ PM'),
 ('દિ','દિવ્યેશ સોલંકી','બોલ','SEVA-000004','ffffffh','સેવા બાકી','નવી','n','૨૦ નવે., ૧૦:૧૫ AM'),
]
DAYCOUNT = [(sum(r[4][d]!='o' for r in REGS), sum(r[4][d]!='o' and r[7]=='o' for r in REGS), sum(r[4][d]!='o' and r[7]=='n' for r in REGS)) for d in range(7)]   # total, accepted, new — derived from REGS

def dots(s, cur=None):
    m = {'f':'f','h':'h','o':''}
    return '<span class="dots">' + ''.join(f'<i class="{m[c]}{" c" if cur==i else ""}"></i>' for i, c in enumerate(s)) + '</span>'

def daystrip(on=None, ph=False, mid=False):
    h = f'<div class="ds{" ph7" if ph else ""}{" mid" if mid else ""}">'
    for i, (t, a, n) in enumerate(DAYCOUNT):
        pa, pn = int(100*a/10), int(100*n/10)
        if ph:
            h += (f'<div class="d{" on" if on==i else ""}"><div class="h"><small>{WD[i]}</small><b>{DD[i]}</b></div>'
                  f'<div class="bar" style="width:100%"><i style="width:{pa}%"></i><i class="n" style="width:{pn}%"></i></div><div class="s" style="justify-content:center"><b>{gn(t)}</b></div></div>')
        else:
            h += (f'<div class="d{" on" if on==i else ""}"><div class="h"><b>{DD[i]} ફેબ્રુ.</b><small>{WD[i]}</small><em>{gn(t)} જણ</em></div>'
                  f'<div class="bar"><i style="width:{pa}%"></i><i class="n" style="width:{pn}%"></i></div>'
                  f'<div class="s"><span>સ્વીકારી <b>{gn(a)}</b></span><span>નવી <b>{gn(n)}</b></span></div></div>')
    return h + '</div>'

def toolbar(chips_on=0, fcount=0, compact=False):
    ch = [('બધી',13),('નવી',11),('સમીક્ષા થઈ',2),('રદ',0)]
    c = '<div class="chips">' + ''.join(f'<span class="{"on" if i==chips_on else ""}">{t} <b>{gn(n)}</b></span>' for i, (t, n) in enumerate(ch)) + '</div>'
    f = f'<span class="btn ghost fbtn">{ic("filter",18)}ફિલ્ટર' + (f'<span class="n">{gn(fcount)}</span>' if fcount else '') + '</span>'
    extra = '' if compact else f'<span class="btn ghost" title="કૉલમ">{ic("cols",18)}કૉલમ</span><span class="ib" title="નિકાસ (CSV)">{ic("dl",18)}</span>'
    return f'<div class="tb"><div class="srch">{ic("search",18)}નામ, મોબાઇલ કે SEVA-નંબર — લખો તેમ શોધાય</div>{c}{f}{extra}</div>'

def regtable(rows, cols, sel=None, hov=None, cb_on=()):
    W = {'cb':'44px','nm':'26%','sv':'128px','dy':'134px','st':'19%','tm':'150px','pl':'130px','ey':'58px'}
    H = {'cb':'<span class="cb"></span>','nm':'નામ · ગામ','sv':'નોંધણી નંબર','dy':'ઉપલબ્ધ દિવસ','st':'સેવા · ટીમ','tm':'નોંધણી','pl':'સ્થિતિ','ey':''}
    h = '<table class="tbl"><colgroup>' + ''.join(f'<col style="width:{W[c]}">' for c in cols) + '</colgroup><thead><tr>'
    for c in cols:
        h += f'<th class="{"pin" if c in ("pl","ey") else ""}" style="{"right:58px" if c=="pl" and "ey" in cols else ""}">{H[c]}</th>'
    h += '</tr></thead><tbody>'
    for i, r in enumerate(rows):
        av, nm, vil, sv, dy, st, pl, pc, tm = r
        cls = 'sel' if i == sel else ('hov' if i == hov else '')
        h += f'<tr class="{cls}">'
        for c in cols:
            if c == 'cb': h += f'<td><span class="cb {"on" if i in cb_on else ""}">{ic("check",14) if i in cb_on else ""}</span></td>'
            if c == 'nm': h += f'<td><div class="nm"><span class="av">{av}</span><span><b>{nm}</b><small>{vil}</small></span></div></td>'
            if c == 'sv': h += f'<td><span class="sv">{sv}</span></td>'
            if c == 'dy': h += f'<td>{dots(dy)}</td>'
            if c == 'st': h += f'<td class="tm" style="color:{"var(--ink)" if "·" in st else "var(--mut)"}">{st}</td>'
            if c == 'tm': h += f'<td class="tm">{tm}</td>'
            if c == 'pl': h += f'<td class="pin" style="{"right:58px" if "ey" in cols else ""}"><span class="pill {pc}">{pl}</span></td>'
            if c == 'ey': h += f'<td class="pin"><span class="eye">{ic("eye",18)}</span></td>'
        h += '</tr>'
    return h + '</tbody></table>'

def tablewrap(tbl, n=10, total=13, day='બધા'):
    return (f'<div class="tw" style="flex:1"><div class="tt"><b>કુલ {gn(total)} નોંધણી</b><span>· દિવસ: {day}</span><span style="margin-left:auto">{dots("fhooooo")} &nbsp;● આખો દિવસ · ◐ અડધો · ○ નહીં</span></div>'
            f'<div style="flex:1;overflow:hidden">{tbl}</div>'
            f'<div class="pager"><span>{gn(1)}–{gn(n)} બતાવી છે · કુલ {gn(total)}</span><span class="sp"></span><span>પાને</span><span class="inp" style="height:34px;width:64px">{gn(10)} {ic("chevd",14)}</span><span class="pg"><span>{ic("chev",16).replace("m9 6 6 6-6 6","m15 6-6 6 6 6")}</span><span>{ic("chev",16)}</span></span></div></div>')

# ================= LAPTOP 1440 =================
def L_regs():
    body = (phead('કામ','સેવા નોંધણીઓ','વેબસાઇટ પરથી આવેલી સેવા નોંધણી',
                  '<div class="tabs"><span class="on">સેવા નોંધણીઓ</span><span>ઓળખકાર્ડ</span><span>નોંધણી સ્વીકાર</span></div>')
            + toolbar() + daystrip()
            + tablewrap(regtable(REGS[:9], ['cb','nm','sv','dy','st','tm','pl','ey'], hov=1), n=10))
    return shell('નોંધણી', body, 1440, 900)

def detail(r, compact=False):
    av, nm, vil, sv, dy, st, pl, pc, tm = r
    dayrow = '<div class="dayrow">' + ''.join(
        f'<span class="{c if c!="o" else ""}"><b>{DD[i]}</b>{WD[i]}<br>{"આખો" if c=="f" else ("સવાર" if c=="h" else "—")}</span>' for i, c in enumerate(dy)) + '</div>'
    return (f'<div class="det"><div class="hd"><div class="r1"><span class="ph2">{av}</span><span style="min-width:0"><h4>{nm}</h4><small>{sv} · {vil}</small></span>'
            f'<span style="margin-left:auto;display:flex;gap:8px;align-items:center"><span class="pill {pc}">{pl}</span><span class="ib" style="width:38px;height:38px">{ic("x",18)}</span></span></div>'
            f'<div class="left">{ic("clock",16)} આગળનું કામ: નોંધણી તપાસીને સ્વીકારો'
            f'<span class="st"><i>૧</i>સ્વીકાર<u></u><i>૨</i>સેવા<u></u><i>૩</i>કાર્ડ</span></div>'
            f'<div class="qa"><span>{ic("eye",16)}સંપર્ક બતાવો</span><span class="dis">{ic("phone",16)}ફોન કરો</span><span class="dis">{ic("wa",16)}WhatsApp</span><span>{ic("user",16)}ફોટો બતાવો</span></div></div>'
            f'<div class="bd">'
            f'<div class="facts"><div><small>મોબાઇલ</small><b>૯૭••••••૪૯</b></div><div><small>ગામ / શહેર</small><b>{vil}</b></div>'
            f'<div><small>નોંધણી</small><b>{tm}</b></div><div><small>સંમતિ</small><b>નોંધણી ✓ · WhatsApp ✓</b></div>'
            f'<div><small>WhatsApp સંદેશ</small><b>પહોંચ્યો</b></div><div><small>ફૉર્મ</small><b>નવું ફૉર્મ</b></div></div>'
            f'<div class="sec">{ic("cal",15)} ઉપલબ્ધતા · ફેબ્રુઆરી ૨૦૨૭</div>{dayrow}'
            f'<div class="sec">{ic("seva",15)} સેવા અને ટીમ</div>'
            f'<div class="why2">{ic("info",15)}સેવા ફાળવવા માટે પહેલા નોંધણી પાકી કરો.</div>'
            + ('' if compact else
               f'<div class="fold">{ic("note",17)}આંતરિક નોંધ<small>હજી કોઈ નોંધ નથી {ic("chevd",14)}</small></div>'
               f'<div class="fold">{ic("card",17)}ઓળખકાર્ડ<small>તૈયાર નથી {ic("chevd",14)}</small></div>')
            + f'<div class="sec">{ic("clock",15)} પ્રવૃત્તિ</div>'
            f'<div class="tl"><div><span>ઉપલબ્ધતા સુધારી · સુપર એડમિન<small>૨૬ નવે., ૧૦:૦૫ PM</small>'
            f'<span class="diff"><span>૬ ફેબ્રુ.</span><s>આખો દિવસ</s><ins>સવારથી બપોર સુધી</ins></span></span></div>'
            f'<div><span>સંપર્ક વિગત જોઈ · સુપર એડમિન<small>૨૬ નવે., ૧૦:૦૧ PM</small></span></div>'
            f'<div><span>નોંધણી મળી · વેબસાઇટ<small>૨૫ નવે., ૯:૩૧ PM</small></span></div></div>'
            f'</div>'
            f'<div class="ft"><span class="btn p">{ic("check",18)}સમીક્ષા થઈ</span><span class="btn ghost">વિગત સુધારો</span><span class="ib" title="વધુ">{ic("more",18)}</span>'
            f'<span class="sp"></span><span class="btn dng sm">નોંધણી રદ કરો</span></div></div>')

def L_split():
    left = (toolbar(compact=True).replace('નામ, મોબાઇલ કે SEVA-નંબર — લખો તેમ શોધાય','નામ, મોબાઇલ કે SEVA-નંબર') + daystrip(ph=True)
            + tablewrap(regtable(REGS[:9], ['cb','nm','sv','dy','pl'], sel=0), n=10))
    body = (phead('કામ','સેવા નોંધણીઓ','વેબસાઇટ પરથી આવેલી સેવા નોંધણી','<div class="tabs"><span class="on">સેવા નોંધણીઓ</span><span>ઓળખકાર્ડ</span><span>નોંધણી સ્વીકાર</span></div>')
            + f'<div style="flex:1;display:grid;grid-template-columns:1fr 470px;gap:0;min-height:0;margin:0 -24px 0 0">'
            + f'<div style="display:flex;flex-direction:column;gap:14px;min-height:0;padding-right:18px;min-width:0">{left}</div>'
            + detail(REGS[0]) + '</div>')
    return shell('નોંધણી', body, 1440, 900)

D4 = [r for r in REGS if r[4][2] != 'o']
def L_filter():
    pop = (f'<div class="pop" style="left:842px;top:196px;width:380px">'
           f'<h6>ફિલ્ટર</h6>'
           f'<div class="fld">નોંધણીની તારીખ<span class="inp">બધી તારીખ{ic("cal",16)}</span></div>'
           f'<div class="fld">સમય<div class="seg"><span class="on">બધા</span><span>સવાર</span><span>બપોર</span><span>આખો દિવસ</span></div></div>'
           f'<div class="fld">સેવા<span class="inp">બધી સેવા{ic("chevd",16)}</span></div>'
           f'<div class="fld">ટીમ<span class="inp">બધી ટીમ{ic("chevd",16)}</span></div>'
           f'<div style="display:flex;align-items:center;gap:10px;font-weight:600;font-size:14px"><span class="cb on">{ic("check",14)}</span>ફોટો બાકી છે તે જ બતાવો</div>'
           f'<div style="display:flex;align-items:center;gap:10px;font-weight:600;font-size:14px"><span class="sw"></span>ફોટો સાથે યાદી</div>'
           f'<div style="display:flex;gap:8px;align-items:center;border-top:1px solid var(--line);padding-top:12px"><span class="link" style="color:var(--mar);font-weight:600;text-decoration:underline;font-size:14px">બધા ફિલ્ટર સાફ કરો</span><span style="flex:1"></span><span class="btn p">લાગુ કરો</span></div></div>')
    body = (phead('કામ','સેવા નોંધણીઓ','વેબસાઇટ પરથી આવેલી સેવા નોંધણી','<div class="tabs"><span class="on">સેવા નોંધણીઓ</span><span>ઓળખકાર્ડ</span><span>નોંધણી સ્વીકાર</span></div>')
            + toolbar(fcount=1) + daystrip(on=2)
            + tablewrap(regtable(D4, ['cb','nm','sv','dy','st','tm','pl','ey'], cb_on=(1,2)), n=len(D4), total=len(D4), day='૪ ફેબ્રુ.'))
    b = shell('નોંધણી', body, 1440, 900)
    # selection bar replaces nothing until a pick: show it here because 2 are ticked
    sel = (f'<div class="selbar" style="position:absolute;left:272px;right:24px;bottom:66px;z-index:3">{gn(2)} પસંદ કર્યા<span style="flex:1"></span>'
           f'<span class="btn sm">પસંદગી હટાવો</span><span class="btn sm">CSV</span><span class="btn p sm">{ic("check",16)}સમીક્ષા થઈ</span></div>')
    return b[:-6] + sel + pop + '</div>'

def L_dash():
    fest = (f'<div class="fest"><span style="position:relative;z-index:1"><b>મૂર્તિ પ્રાણ પ્રતિષ્ઠા મહોત્સવ</b>'
            f'<small>તા. ૨ થી ૮ ફેબ્રુઆરી, ૨૦૨૭ · પ્રાણ પ્રતિષ્ઠા ૮ ફેબ્રુઆરી, બપોરે ૧૨:૩૯</small></span>'
            f'<span class="stc">સેવા નોંધણી બંધ</span>'
            f'<span class="cd"><span><b>૬૭</b>દિવસ બાકી · મહોત્સવ શરૂ થવામાં</span><span><b>૭૩</b>દિવસ બાકી · પ્રાણ પ્રતિષ્ઠા સુધી</span></span></div>')
    attn = (f'<div class="cardx"><h5>{ic("flag",18)}આજે કરવાનું<a>ટૅપ કરીને સીધું કામ ખોલો</a></h5><div class="attn">'
            f'<div><span class="n">૧૧</span><span><b>સ્વીકાર બાકી</b><small>નવી નોંધણી તપાસો · સૌથી જૂની ૧૫ દિવસથી રાહ જુએ છે</small></span><span class="go">{ic("chev",20)}</span></div>'
            f'<div><span class="n">૨</span><span><b>સેવા બાકી</b><small>સ્વીકારેલી, પણ સેવા ફાળવી નથી</small></span><span class="go">{ic("chev",20)}</span></div>'
            f'<div><span class="n b">૧</span><span><b>WhatsApp સંદેશ નિષ્ફળ</b><small>ફરી મોકલવો કે નહીં તે જુઓ</small></span><span class="go">{ic("chev",20)}</span></div>'
            f'<div><span class="n ok">{ic("check",18)}</span><span><b>લીડર બાકી</b><small>બધું થઈ ગયું</small></span></div></div></div>')
    kp = lambda ico, l, v, of, s, pct, cls='': (f'<div class="kpi"><div class="l"><span class="ico">{ic(ico,17)}</span>{l}</div>'
         f'<div class="v"><b>{v}</b>{f"<small>/ {of}</small>" if of else ""}</div>'
         f'<div class="bar"><i class="{cls}" style="width:{pct}%"></i></div><div class="s">{s}</div></div>')
    kpis = ('<div class="kpis">' + kp('users','કુલ નોંધણી','૧૩','','રદ સિવાય · આ અઠવાડિયે <span class="up">+૮</span>',100,'w')
            + kp('check','સ્વીકારેલી','૨','૧૩','૧૫% નોંધણીમાંથી',15) + kp('seva','સેવા ફાળવેલી','૦','૨','સ્વીકારેલીમાંથી',0)
            + kp('card','ઓળખકાર્ડ તૈયાર','૦','૨','સ્વીકારેલીમાંથી',0) + '</div>')
    bars = ''
    for i, (t, a, n) in enumerate(DAYCOUNT):
        bars += f'<div><div class="c"><i class="a" style="height:{a*10}%"></i><i class="p" style="height:{n*10}%"></i></div><b style="color:var(--ink)">{DD[i]}</b>{WD[i]}</div>'
    chart = (f'<div class="cardx"><h5>{ic("chart",18)}કયા દિવસ માટે કેટલા સ્વયંસેવક<a>અહેવાલ</a></h5><div class="vb">{bars}</div>'
             f'<div class="lg2"><span><i style="background:var(--ok)"></i>સ્વીકારેલી</span><span><i style="background:var(--golds)"></i>સ્વીકાર બાકી</span></div></div>')
    recent = (f'<div class="cardx"><h5>{ic("reg",18)}તાજેતરની નોંધણીઓ<a>બધી જુઓ</a></h5>'
              + ''.join(f'<div class="nm" style="justify-content:space-between"><div class="nm"><span class="av">{r[0]}</span><span><b>{r[1]}</b><small>{r[3]} · {r[8]}</small></span></div><span class="pill {r[7]}">{r[6]}</span></div>' for r in REGS[:4]) + '</div>')
    phases = (f'<div class="cardx"><h5>{ic("list",18)}તૈયારીના તબક્કા<a>હાલ: તબક્કો ૧</a></h5>'
              f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px;font-size:13px">'
              + ''.join(f'<div style="border:{"2px solid var(--mar)" if i==0 else "1px solid var(--line)"};border-radius:12px;padding:8px 10px;background:{"#fff8f2" if i==0 else "#fff"}"><small style="color:var(--mut)">તબક્કો {gn(i+1)}</small><b style="display:block">{t}</b><div class="bar" style="margin-top:6px"><i style="width:{p}%"></i></div></div>'
                        for i, (t, p) in enumerate([('નોંધણી',15),('સેવા યાદી',0),('ક્ષમતા પ્લાનર',0),('ટીમ',0),('મહોત્સવ',0)])) + '</div></div>')
    body = (phead('કામ','ડેશબોર્ડ','શુક્રવાર, ૨૭ નવેમ્બર · આજનું કામ') + fest
            + f'<div style="display:grid;grid-template-columns:1.75fr 1fr;gap:14px;min-height:0">'
            + f'<div style="display:grid;gap:14px;align-content:start">{attn}{kpis}{phases}</div>'
            + f'<div style="display:grid;gap:14px;align-content:start">{chart}{recent}</div></div>')
    return shell('ડેશબોર્ડ', body, 1440, 900)

def L_intake():
    rows = ''
    caps = [(6,20,4,20,3,20),(7,20,5,20,4,20),(9,20,8,20,7,20),(9,20,8,20,7,20),(7,20,6,20,5,20),(8,20,7,20,6,20),(12,20,9,20,8,20)]
    def cap(u, l):
        p = int(100*u/l); cls = 'r' if p >= 90 else ('w' if p >= 60 else '')
        return f'<div class="cap"><div class="t"><span><b>{gn(u)}</b> / {gn(l)}</span><span>{gn(l-u)} બાકી</span></div><div class="bar"><i class="{cls}" style="width:{p}%"></i></div></div>'
    for i, c in enumerate(caps):
        on = i != 6
        rows += (f'<tr><td style="white-space:nowrap"><b>{DD[i]} ફેબ્રુ.</b><small style="display:block;color:var(--mut);font-size:12.5px">{WD[i]}વાર</small></td>'
                 f'<td><span class="sw {"on" if on else ""}"></span> <span style="font-size:13px;font-weight:600;color:{"var(--ok)" if on else "var(--bad)"};margin-left:6px">{"ખુલ્લું" if on else "બંધ"}</span></td>'
                 f'<td>{cap(c[0],c[1])}</td><td>{cap(c[2],c[3])}</td><td>{cap(c[4],c[5])}</td><td><span class="ib" style="width:36px;height:36px">{ic("more",16)}</span></td></tr>')
    tbl = (f'<div class="tw"><table class="it"><thead><tr><th style="width:150px">દિવસ</th><th style="width:150px">નોંધણી</th><th>સવારની સેવા</th><th>બપોર પછીની સેવા</th><th>આખો દિવસ</th><th style="width:56px"></th></tr></thead><tbody>'
           f'<tr class="all"><td><b>બધા દિવસ</b><small style="display:block;color:var(--mut);font-size:12.5px">એક સાથે બદલો</small></td><td><span class="sw on"></span> <span style="font-size:13px;font-weight:600;margin-left:6px">૬ ખુલ્લા · ૧ બંધ</span></td>'
           f'<td class="cons" colspan="3">મર્યાદા એક સાથે બદલવા માટે ⋯ દબાવો. દરેક ફેરફાર કારણ સાથે ઑડિટમાં નોંધાય છે.</td><td><span class="ib" style="width:36px;height:36px">{ic("more",16)}</span></td></tr>'
           + rows + '</tbody></table></div>')
    right = (f'<div style="display:grid;gap:14px;align-content:start">'
             f'<div class="cardx"><h5>{ic("info",18)}અત્યારની સ્થિતિ</h5>'
             f'<div class="attn"><div><span class="n b">{ic("lock",16)}</span><span><b>મેન્યુઅલ બંધ</b><small>હમેશા પહેલું — ખોલીએ ત્યાં સુધી ખુલતું નથી</small></span></div>'
             f'<div><span class="n ok">{ic("check",16)}</span><span><b>દૈનિક મર્યાદા</b><small>પૂર્ણ નથી · રોજ સવારે ૧૨:૦૦ એ ફરી ખૂલે</small></span></div>'
             f'<div><span class="n ok">{ic("check",16)}</span><span><b>કુલ મર્યાદા</b><small>નક્કી નથી</small></span></div></div></div>'
             f'<div class="cardx"><h5>{ic("alert",18)}દિવસ બંધ કરશો તો</h5><div class="note" style="font-size:13.5px;line-height:1.6">'
             f'• વેબસાઇટના ફૉર્મમાં એ દિવસ «ભરાઈ ગયું» દેખાશે.<br>• પહેલેથી આવેલી નોંધણીઓ બદલાશે નહીં.<br>• કારણ લખવું પડશે અને ઑડિટમાં નોંધાશે.</div></div>'
             f'<div class="calc"><span>જરૂર</span><span class="op"></span><b>૧૪૦</b><span>નોંધાયેલા</span><span class="op">−</span><b>૫૮</b><span class="sum">બાકી જગ્યા</span><span class="op sum">=</span><b class="sum">૮૨</b></div></div>')
    body = (phead('કામ','નોંધણી સ્વીકાર','નવી નોંધણીઓ કેટલી અને ક્યારે સ્વીકારવી તેનું નિયંત્રણ','<div class="tabs"><span>સેવા નોંધણીઓ</span><span>ઓળખકાર્ડ</span><span class="on">નોંધણી સ્વીકાર</span></div>')
            + f'<div class="banner w">{ic("lock",20)}<span>બંધ — નવી નોંધણી સ્વીકારાતી નથી.<small style="display:block;font-weight:500">નોંધણીનું સ્વિચ બંધ છે, તેથી નોંધણી બંધ છે.</small></span><span class="sp"></span><span class="btn">નોંધણી ખોલો</span></div>'
            + f'<div style="display:grid;grid-template-columns:1fr 380px;gap:14px;min-height:0">{tbl}{right}</div>')
    return shell('નોંધણી', body, 1440, 900)

def ringcell(i, pct, short, on=False, ph=False):
    col = 'var(--ok)' if pct >= 90 else ('var(--gold)' if pct >= 60 else 'var(--bad)')
    s = '' if ph else (f'<span class="s">{"પૂરું" if short==0 else f"<b>{gn(short)}</b> ખૂટે"}</span>')
    return (f'<div class="rg{" on" if on else ""}"><small>{WD[i]}</small><span class="d">{DD[i]}</span>'
            f'<span class="ring" style="background:conic-gradient({col} {pct}%,#efe5d3 0)"><b>{gn(pct)}%</b></span>{s}</div>')
RINGS = [(95,1),(80,6),(80,25),(70,9),(88,4),(100,0),(76,10)]

def L_att():
    rings = '<div class="rings">' + ''.join(ringcell(i, p, s, on=(i==2)) for i, (p, s) in enumerate(RINGS)) + '</div>'
    teams = [('સ્વાગત અને માર્ગદર્શન','૧૨ / ૧૪','૧૦ / ૧૨','૪'),('ભોજન-પ્રસાદ સેવા','૧૮ / ૨૦','૧૫ / ૨૦','૭'),('પાર્કિંગ વ્યવસ્થા','૬ / ૧૦','૫ / ૧૦','૯'),('જળ સેવા','૮ / ૮','૮ / ૮','૦'),('સુરક્ષા અને વ્યવસ્થા','૧૦ / ૧૨','૯ / ૧૨','૫')]
    tr = '<div class="trow h"><span>ટીમ</span><span>સવાર · ફાળવેલા / જરૂર</span><span>બપોર · ફાળવેલા / જરૂર</span><span>ખૂટે</span><span></span></div>'
    for t, m, a, s in teams:
        tr += (f'<div class="trow"><b style="font-weight:600">{t}</b><span>{m}</span><span>{a}</span>'
               f'<span>{"<span class=\"pill o\">પૂરું</span>" if s=="૦" else f"<span class=\"pill r\">{s} ખૂટે</span>"}</span><span style="color:var(--mar)">{ic("chev",18)}</span></div>')
    left = f'<div class="tw" style="flex:none"><div class="tt"><b>૪ ફેબ્રુઆરી, ગુરુવાર</b><span>· ટીમ પ્રમાણે</span><span style="margin-left:auto">મહોત્સવ શરૂ થાય ત્યારે અહીં સાચી હાજરી દેખાશે</span></div>{tr}</div>'
    right = (f'<div style="display:grid;gap:14px;align-content:start"><div class="cardx"><h5>{ic("flag",18)}ધ્યાન આપવાનું</h5><div class="attn">'
             f'<div><span class="n b">૯</span><span><b>પાર્કિંગ વ્યવસ્થા · ૪ ફેબ્રુ.</b><small>સવારમાં ૪, બપોરમાં ૫ ખૂટે</small></span><span class="btn sm" style="margin-left:auto">સોંપો</span></div>'
             f'<div><span class="n">૭</span><span><b>ભોજન-પ્રસાદ સેવા · ૪ ફેબ્રુ.</b><small>બપોરમાં ૫ ખૂટે</small></span><span class="btn sm" style="margin-left:auto">સોંપો</span></div></div></div>'
             f'<div class="cardx"><h5>{ic("info",18)}કેવી રીતે ગણાયું · ૪ ફેબ્રુ.</h5><div class="calc"><span>બધી ટીમની જરૂર</span><span class="op"></span><b>૧૨૬</b>'
             f'<span>ફાળવેલા સ્વયંસેવક</span><span class="op">−</span><b>૧૦૧</b><span>એ દિવસે રજા</span><span class="op">+</span><b>૦</b>'
             f'<span class="sum">ખૂટે</span><span class="op sum">=</span><b class="sum">૨૫</b></div><div class="note">એક સ્વયંસેવક સવાર અને બપોર બંનેમાં હોય તો બંને ખાનામાં ગણાય છે.</div></div>'
             f'<span class="btn p" style="justify-content:center;height:48px">{ic("qr",20)}QR સ્કેન કરો</span></div>')
    body = (phead('મહોત્સવ તૈયારી','મહોત્સવ દિવસ · હાજરી','ઓળખકાર્ડનો QR સ્કેન કરીને અથવા યાદીમાંથી',
                  '<div class="tabs"><span>ટીમો</span><span class="on">મહોત્સવ દિવસ · હાજરી</span><span>સ્વયંસેવક ઉપલબ્ધતા</span><span>તારીખ મુજબ ક્ષમતા</span></div>')
            + rings + f'<div style="display:grid;grid-template-columns:1fr 400px;gap:14px;min-height:0">{left}{right}</div>')
    return shell('ટીમો અને હાજરી', body, 1440, 900)

# ================= TABLET =================
def T_regs():
    body = (phead('કામ','સેવા નોંધણીઓ','') + toolbar(compact=True) + daystrip(mid=True)
            + tablewrap(regtable(REGS[:8], ['cb','nm','sv','dy','pl','ey']), n=10))
    return shell('નોંધણી', body, 1024, 768, rail=True)

def T_detail():
    b = shell('નોંધણી', phead('કામ','સેવા નોંધણીઓ','') + toolbar(compact=True) + daystrip(mid=True)
              + tablewrap(regtable(REGS[:8], ['cb','nm','sv','dy','pl','ey'], sel=0), n=10), 1024, 768, rail=True)
    over = f'<div class="scrim"></div><div style="position:absolute;top:0;right:0;bottom:0;width:540px;z-index:5;box-shadow:-12px 0 30px rgba(40,20,10,.25)">{detail(REGS[0], compact=True)}</div>'
    return b[:-6] + over + '</div>'

def narrow(h):
    h = h.replace('નામ, SEVA નંબર, મોબાઇલના છેલ્લા ૪ અંક કે પાનું શોધો<kbd>Ctrl K</kbd>', 'નામ, SEVA નંબર કે પાનું શોધો')
    return h.replace('નામ, મોબાઇલ કે SEVA-નંબર — લખો તેમ શોધાય', 'નામ, મોબાઇલ કે SEVA-નંબર')

def T_regs_p():
    rows = ''
    for r in REGS[:9]:
        rows += (f'<div class="prow" style="padding:8px 4px"><span class="av" style="width:40px;height:40px">{r[0]}</span><span class="m"><b>{r[1]}</b><small>{r[3]} · {r[2]}</small></span>'
                 f'{dots(r[4])}<span class="pill {r[7]}" style="margin-left:10px">{r[6]}</span><span class="eye" style="margin-left:6px;width:40px;height:40px">{ic("eye",18)}</span></div>')
    body = (phead('કામ','સેવા નોંધણીઓ','') + toolbar(compact=True).replace('flex:1 1 280px','') + daystrip(ph=True)
            + f'<div class="tw" style="flex:1;padding:0 12px"><div class="tt" style="margin:0 -12px"><b>કુલ ૧૩ નોંધણી</b></div>{rows}</div>')
    return narrow(shell('નોંધણી', body, 834, 1112, rail=True))

def T_dash():
    fest = (f'<div class="fest"><span style="position:relative;z-index:1"><b>મૂર્તિ પ્રાણ પ્રતિષ્ઠા મહોત્સવ</b><small>તા. ૨ થી ૮ ફેબ્રુઆરી, ૨૦૨૭</small></span>'
            f'<span class="stc" style="background:var(--warnbg);position:relative;z-index:1;margin-left:auto">સેવા નોંધણી બંધ</span><span class="cd" style="margin-left:0"><span><b>૬૭</b>દિવસ બાકી</span></span></div>')
    d = L_dash()
    # reuse cards from laptop body by regenerating pieces quickly
    attn = d[d.index('<div class="cardx"><h5>'):d.index('<div class="kpis">')]
    kp = d[d.index('<div class="kpis">'):d.index('<div class="cardx"><h5>', d.index('<div class="kpis">'))]
    kp = kp.replace('repeat(4,1fr)', 'repeat(2,1fr)').replace('<div class="kpis">', '<div class="kpis" style="grid-template-columns:repeat(2,1fr)">')
    chart_s = d.index('કયા દિવસ માટે')
    chart = d[d.rindex('<div class="cardx">', 0, chart_s):d.index('<div class="cardx">', chart_s)]
    body = phead('કામ','ડેશબોર્ડ','શુક્રવાર, ૨૭ નવેમ્બર · આજનું કામ') + fest + attn + kp + chart
    return narrow(shell('ડેશબોર્ડ', body, 834, 1112, rail=True))

# ================= PHONE 390 =================
def phone(title, grp, body, nav=1):
    navs = [('dash','ડેશબોર્ડ'),('reg','નોંધણી'),('lock','નિયંત્રણ'),('pin','પધરામણી'),('menu','વધુ')]
    n = '<div class="pnav">' + ''.join(f'<div class="{"on" if i==nav else ""}">{ic(k,22)}{t}{"<span class=bd>૧૧</span>" if k=="reg" else ""}</div>' for i, (k, t) in enumerate(navs)) + '</div>'
    return (f'<div class="board phone" style="--mandala:url(&quot;{MANDALA}&quot;)"><div class="pbar"><img src="{EMB_RED}" alt=""><span class="t"><small>{grp}</small><b>{title}</b></span>'
            f'<span class="ib">{ic("bell",19)}<span class="dot"></span></span></div><div class="pbody">{body}</div>{n}</div>')

def P_intake():
    rows = ''
    caps = [(6,20),(7,20),(9,20),(9,20),(7,20),(8,20),(12,20)]
    for i, (u, l) in enumerate(caps):
        on = i != 6; p = int(100*u/l)
        rows += (f'<div class="prow" style="min-height:48px;padding-top:4px;padding-bottom:4px"><span style="width:52px;text-align:center;line-height:1.15"><b style="font-size:18px;display:block">{DD[i]}</b><small style="color:var(--mut);font-size:12px">{WD[i]}</small></span>'
                 f'<span class="m"><b style="font-size:14px">{gn(u)} / {gn(l)} · આખો દિવસ</b><div class="bar" style="margin-top:5px"><i class="{"w" if p>=60 else ""}" style="width:{p}%"></i></div></span>'
                 f'<span class="sw {"on" if on else ""}" style="width:52px;height:30px"></span></div>')
    body = (f'<div class="banner w" style="padding:10px 12px;font-size:14px">{ic("lock",18)}<span>નોંધણી બંધ છે<small style="display:block;font-weight:500;font-size:12.5px">નોંધણીનું સ્વિચ બંધ છે</small></span><span class="sp"></span><span class="btn sm">ખોલો</span></div>'
            f'<div class="pc"><h5>{ic("cal",18)}દિવસ પ્રમાણે<span style="margin-left:auto;font-size:13px;color:var(--mut);font-weight:600">૬ ખુલ્લા · ૧ બંધ</span></h5>'
            f'<div class="prow" style="background:#fffaf1;margin:0 -14px;padding:6px 14px"><span class="m"><b>બધા દિવસ</b></span><span class="sw on" style="width:52px;height:30px"></span></div>{rows}</div>'
            f'<div class="note">{ic("info",14).replace("class=\"i \"","class=\"i\" style=\"display:inline;vertical-align:-2px\"")} દિવસ બંધ કરવાથી વેબસાઇટના ફૉર્મમાં એ દિવસ «ભરાઈ ગયું» દેખાશે; આવેલી નોંધણીઓ બદલાતી નથી.</div>')
    return phone('નોંધણી સ્વીકાર', 'કામ', body, nav=1)

def P_att():
    rings = '<div class="rings ph7">' + ''.join(ringcell(i, p, s, on=(i==2), ph=True) for i, (p, s) in enumerate(RINGS)) + '</div>'
    teams = [('પાર્કિંગ વ્યવસ્થા','૧૧ / ૨૦ ફાળવેલા','૯ ખૂટે','r'),('ભોજન-પ્રસાદ સેવા','૩૩ / ૪૦ ફાળવેલા','૭ ખૂટે','r'),('સુરક્ષા અને વ્યવસ્થા','૧૯ / ૨૪ ફાળવેલા','૫ ખૂટે','r'),('સ્વાગત અને માર્ગદર્શન','૨૨ / ૨૬ ફાળવેલા','૪ ખૂટે','w'),('જળ સેવા','૧૬ / ૧૬ ફાળવેલા','પૂરું','o')]
    rows = ''.join(f'<div class="prow"><span class="m"><b>{t}</b><small>{s}</small></span><span class="pill {c}">{x}</span><span style="color:var(--mar)">{ic("chev",18)}</span></div>' for t, s, x, c in teams)
    body = (rings + f'<div class="pc"><h5>{ic("flag",18)}૪ ફેબ્રુ. · ગુરુવાર<span style="margin-left:auto;font-size:13px;color:var(--bad);font-weight:700">૨૫ ખૂટે</span></h5>{rows}</div>'
            f'<div class="fold" style="background:#fff">{ic("info",17)}કેવી રીતે ગણાયું<small style="white-space:nowrap;display:inline-flex;align-items:center;gap:4px">૧૨૬ − ૧૦૧ = ૨૫ {ic("chevd",14)}</small></div>'
            f'<span class="btn p" style="justify-content:center;height:48px">{ic("qr",20)}QR સ્કેન કરો</span>')
    return phone('મહોત્સવ દિવસ · હાજરી', 'મહોત્સવ તૈયારી', body, nav=4)

def P_dash():
    body = (f'<div class="fest" style="padding:10px 14px"><span style="position:relative;z-index:1"><b style="font-size:15px">મૂર્તિ પ્રાણ પ્રતિષ્ઠા મહોત્સવ</b><small>૨–૮ ફેબ્રુઆરી, ૨૦૨૭</small></span><span class="cd"><span><b>૬૭</b>દિવસ</span></span></div>'
            f'<div class="pc"><h5>{ic("flag",18)}આજે કરવાનું</h5><div class="attn">'
            f'<div><span class="n">૧૧</span><span><b>સ્વીકાર બાકી</b><small>નવી નોંધણી તપાસો</small></span><span class="go">{ic("chev",20)}</span></div>'
            f'<div><span class="n">૨</span><span><b>સેવા બાકી</b><small>સેવા યાદી પછી</small></span><span class="go">{ic("chev",20)}</span></div>'
            f'<div><span class="n b">૧</span><span><b>WhatsApp નિષ્ફળ</b><small>ફરી મોકલવો કે નહીં</small></span><span class="go">{ic("chev",20)}</span></div></div></div>'
            f'<div class="kpis" style="grid-template-columns:1fr 1fr;gap:10px">'
            f'<div class="kpi"><div class="l">કુલ નોંધણી</div><div class="v"><b>૧૩</b></div><div class="s">રદ સિવાય</div></div>'
            f'<div class="kpi"><div class="l">સ્વીકારેલી</div><div class="v"><b>૨</b><small>/ ૧૩</small></div><div class="bar"><i style="width:15%"></i></div></div>'
            f'<div class="kpi"><div class="l">સેવા ફાળવેલી</div><div class="v"><b>૦</b><small>/ ૨</small></div><div class="bar"><i style="width:0"></i></div></div>'
            f'<div class="kpi"><div class="l">ઓળખકાર્ડ</div><div class="v"><b>૦</b><small>/ ૨</small></div><div class="bar"><i style="width:0"></i></div></div></div>')
    return phone('ડેશબોર્ડ', 'શ્રી વિહત મેલડી ધામ', body, nav=0)
