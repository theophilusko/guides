set -e
cd /home/claude
python3 build.py >/dev/null
python3 finalize_sz.py
rm -rf web && mkdir -p web
python3 - <<'PY'
import re,os
from PIL import Image
h=open('/home/claude/guide_sz.html').read()
for p in sorted(set(re.findall(r'src="(img/[^"]+)"',h))):
    out='/home/claude/web/'+os.path.splitext(p)[0]+'.jpg'; os.makedirs(os.path.dirname(out),exist_ok=True)
    im=Image.open('/home/claude/'+p).convert('RGB'); im.thumbnail((1400,1400),Image.LANCZOS); im.save(out,quality=82,optimize=True,progressive=True)
    fo='/home/claude/web/full/'+os.path.splitext(p)[0]+'.jpg'; os.makedirs(os.path.dirname(fo),exist_ok=True); im2=Image.open('/home/claude/'+p).convert('RGB'); im2.thumbnail((2600,2600),Image.LANCZOS); im2.save(fo,quality=88,optimize=True,progressive=True)
    h=h.replace(f'src="{p}"',f'src="{os.path.splitext(p)[0]}.jpg"')
open('/home/claude/web/_pdf.html','w').write(h.replace('__DL__',''))
web=open('/home/claude/webextra.html').read()
css,btn,js=web.split('<!--SPLIT-->')
h=h.replace('</title>','</title><link rel="artifact-thumbnail" href="thumb.jpg">',1); import shutil; shutil.copy('/home/claude/cover_sz.jpg','/home/claude/web/thumb.jpg')
h=h.replace('</style>',css+'</style>',1).replace('__DL__',btn).replace('</body>',js+'</body>')
open('/home/claude/web/index.html','w').write(h)
PY
cd web && google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --print-to-pdf=Shenzhen_Guide.pdf _pdf.html 2>/dev/null
cp Shenzhen_Guide.pdf /home/claude/Shenzhen_Guide.pdf
pdfinfo Shenzhen_Guide.pdf | grep Pages
