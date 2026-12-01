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
cd guides && git add -A && if ! git diff --cached --quiet; then git commit -q -m "${1:-Update Shenzhen guide}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016v7d95gJDiS4DGcFSH5qMp" && git -c push.negotiate=true push -q origin main 2>&1 | tail -2; fi
git log --oneline -1
