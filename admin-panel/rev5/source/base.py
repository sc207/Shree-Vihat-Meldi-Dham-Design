# Revision 5.0 — shared styles, icons and building blocks (laptop, tablet, phone)
import base64, os
HERE = os.path.dirname(os.path.abspath(__file__))
def b64(name, mime):
    return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(HERE, name), 'rb').read()).decode()
EMB_LIGHT = b64('emb-light-96.png', 'image/png')
EMB_RED = b64('emb-red-96.png', 'image/png')
MANDALA = b64('mandala.svg', 'image/svg+xml')


FD = os.path.join(HERE, 'node_modules', '@fontsource')
def _ff(fam, path, w, rng):
    data = base64.b64encode(open(os.path.join(FD, path), 'rb').read()).decode()
    return f'@font-face{{font-family:"{fam}";font-weight:{w};font-style:normal;font-display:swap;src:url(data:font/woff2;base64,{data}) format("woff2");unicode-range:{rng}}}'
GU = 'U+0951-0952,U+0964-0965,U+0A80-0AFF,U+200C-200D,U+20B9,U+25CC,U+A830-A839'
LA = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
FONTS = ''.join([_ff('Hind Vadodara', f'hind-vadodara/files/hind-vadodara-gujarati-{w}-normal.woff2', w, GU) for w in (400,500,600,700)]
              + [_ff('Hind Vadodara', f'hind-vadodara/files/hind-vadodara-latin-{w}-normal.woff2', w, LA) for w in (400,600,700)]
              + [_ff('Noto Serif Gujarati', f'noto-serif-gujarati/files/noto-serif-gujarati-gujarati-{w}-normal.woff2', w, GU) for w in (600,700)])

def gn(n):
    return ''.join('૦૧૨૩૪૫૬૭૮૯'[int(c)] if c.isdigit() else c for c in str(n))

# ---------- icons (24px stroke) ----------
P = {
 'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 'filter':'<path d="M4 6h16M7 12h10M10 18h4"/>',
 'eye':'<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'x':'<path d="M6 6l12 12M18 6 6 18"/>',
 'check':'<path d="m5 12 5 5 9-10"/>',
 'chev':'<path d="m9 6 6 6-6 6"/>',
 'chevd':'<path d="m6 9 6 6 6-6"/>',
 'more':'<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
 'dash':'<rect x="3" y="3" width="7" height="8" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="15" width="7" height="6" rx="1.5"/>',
 'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'reg':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c1-3.6 3.6-5.5 6.5-5.5s5.5 1.9 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.5c2 .7 3.3 2.6 3.8 5.5"/>',
 'list':'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
 'chart':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'gear':'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
 'out':'<path d="M14 4h5v16h-5M10 8l-4 4 4 4M6 12h10"/>',
 'bell':'<path d="M6 16V11a6 6 0 1 1 12 0v5l2 2H4l2-2zM10 21h4"/>',
 'star':'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 'cols':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M15 4v16"/>',
 'dl':'<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
 'phone':'<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 'wa':'<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.3 2 2.5 4.2 4.5 4.5l1-1.2 1.8.8c-.2 1-1 1.8-2 1.8A6 6 0 0 1 8 9.2c0-1 .8-1.8 1.8-2l.8 1.8z"/>',
 'map':'<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'alert':'<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17v.5"/>',
 'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
 'card':'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M6 16c.6-1.4 1.7-2.2 3-2.2s2.4.8 3 2.2M14 10h4M14 13h3"/>',
 'note':'<path d="M5 3h10l4 4v14H5z"/><path d="M14 3v5h5M8 13h8M8 17h5"/>',
 'qr':'<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3h-3zM20 14v.5M14 20h.5M17.5 17.5H21V21"/>',
 'flag':'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'seva':'<path d="M7 11V7a5 5 0 0 1 10 0v4M5 11h14v10H5z"/>',
 'rail':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/>',
 'kbd':'<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.5M10 10h.5M14 10h.5M18 10h.5M7 14h10"/>',
 'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
 'plus':'<path d="M12 5v14M5 12h14"/>',
 'undo':'<path d="M9 7 4 12l5 5"/><path d="M4 12h10a6 6 0 0 1 0 12h-1"/>',
}
def ic(k, s=18, cls=''):
    return f'<svg class="i {cls}" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[k]}</svg>'

