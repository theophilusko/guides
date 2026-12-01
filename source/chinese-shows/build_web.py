s=open('a.html').read()
s=s.replace('<head><meta charset="utf-8">','<head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width, initial-scale=1">')
import re
s=re.sub(r'@page\{[^}]*\}\nbody\{[^}]*\}','body{font-family:-apple-system,"Helvetica Neue","PingFang SC","Noto Sans CJK SC",sans-serif;color:#1f2328;font-size:16px;line-height:1.55;max-width:680px;margin:32px auto;padding:0 18px}',s)
s=s.replace('h1{font-size:19pt','h1{font-size:28px').replace('.sub{color:#6a6f76;font-size:8.5pt','.sub{color:#6a6f76;font-size:14px')
s=s.replace('section{display:flex;gap:10px;padding:10px 0','section{display:flex;gap:14px;padding:16px 0')
s=s.replace('font-size:16pt;line-height:1;min-width:16px','font-size:24px;line-height:1.2;min-width:22px')
s=s.replace('h2{font-size:14pt','h2{font-size:22px').replace('.tag{color:#b4322a;font-size:7.5pt','.tag{color:#b4322a;font-size:13px')
s=s.replace('.links a{color:#1f5fa8;font-size:8.2pt}','.links a{color:#1f5fa8;font-size:14px}').replace('p{margin:0 0 5px}','p{margin:0 0 10px}')
s=s.replace('<div class="sub">For Andrew, from Theo</div>','<div class="sub">For Andrew, from Theo · <a href="Chinese_shows_for_Andrew.pdf" style="color:#1f5fa8">PDF version</a></div>')
assert 'max-width:680px' in s and 'PDF version' in s
open('/home/claude/guides/chinese-shows/index.html','w').write(s)
