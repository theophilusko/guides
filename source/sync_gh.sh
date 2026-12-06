set -e
cd /home/claude
python3 - <<'PY'
import re
h=open('/home/claude/web/index.html').read()
h=re.sub(r'<div class="dlwrap" id="dlwrap" hidden>.*?</div>','<div class="dlwrap"><a class="dl" href="Shenzhen_Guide.pdf" download style="text-decoration:none;display:inline-flex;align-items:center">Download PDF (for offline use)</a></div>',h,flags=re.S)
i=h.index("const wrap=document.getElementById('dlwrap')"); s=h.rfind('{',0,i); e=h.index('\n}\n',i)+3
h=h[:s]+h[e:]
h=h.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex, nofollow">',1)
open('/home/claude/guides/shenzhen/index.html','w').write(h)
PY
rm -rf guides/shenzhen/img guides/shenzhen/full && cp -r web/img web/full guides/shenzhen/
cp web/Shenzhen_Guide.pdf guides/shenzhen/
mkdir -p guides/shanghai
python3 - <<'PY2'
import re
h=open('/home/claude/web_sh/index.html').read()
h=re.sub(r'<div class="dlwrap" id="dlwrap" hidden>.*?</div>','<div class="dlwrap"><a class="dl" href="Shanghai_Food_Guide.pdf" download style="text-decoration:none;display:inline-flex;align-items:center">Download PDF (for offline use)</a></div>',h,flags=re.S)
i=h.index("const wrap=document.getElementById('dlwrap')"); s=h.rfind('{',0,i); e=h.index('\n}\n',i)+3
h=h[:s]+h[e:]
h=h.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex, nofollow">',1)
open('/home/claude/guides/shanghai/index.html','w').write(h)
PY2
rm -rf guides/shanghai/img guides/shanghai/full && cp -r web_sh/img web_sh/full guides/shanghai/ && cp web_sh/Shanghai_Food_Guide.pdf guides/shanghai/

python3 - <<'PY3'
for city,title,cov in [('shenzhen','Shenzhen Guide: Food &amp; Places','cover_sz.jpg'),('shanghai','Shanghai Food Guide','cover_sh.jpg')]:
    p=f'/home/claude/guides/{city}/index.html'; h=open(p).read()
    url=f'https://theophilusko.github.io/guides/{city}/'
    og=(f'<meta property="og:title" content="{title}"><meta property="og:description" content="Written by Theo Ko">'
        f'<meta property="og:type" content="website"><meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{url}cover.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'<meta name="twitter:card" content="summary_large_image">')
    if 'og:image' not in h: h=h.replace('<meta charset="utf-8">','<meta charset="utf-8">'+og,1)
    open(p,'w').write(h)
    import shutil; shutil.copy('/home/claude/'+cov, f'/home/claude/guides/{city}/cover.jpg')
PY3
cd guides && git add -A && if ! git diff --cached --quiet; then git commit -q -m "${1:-Update Shenzhen guide}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016v7d96gUfF4LYwZFPBraNe" && git -c push.negotiate=true push -q origin main 2>&1 | tail -2; fi
git log --oneline -1