CSS = r'''
:root{--mar:#741A32;--mar2:#5C1227;--bur:#481022;--bur2:#5a1a2c;--gold:#B78A35;--golds:#E2C27A;--goldi:#86621F;
--iv:#FBF7EF;--cream:#F2E6D2;--card:#FFFDF8;--ink:#29272A;--mut:#675A51;--line:#E4D6BE;--lines:#9C8A73;
--ok:#1F5F5B;--okbg:#E3F1EF;--bad:#B03A1E;--badbg:#FBE7E1;--warn:#7A4A0E;--warnbg:#FBEFD6;--info:#1F4E79;--infobg:#E5EEF7;--off:#5A524C;--offbg:#EFEAE3;
--serif:"Noto Serif Gujarati",serif;--body:"Hind Vadodara",sans-serif}
*{box-sizing:border-box}
html,body{margin:0;background:#e9e3d8;color:var(--ink);font:15px/1.5 var(--body)}
.i{flex:none;display:block}
/* gallery */
.gal{max-width:1560px;margin:0 auto;padding:28px 24px 80px}
.gal>h1{font:700 30px/1.3 var(--serif);color:var(--mar);margin:0 0 4px}
.gal>.lead{color:var(--mut);max-width:980px;margin:0 0 18px}
.grp{margin:44px 0 14px;font:700 22px/1.3 var(--serif);color:var(--mar);border-bottom:2px solid var(--gold);padding-bottom:6px}
.item{margin:0 0 34px}
.item h2{font:700 17px/1.4 var(--body);margin:0 0 8px;display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.item h2 i{font-style:normal;background:var(--mar);color:#fff;border-radius:6px;font-size:12px;padding:1px 8px}
.item h2 small{color:var(--mut);font-weight:500;font-size:13px}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:8px 22px;margin:10px 0 0;max-width:1440px;font-size:13.5px;color:var(--mut)}
.why div b{color:var(--ink)}
.why .ba{color:var(--ok);font-weight:600}
.board{position:relative;overflow:hidden;background:var(--iv);border-radius:12px;box-shadow:0 6px 24px rgba(60,30,10,.16);flex:none}
.row2{display:flex;gap:26px;align-items:flex-start;flex-wrap:wrap}
/* app shell */
.app{display:grid;height:100%;grid-template-columns:248px 1fr}
.app.rl{grid-template-columns:72px 1fr}
.sb{background:linear-gradient(180deg,var(--bur) 0%,#3c0d1c 100%);color:#f3e6d6;display:flex;flex-direction:column;padding:14px 12px;gap:2px;position:relative;overflow:hidden}
.sb .brand{display:flex;gap:10px;align-items:center;padding:4px 6px 14px;border-bottom:1px solid rgba(226,194,122,.25);margin-bottom:8px}
.sb .brand img{width:34px;height:34px}
.sb .brand b{display:block;font:700 15px/1.25 var(--serif);color:#fff}
.sb .brand small{font-size:12px;color:#d9c3a8}
.sb .g{font-size:12px;color:var(--golds);margin:12px 8px 4px;font-weight:600}
.sb a{display:flex;align-items:center;gap:10px;color:#f3e6d6;text-decoration:none;font-size:15px;padding:8px 10px;border-radius:10px;min-height:40px}
.sb a.on{background:var(--iv);color:var(--mar);font-weight:700}
.sb a .bd{margin-left:auto;background:var(--golds);color:var(--bur);border-radius:10px;font-size:12px;font-weight:700;padding:0 7px}
.sb a .st{margin-left:auto;color:#a88b6b;opacity:.8}
.sb a.on .st{color:var(--gold)}
.sb .fav{font-size:12px;color:var(--golds);margin:6px 8px 2px;display:flex;align-items:center;gap:6px}
.sb .foot{margin-top:auto;border-top:1px solid rgba(226,194,122,.25);padding-top:10px;display:flex;gap:10px;align-items:center;font-size:13px}
.sb .foot small{font-size:12px}
.sb .foot .av{width:32px;height:32px;border-radius:50%;background:var(--golds);color:var(--bur);display:grid;place-items:center;font-weight:700}
.sb.rail{padding:12px 8px;align-items:center}
.sb.rail a{flex-direction:column;gap:2px;font-size:11.5px;padding:7px 2px;width:60px;text-align:center;line-height:1.2;min-height:54px;justify-content:center}
.sb.rail .brand{border:0;padding:2px 0 10px;justify-content:center}
.main{display:flex;flex-direction:column;min-width:0;overflow:hidden}
.top{height:60px;flex:none;display:flex;align-items:center;gap:12px;padding:0 24px;border-bottom:1px solid var(--line);background:var(--iv)}
.srch{flex:1;max-width:520px;height:42px;border:1px solid var(--lines);border-radius:22px;background:#fff;display:flex;align-items:center;gap:10px;padding:0 14px;color:var(--mut);font-size:14px}
.srch kbd{margin-left:auto;font:600 12px var(--body);border:1px solid var(--line);border-radius:6px;padding:1px 6px;color:var(--mut);background:var(--iv)}
.ib{width:42px;height:42px;border:1px solid var(--line);border-radius:50%;display:grid;place-items:center;background:#fff;color:var(--mar);position:relative;flex:none}
.ib .dot{position:absolute;top:8px;right:9px;width:8px;height:8px;border-radius:50%;background:var(--bad);border:2px solid #fff}
.content{flex:1;overflow:hidden;padding:18px 24px 0;display:flex;flex-direction:column;gap:14px;min-height:0}
.ph{display:flex;align-items:flex-end;gap:14px}
.ph .t small{display:block;font-size:12px;color:var(--goldi);font-weight:600}
.ph .t h3{margin:0;font:700 26px/1.25 var(--serif);color:var(--mar)}
.ph .t p{margin:2px 0 0;color:var(--mut);font-size:13.5px}
.ph .sp{flex:1}
.btn{height:42px;border-radius:21px;padding:0 18px;display:inline-flex;align-items:center;gap:8px;font:600 14.5px var(--body);border:1.5px solid var(--mar);color:var(--mar);background:#fff;white-space:nowrap;flex:none}
.btn.p{background:var(--mar);color:#fff}
.btn.sm{height:36px;padding:0 13px;font-size:13.5px}
.btn.ghost{border-color:var(--line);color:var(--ink)}
.btn.dng{border-color:#e7b9ac;color:var(--bad);background:var(--badbg)}
.tabs{display:flex;gap:6px}
.tabs span{height:36px;padding:0 15px;border-radius:18px;border:1px solid var(--line);display:flex;align-items:center;font-weight:600;font-size:14px;background:#fff;color:var(--ink)}
.tabs .on{background:var(--mar);border-color:var(--mar);color:#fff}
/* toolbar */
.tb{display:flex;gap:10px;align-items:center;flex-wrap:nowrap}
.tb .srch{max-width:none;flex:1 1 280px;border-radius:12px;height:42px}
.chips{display:flex;gap:6px;flex:none}
.chips span{height:38px;padding:0 13px;border-radius:19px;border:1px solid var(--line);background:#fff;display:flex;gap:7px;align-items:center;font-weight:600;font-size:14px;white-space:nowrap}
.chips span b{font-weight:700;color:var(--mut)}
.chips .on{background:var(--mar);border-color:var(--mar);color:#fff}.chips .on b{color:#f3d9c9}
.fbtn{position:relative}
.fbtn .n{position:absolute;top:-5px;right:-5px;background:var(--gold);color:#fff;border-radius:9px;font-size:11.5px;min-width:19px;height:19px;display:grid;place-items:center;font-weight:700;font-size:12px}
/* day strip */
.ds{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.ds .d{background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 10px 9px;display:grid;gap:3px;min-height:64px}
.ds .d.on{border:2px solid var(--mar);background:#fff8f2}
.ds .d .h{display:flex;align-items:baseline;gap:6px}
.ds .d .h b{font:700 19px/1 var(--body)}
.ds .d .h small{color:var(--mut);font-size:12px}
.ds .d .h em{margin-left:auto;font-style:normal;font-size:12.5px;color:var(--mut);font-weight:600}
.bar{height:6px;border-radius:3px;background:#efe5d3;overflow:hidden;display:flex}
.bar i{display:block;height:100%;background:var(--ok)}
.bar i.n{background:#7aa3c7}.bar i.w{background:var(--gold)}.bar i.r{background:var(--mar)}
.ds .d .s{font-size:12px;color:var(--mut);display:flex;gap:8px}
.ds .d .s b{color:var(--ink)}
/* table */
.tw{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;min-height:0}
.tw .tt{display:flex;align-items:center;gap:10px;padding:9px 14px;border-bottom:1px solid var(--line);font-size:13.5px;color:var(--mut)}
.tw .tt b{color:var(--ink)}
.tbl{width:100%;border-collapse:separate;border-spacing:0;font-size:14px;table-layout:fixed}
.tbl th{position:sticky;top:0;background:#faf3e6;text-align:left;font-size:12.5px;color:var(--mut);font-weight:600;padding:9px 10px;border-bottom:1px solid var(--line);white-space:nowrap}
.tbl td{padding:8px 10px;border-bottom:1px solid #f1e8d8;vertical-align:middle;height:56px}
.tbl tr.sel td{background:#fbf1e6}
.tbl tr.hov td{background:#fffaf1}
.tbl .pin{position:sticky;right:0;background:#fff;box-shadow:-8px 0 10px -8px rgba(60,30,10,.18)}
.tbl th.pin{background:#faf3e6}
.tbl tr.sel .pin{background:#fbf1e6}
.cb{width:20px;height:20px;border:1.5px solid var(--lines);border-radius:5px;display:inline-grid;place-items:center;background:#fff;vertical-align:middle}
.cb.on{background:var(--mar);border-color:var(--mar);color:#fff}
.nm{display:flex;gap:10px;align-items:center;min-width:0}
.av{width:34px;height:34px;border-radius:50%;background:var(--cream);color:var(--mar);display:grid;place-items:center;font-weight:700;font-size:14px;flex:none}
.nm span{min-width:0}
.nm b{display:block;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nm small{display:block;color:var(--mut);font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sv{font:600 13.5px var(--body);color:var(--mar);white-space:nowrap}
.dots{display:flex;gap:4px;align-items:center}
.dots i{width:13px;height:13px;border-radius:50%;border:1.5px solid #cbbba0;display:block;flex:none}
.dots i.f{background:var(--ok);border-color:var(--ok)}
.dots i.h{background:linear-gradient(90deg,var(--ok) 50%,#fff 50%);border-color:var(--ok)}
.dots i.c{outline:2px solid var(--gold);outline-offset:1px}
.pill{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 10px;border-radius:13px;font-size:13px;font-weight:600;white-space:nowrap}
.pill::before{content:"";width:7px;height:7px;border-radius:50%;background:currentColor}
.pill.n{background:var(--infobg);color:var(--info)}.pill.o{background:var(--okbg);color:var(--ok)}.pill.r{background:var(--badbg);color:var(--bad)}.pill.w{background:var(--warnbg);color:var(--warn)}.pill.x{background:var(--offbg);color:var(--off)}
.tm{font-size:13px;color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.eye{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;color:var(--mar);background:#fff}
.pager{display:flex;align-items:center;gap:10px;padding:9px 14px;font-size:13.5px;color:var(--mut);border-top:1px solid var(--line);margin-top:auto;background:#fff}
.pager .sp{flex:1}
.pager .pg{display:flex;gap:4px}.pager .pg span{width:34px;height:34px;border:1px solid var(--line);border-radius:9px;display:grid;place-items:center}
.selbar{display:flex;align-items:center;gap:10px;background:var(--bur);color:#fff;border-radius:12px;padding:8px 10px 8px 16px;font-weight:600}
.selbar .btn{border-color:rgba(255,255,255,.5);color:#fff;background:transparent}
.selbar .btn.p{background:var(--golds);color:var(--bur);border-color:var(--golds)}
/* detail */
.det{background:#fff;border-left:1px solid var(--line);display:flex;flex-direction:column;min-height:0;height:100%}
.det .hd{padding:16px 18px 12px;border-bottom:1px solid var(--line);display:grid;gap:10px}
.det .hd .r1{display:flex;gap:12px;align-items:center}
.det .hd .ph2{width:52px;height:60px;border-radius:26px 26px 8px 8px;background:var(--cream);color:var(--mar);display:grid;place-items:center;font:700 20px var(--serif);border:2px solid var(--golds);flex:none}
.det .hd h4{margin:0;font:700 19px/1.3 var(--body)}
.det .hd .r1 small{color:var(--mut);font-size:13px}
.left{display:flex;align-items:center;gap:8px;background:var(--warnbg);color:var(--warn);border-radius:10px;padding:8px 12px;font-size:13.5px;font-weight:600}
.left .st{display:flex;align-items:center;gap:6px;margin-left:auto;font-size:12.5px;font-weight:600}
.left .st i{font-style:normal;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:12px;border:1.5px solid #d9b77a;background:#fff}
.left .st i.d{background:var(--ok);border-color:var(--ok);color:#fff}
.left .st u{text-decoration:none;width:14px;height:1.5px;background:#d9b77a}
.qa{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.qa span{height:46px;border:1px solid var(--line);border-radius:12px;display:flex;align-items:center;justify-content:center;gap:7px;font-size:13.5px;font-weight:600;color:var(--mar);background:#fff}
.qa span.dis{color:#b3a593;background:#faf6ef}
.det .bd{flex:1;overflow:hidden;padding:14px 18px;display:grid;gap:14px;align-content:start}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px}
.facts div small{display:block;font-size:12.5px;color:var(--mut)}
.facts div b{font-weight:600;font-size:15px}
.sec{font-size:12.5px;font-weight:700;color:var(--goldi);letter-spacing:.2px;display:flex;align-items:center;gap:6px}
.dayrow{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
.dayrow span{border:1px solid var(--line);border-radius:10px;padding:6px 4px;text-align:center;font-size:12px;color:var(--mut);display:grid;gap:2px}
.dayrow span b{font-size:15px;color:var(--ink)}
.dayrow span.f{background:var(--okbg);border-color:#b8d6d2;color:var(--ok)}
.dayrow span.h{background:linear-gradient(180deg,var(--okbg) 50%,#fff 50%);border-color:#b8d6d2;color:var(--ok)}
.tl{display:grid;gap:10px;font-size:13.5px}
.tl div{display:grid;grid-template-columns:14px 1fr;gap:10px}
.tl div::before{content:"";width:9px;height:9px;border-radius:50%;background:var(--gold);margin-top:6px}
.tl small{color:var(--mut);display:block;font-size:12.5px}
.diff{display:grid;grid-template-columns:auto 1fr 1fr;gap:4px 12px;background:#faf6ef;border-radius:10px;padding:8px 12px;font-size:13px;margin-top:4px}
.diff s{color:#9b8f85}.diff ins{text-decoration:none;color:var(--ok);font-weight:600}
.det .ft{border-top:1px solid var(--line);padding:12px 18px;display:flex;gap:8px;align-items:center;background:#fff}
.det .ft .sp{flex:1}
.why2{font-size:12.5px;color:var(--mut);display:flex;gap:6px;align-items:center}
.fold{border:1px solid var(--line);border-radius:12px;padding:10px 12px;display:flex;align-items:center;gap:8px;font-weight:600;font-size:14px}
.fold small{color:var(--mut);font-weight:500;margin-left:auto}
/* cards & kpi */
.cardx{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;display:grid;gap:10px;align-content:start}
.cardx h5{margin:0;font:700 16px var(--body);display:flex;align-items:center;gap:8px}
.cardx h5 a{margin-left:auto;font-size:13px;color:var(--mar);font-weight:600;text-decoration:none}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.kpi{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;display:grid;gap:6px}
.kpi .l{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--mut);font-weight:600}
.kpi .l .ico{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;background:var(--cream);color:var(--mar)}
.kpi .v{display:flex;align-items:baseline;gap:6px}
.kpi .v b{font:700 28px/1 var(--body)}
.kpi .v small{color:var(--mut);font-size:13px}
.kpi .s{font-size:12.5px;color:var(--mut)}
.kpi .s .up{color:var(--ok);font-weight:700}.kpi .s .dn{color:var(--bad);font-weight:700}
.attn{display:grid}
.attn div{display:flex;align-items:center;gap:12px;padding:10px 4px;border-top:1px solid #f1e8d8}
.attn div:first-child{border-top:0}
.attn .n{min-width:44px;height:36px;border-radius:10px;display:grid;place-items:center;font:700 18px var(--body);background:var(--warnbg);color:var(--warn)}
.attn .n.ok{background:var(--okbg);color:var(--ok)}.attn .n.b{background:var(--badbg);color:var(--bad)}
.attn span b{display:block;font-weight:600}.attn span small{color:var(--mut);font-size:12.5px}
.attn .go{margin-left:auto;color:var(--mar)}
.fest{display:flex;align-items:center;gap:16px;background:linear-gradient(110deg,var(--bur) 0%,var(--mar) 70%,#8e2a43 100%);color:#fff;border-radius:16px;padding:12px 18px;position:relative;overflow:hidden}
.fest::after{content:"";position:absolute;right:-60px;top:-90px;width:300px;height:300px;-webkit-mask:var(--mandala) center/contain no-repeat;mask:var(--mandala) center/contain no-repeat;background:#fff;opacity:.12}
.fest b{font:700 17px var(--serif)}
.fest small{display:block;color:#f2d9c4;font-size:12.5px}
.fest .cd{display:flex;gap:8px;margin-left:auto;position:relative;z-index:1}
.fest .cd span{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:10px;padding:4px 10px;font-size:12px;color:#f2d9c4;display:flex;gap:6px;align-items:baseline}
.fest .cd span b{font:700 18px var(--body);color:#fff}
.stc{display:inline-flex;align-items:center;gap:6px;background:#fff3dc;color:var(--warn);border-radius:14px;padding:4px 11px;font-size:13px;font-weight:700;position:relative;z-index:1}
.stc::before{content:"";width:8px;height:8px;border-radius:50%;background:#d9902b}
.vb{display:flex;align-items:flex-end;gap:10px;padding:10px 0 0}
.vb div{flex:1;display:grid;gap:4px;justify-items:center;font-size:12px;color:var(--mut)}
.vb .c{width:100%;max-width:34px;height:84px;background:#f3ead9;border-radius:6px;position:relative;overflow:hidden;display:flex;flex-direction:column-reverse}
.vb .c i{display:block;width:100%}
.vb .c .a{background:var(--ok)}.vb .c .p{background:var(--golds)}
.vb .c .tg{position:absolute;left:0;right:0;border-top:2px dashed var(--mar)}
.lg2{display:flex;gap:14px;font-size:12.5px;color:var(--mut)}.lg2 span{display:flex;gap:6px;align-items:center}.lg2 i{width:10px;height:10px;border-radius:3px;display:block}
/* intake table */
.it{width:100%;border-collapse:separate;border-spacing:0;font-size:14px}
.it th{background:#faf3e6;text-align:left;font-size:12.5px;color:var(--mut);font-weight:600;padding:9px 12px;border-bottom:1px solid var(--line)}
.it td{padding:10px 12px;border-bottom:1px solid #f1e8d8;height:60px}
.it tr.all td{background:#fffaf1}
.sw{width:46px;height:26px;border-radius:13px;background:#d8ccb8;position:relative;display:inline-block;vertical-align:middle;flex:none}
.sw::after{content:"";position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.25)}
.sw.on{background:var(--ok)}.sw.on::after{left:23px}
.cap{display:grid;gap:4px;min-width:150px}
.cap .t{display:flex;justify-content:space-between;font-size:12.5px;color:var(--mut)}
.cap .t b{color:var(--ink)}
.cons{font-size:12.5px;color:var(--mut)}
.banner{display:flex;gap:12px;align-items:center;border-radius:14px;padding:12px 16px;font-weight:600}
.banner.w{background:var(--warnbg);color:var(--warn)}
.banner.i{background:var(--infobg);color:var(--info);font-weight:500;font-size:13.5px}
.banner .sp{flex:1}
/* rings */
.rings{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.rg{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 8px;display:grid;justify-items:center;gap:6px;text-align:center}
.rg.on{border:2px solid var(--mar);background:#fff8f2}
.rg small{font-size:12px;color:var(--mut)}
.rg .d{font:700 16px var(--body)}
.ring{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;position:relative}
.ring::after{content:"";position:absolute;inset:6px;border-radius:50%;background:#fff}
.ring b{position:relative;z-index:1;font-size:13px;font-weight:700}
.rg .s{font-size:12px;color:var(--mut)}
.rg .s b{color:var(--bad)}
.calc{background:#faf6ef;border:1px dashed var(--lines);border-radius:12px;padding:10px 14px;display:grid;grid-template-columns:auto 1fr auto;gap:4px 12px;font-size:13.5px}
.calc .op{color:var(--mut);text-align:center}
.calc .sum{border-top:1px solid var(--line);padding-top:4px;font-weight:700}
.trow{display:grid;grid-template-columns:1.6fr 1fr 1fr 1.2fr 40px;gap:10px;align-items:center;padding:10px 12px;border-top:1px solid #f1e8d8;font-size:14px}
.trow.h{background:#faf3e6;font-size:12.5px;color:var(--mut);font-weight:600;border-top:0}
/* popover */
.pop{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 18px 40px rgba(60,30,10,.22);padding:16px;display:grid;gap:12px;z-index:5}
.pop h6{margin:0;font:700 16px var(--body)}
.fld{display:grid;gap:5px;font-size:13px;color:var(--mut);font-weight:600}
.inp{height:42px;border:1px solid var(--lines);border-radius:10px;background:#fff;display:flex;align-items:center;padding:0 12px;font-size:14px;color:var(--ink);font-weight:500}
.inp .i{margin-left:auto;color:var(--mut)}
.seg{display:flex;background:#f3ead9;border-radius:11px;padding:3px;gap:3px}
.seg span{flex:1;height:36px;border-radius:9px;display:grid;place-items:center;font-size:13.5px;font-weight:600;color:var(--mut)}
.seg .on{background:#fff;color:var(--mar);box-shadow:0 1px 3px rgba(0,0,0,.12)}
.scrim{position:absolute;inset:0;background:rgba(41,20,12,.28);z-index:4}
/* phone */
.phone{width:390px;height:844px;display:flex;flex-direction:column}
.pbar{height:58px;display:flex;align-items:center;gap:10px;padding:0 14px;background:#fff;border-bottom:1px solid var(--line);flex:none}
.pbar img{width:34px;height:34px}
.pbar .t small{display:block;font-size:12px;color:var(--goldi);font-weight:600;line-height:1.2}
.pbar .t b{font:700 19px/1.25 var(--body)}
.pbar .ib{width:42px;height:42px;margin-left:auto}
.pbody{flex:1;overflow:hidden;padding:12px 14px;display:flex;flex-direction:column;gap:12px}
.pnav{height:66px;display:grid;grid-template-columns:repeat(5,1fr);background:#fff;border-top:1px solid var(--line);flex:none}
.pnav div{display:grid;justify-items:center;align-content:center;gap:3px;font-size:12px;color:var(--mut);font-weight:600;position:relative}
.pnav .on{color:var(--mar)}
.pnav .on::before{content:"";position:absolute;top:0;width:34px;height:3px;border-radius:0 0 3px 3px;background:var(--mar)}
.pnav .bd{position:absolute;top:8px;left:calc(50% + 6px);background:var(--gold);color:#fff;border-radius:8px;font-size:12px;padding:0 5px;font-weight:700}
.pc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;display:grid;gap:10px}
.pc h5{margin:0;font:700 16px var(--body);display:flex;align-items:center;gap:8px}
.prow{display:flex;align-items:center;gap:10px;min-height:54px;border-top:1px solid #f1e8d8;padding:6px 0}
.prow:first-of-type{border-top:0}
.prow .m{flex:1;min-width:0}
.prow .m b{display:block;font-weight:600}
.prow .m small{display:block;color:var(--mut);font-size:12.5px}
.ds.ph7 .d{padding:6px 4px;min-height:58px;border-radius:12px;text-align:center;justify-items:center}
.ds.ph7 .d .h{flex-direction:column;gap:0;align-items:center}
.ds.ph7 .d .h b{font-size:17px}
.ds.ph7{gap:5px}
.rings.ph7{gap:5px}
.rings.ph7 .rg{padding:6px 2px;border-radius:12px}
.rings.ph7 .ring{width:40px;height:40px}
.rings.ph7 .ring::after{inset:5px}
.rings.ph7 .ring b{font-size:12px;letter-spacing:-.3px}
.note{font-size:12.5px;color:var(--mut)}
'''

