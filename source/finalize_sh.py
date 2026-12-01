import re,subprocess
H='/home/claude/guide_sh.html'
def render(html,out):
    open('/home/claude/_tmp_sh.html','w').write(html)
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--print-to-pdf={out}','/home/claude/_tmp_sh.html'],capture_output=True)
base=open(H).read()
pdfh=base.replace('__DL__','')
render(pdfh,'/home/claude/Shanghai_Food_Guide.pdf')
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','/home/claude/Shanghai_Food_Guide.pdf'],capture_output=True,text=True).stdout).group(1))
txt=[subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'/home/claude/Shanghai_Food_Guide.pdf','-'],capture_output=True,text=True).stdout for p in range(1,n+1)]
marks=[('before','Takeout'),('food','Main Food Recs'),('more','Secondary Food Recs - Honorable Mentions')]
pages={}
for k,t in marks:
    for p in range(2, n+1):
        if any(l.strip().startswith(t) for l in txt[p-1].splitlines()):
            pages[k]=p;break
print(n,pages)
cnt=[0]; keys=[k for k,_ in marks]
def fill(m):
    k=keys[cnt[0]]; cnt[0]+=1; return f'<span class="tocpg">{pages.get(k,"")}</span>'
final=re.sub(r'<span class="tocpg">[^<]*</span>',fill,base)
open(H,'w').write(final)
render(final.replace('__DL__',''),'/home/claude/Shanghai_Food_Guide.pdf')
