import re,subprocess
H='/home/claude/guide_sz.html'
def render(html,out):
    open('/home/claude/_tmp_sz.html','w').write(html)
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--print-to-pdf={out}','/home/claude/_tmp_sz.html'],capture_output=True)
base=open(H).read()
pdfh=base.replace('__DL__','')
render(pdfh,'/home/claude/Shenzhen_Guide.pdf')
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','/home/claude/Shenzhen_Guide.pdf'],capture_output=True,text=True).stdout).group(1))
txt=[subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'/home/claude/Shenzhen_Guide.pdf','-'],capture_output=True,text=True).stdout for p in range(1,n+1)]
marks=[('before','Takeout'),('stay','Some Hotels to Stay At'),('food','Main Food Recs'),('areas','Areas to Visit'),('luohu','Luohu / Futian'),('p-coco','COCO Park Futian'),('p-dongmen','东门老街 (Dongmen'),('p-mixc','万象城 (MixC'),('p-hqb','华强北 (Huaqiangbei)'),('nanshan','Nanshan 南山'),('p-seaworld','Sea World 海上世界 and K11'),('p-bike','Bike to Sea World'),('p-mixcworld','MixC World 万象天地'),('ohbay',"Bao'an 宝安"),('p-ohbay','OH Bay 欢乐港湾 + Michelin'),('more','Secondary Food Recs - Honorable Mentions')]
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
render(final.replace('__DL__',''),'/home/claude/Shenzhen_Guide.pdf')