SB_ITEMS = [('કામ', [('dash','ડેશબોર્ડ'),('lock','નિયંત્રણ કેન્દ્ર'),('reg','નોંધણી'),('mail','નિમંત્રણ અને સંદેશા')]),
            ('પધરામણી', [('pin','પધરામણી'),('user','ભક્ત યાદી')]),
            ('મહોત્સવ તૈયારી', [('users','ટીમો અને હાજરી'),('list','સેવા આયોજન')]),
            ('વ્યવસ્થા', [('chart','અહેવાલ'),('gear','સેટિંગ')])]

def sidebar(on, rail=False, fav=True):
    if rail:
        items = [it for _, g in SB_ITEMS for it in g]
        short = {'ડેશબોર્ડ':'ડેશબોર્ડ','નિયંત્રણ કેન્દ્ર':'નિયંત્રણ','નોંધણી':'નોંધણી','નિમંત્રણ અને સંદેશા':'સંદેશા','પધરામણી':'પધરામણી','ભક્ત યાદી':'ભક્તો','ટીમો અને હાજરી':'ટીમો','સેવા આયોજન':'સેવા','અહેવાલ':'અહેવાલ','સેટિંગ':'સેટિંગ'}
        h = f'<div class="sb rail"><div class="brand"><img src="{EMB_LIGHT}" alt=""></div>'
        for k, t in items:
            h += f'<a class="{"on" if t==on else ""}">{ic(k,20)}{short[t]}</a>'
        h += f'<a style="margin-top:auto">{ic("rail",20)}ખોલો</a></div>'
        return h
    h = f'<div class="sb"><div class="brand"><img src="{EMB_LIGHT}" alt=""><span><b>શ્રી વિહત મેલડી ધામ</b><small>વ્યવસ્થાપન · સાણંદ</small></span><span style="margin-left:auto;color:#d9c3a8">{ic("rail",18)}</span></div>'
    if fav:
        h += f'<div class="fav">{ic("star",13)} મનપસંદ</div>'
        h += f'<a class="{"on" if on=="નોંધણી" and False else ""}">{ic("reg",18)}નોંધણી<span class="bd">{gn(11)}</span></a>'
        h += f'<a>{ic("users",18)}ટીમો અને હાજરી</a>'
    for g, items in SB_ITEMS:
        h += f'<div class="g">{g}</div>'
        for k, t in items:
            bd = f'<span class="bd">{gn(11)}</span>' if t == 'નોંધણી' else f'<span class="st">{ic("star",14)}</span>'
            h += f'<a class="{"on" if t==on else ""}">{ic(k,18)}{t}{bd}</a>'
    h += f'<div class="foot"><span class="av">T</span><span><b style="display:block">Temple Administrator</b><small style="color:#d9c3a8">સુપર એડમિન</small></span><span style="margin-left:auto">{ic("out",18)}</span></div></div>'
    return h

