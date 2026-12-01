set -e
cd /home/claude
python3 build.py >/dev/null
python3 finalize_sh.py
rm -rf web_sh && mkdir -p web_sh
python3 - <<'PY'
import re,os
from PIL import Image
h=open('/home/claude/guide_sh.html').read()
for p in sorted(set(re.findall(r'src="(img/[^"]+)"',h))):
    out='/home/claude/web_sh/'+os.path.splitext(p)[0]+'.jpg'; os.makedirs(os.path.dirname(out),exist_ok=True)
    im=Image.open('/home/claude/'+p).convert('RGB'); im.thumbnail((1400,1400),Image.LANCZOS); im.save(out,quality=82,optimize=True,progressive=True)
    fo='/home/claude/web_sh/full/'+os.path.splitext(p)[0]+'.jpg'; os.makedirs(os.path.dirname(fo),exist_ok=True); im2=Image.open('/home/claude/'+p).convert('RGB'); im2.thumbnail((2600,2600),Image.LANCZOS); im2.save(fo,quality=88,optimize=True,progressive=True)
    h=h.replace(f'src="{p}"',f'src="{os.path.splitext(p)[0]}.jpg"')
open('/home/claude/web_sh/_pdf.html','w').write(h.replace('__DL__',''))
web=open('/home/claude/webextra.html').read().replace('Shenzhen_Guide.pdf','Shanghai_Food_Guide.pdf')
css,btn,js=web.split('<!--SPLIT-->')
h=h.replace('</title>','</title><link rel="artifact-thumbnail" href="thumb.jpg">',1); import shutil; shutil.copy('/home/claude/cover_sh.jpg','/home/claude/web_sh/thumb.jpg')
h=h.replace('</style>',css+'</style>',1).replace('__DL__',btn).replace('</body>',js+'</body>')
open('/home/claude/web_sh/index.html','w').write(h)
PY
cd web_sh && google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --print-to-pdf=Shanghai_Food_Guide.pdf _pdf.html 2>/dev/null
cp Shanghai_Food_Guide.pdf /home/claude/Shanghai_Food_Guide.pdf
pdfinfo Shanghai_Food_Guide.pdf | grep Pages
