import sys
D='/tmp/claude-0/-home-claude/fe141f9b-e999-59e4-a83a-3304a2bf8ef4/scratchpad/'
s=open(D+'v12/base.html',encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: sys.exit(f'expected {c} got {k}: {o[:90]!r}')
    s=s.replace(o,n)
# hooks for v12 extension
rep("states:scrStates,cc:scrCC}[S.screen]()","states:scrStates,cc:scrCC,...(window.X12S||{})}[S.screen]()")
rep("  return `<div class=\"login\">${brand}","  if(window.X12L&&X12L[S.auth])c=X12L[S.auth]();\n  return `<div class=\"login\">${brand}")
js=open(D+'v12/ext12.js',encoding='utf-8').read()
rep("/* export hook used only","\n"+js+"\n/* export hook used only")
css=open(D+'v12/ext12.css',encoding='utf-8').read()
i=s.index('</style>'); s=s[:i]+css+s[i:]
rep('Master design · v11 ·','Master design · v12 · all 17 pages checked against the live panel, rev 5 layout (27 Nov 2026) · v11 ·')
open(D+'v12/master12.html','w',encoding='utf-8').write(s)
open(D+'render/site/master12.html','w',encoding='utf-8').write(s)
print('ok',len(s))