def topbar():
    return (f'<div class="top"><div class="srch">{ic("search",18)}નામ, SEVA નંબર, મોબાઇલના છેલ્લા ૪ અંક કે પાનું શોધો<kbd>Ctrl K</kbd></div>'
            f'<span style="flex:1"></span><span class="ib" style="font-weight:700;font-size:14px">અ+</span><span class="ib">{ic("bell",19)}<span class="dot"></span></span></div>')

def shell(on, body, W, H, rail=False):
    return (f'<div class="board" style="width:{W}px;height:{H}px;--mandala:url(&quot;{MANDALA}&quot;)"><div class="app {"rl" if rail else ""}">'
            + sidebar(on, rail) + '<div class="main">' + topbar() + f'<div class="content">{body}</div></div></div></div>')

def phead(grp, title, sub='', right=''):
    return (f'<div class="ph"><div class="t"><small>{grp}</small><h3>{title}</h3>' + (f'<p>{sub}</p>' if sub else '') +
            f'</div><span class="sp"></span>{right}</div>')

WD = ['મંગળ','બુધ','ગુરુ','શુક્ર','શનિ','રવિ','સોમ']
DD = ['૨','૩','૪','૫','૬','૭','૮']

CSS += 'small{font-size:12px}'

CSS += '.ds .d .h b{white-space:nowrap}.ds.mid .d{padding:8px 8px 9px}.ds.mid .d .h small{display:none}.ds.mid .d .h b{font-size:16px}.ds.mid .d .s{gap:6px}'

CSS += '.fest,.kpis,.ds,.tb,.attn,.rings{flex-shrink:0}'
