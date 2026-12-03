import html
exec(open('make.py').read().split("shows=[")[0].split("pdfmetrics.registerFont")[0])  # imports only
src=open('make.py').read()
shows=eval("["+src.split("shows=[",1)[1].split("\n]\n",1)[0]+"\n]")
def a(u,l): return f'<a href="{html.escape(u)}">{l}</a>'
cards="".join(f'''<section><div class="n">{i}</div><div>
<h2>{cn}</h2><div class="tag">{meta}</div>{''.join('<p>'+html.escape(x)+'</p>' for x in t.split(chr(10)*2))}
<div class="links">{" · ".join(a(u,l) for u,l in links)}</div></div></section>''' for i,(cn,meta,t,links) in enumerate(shows,1))
out=(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Chinese shows to watch</title><style>
@page{{size:120mm 345mm;margin:11mm 10mm}}
body{{font-family:"Noto Sans CJK SC",sans-serif;color:#1f2328;font-size:9pt;line-height:1.5;margin:0}}
h1{{font-size:19pt;margin:0 0 2px}} .sub{{color:#6a6f76;font-size:8.5pt;margin-bottom:6px}}
section{{display:flex;gap:10px;padding:10px 0;border-bottom:.5px solid #ddd;break-inside:avoid}}
.n{{font-weight:700;color:#b4322a;font-size:16pt;line-height:1;min-width:16px}}
h2{{font-size:14pt;margin:0;line-height:1.3}} .tag{{color:#b4322a;font-size:7.5pt;margin-bottom:4px}}
p{{margin:0 0 5px}} p a{{color:#1f5fa8}} .links a{{color:#1f5fa8;font-size:8.2pt}} .bonus{{margin-top:10px}}
</style></head><body><h1>Chinese shows to watch</h1><div class="sub">For Andrew, from Theo</div>
{cards}<p class="bonus"><b>Bonus:</b> 豆瓣 (Douban) is the Chinese equivalent of IMDb. There's an iOS app if you want to read reviews and discussions in Chinese.</p></body></html>''')
out=out.replace('This mini primer','<a href="https://www.youtube.com/watch?v=rILHU21K6EM">This mini primer</a>',1)
out=out.replace('Understanding Fast Chinese: Northern Accent Explained','<a href="https://www.youtube.com/watch?v=4xcZAIGr77s">Understanding Fast Chinese: Northern Accent Explained</a>',1)
out=out.replace('the one at 10:41','<a href="https://www.youtube.com/watch?v=4xcZAIGr77s&amp;t=641s">the one at 10:41</a>',1)
open('a.html','w').write(out)
