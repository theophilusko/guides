from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
import os
d='/usr/share/fonts/opentype/noto/'
reg = d+'NotoSansCJK-Regular.ttc' if os.path.exists(d+'NotoSansCJK-Regular.ttc') else d+'NotoSansCJK-Medium.ttc'
pdfmetrics.registerFont(TTFont('R', reg, subfontIndex=2))
pdfmetrics.registerFont(TTFont('B', d+'NotoSansCJK-Bold.ttc', subfontIndex=2))
ink=colors.HexColor('#1f2328'); mute=colors.HexColor('#6a6f76'); acc=colors.HexColor('#b4322a'); link='#1f5fa8'
W=(120*mm, 260*mm)
doc=SimpleDocTemplate('Chinese_shows_for_Andrew.pdf',pagesize=W,leftMargin=10*mm,rightMargin=10*mm,topMargin=11*mm,bottomMargin=10*mm,title='Chinese shows to watch',author='Theo')
S=lambda n,**k: ParagraphStyle(n,fontName=k.pop('f','R'),textColor=k.pop('c',ink),**k)
title=S('t',f='B',fontSize=17,leading=22)
sub=S('s',fontSize=8.5,leading=12,c=mute)
h=S('h',f='B',fontSize=13,leading=17)
tag=S('g',fontSize=7.5,leading=10,c=acc)
body=S('b',fontSize=8.5,leading=12.5)
lk=S('l',fontSize=8,leading=11.5,c=mute)
num=S('n',f='B',fontSize=15,leading=17,c=acc)
def a(url,label): return f'<a href="{url}" color="{link}"><u>{label}</u></a>'
shows=[
('家有儿女','Jiā Yǒu Ér Nǚ · Sitcom',
 "Chill, funny sitcom. Nice to have on in the background while you do other things, since you don't need to catch every bit of the plot. It follows a remarried mom and dad handling daily life with their naughty kids, so you get a lot of everyday colloquial Chinese. Everyone speaks with a standard Beijing accent.",
 [('https://www.youtube.com/watch?v=PC3DmhI-3tU&list=PLO1KXMn-Zv0ImMjoFJq-ReoQmbz8OPhsI','Full series on YouTube')]),
('开端','Kāi Duān (Reset) · Thriller · Time loop',
 "Pretty fun. They're trying to solve a puzzle about a bomb on a bus, but they keep getting stuck in a time loop that resets while they work on it.",
 [('https://www.youtube.com/watch?v=0BpqrU3D-TU','YouTube'),('https://www.imdb.com/title/tt17506706/','IMDb')]),
('沉默的真相','Chénmò de Zhēnxiàng (The Long Night) · Murder mystery',
 "A murder mystery. The first episode is on YouTube, and I was hooked within the first 5 minutes.",
 [('https://www.youtube.com/watch?v=HqODiKTH8a4','Episode 1 on YouTube'),('https://www.imdb.com/title/tt11298328/','IMDb')]),
('漫长的季节','Màncháng de Jìjié (The Long Season) · Murder mystery',
 "One of the highest-rated Chinese dramas out there and has won many awards.\n\nI think a lot of Chinese quite enjoy this show not just because of the murder mystery plot, but also because it is a realistic depiction of the hardships of life for ordinary people growing up in Dongbei around that time 20-30 years ago. Life is not easy for the poor. For example in this show you\'ll find that working at a factory was considered a very good and stable job back in the day in that area, and it was really uncommon for anyone to attend university. It shows kind of how hard it can be to do the right thing when life is not easy on you, you have to fight to protect yourself and make a living.\n\nThis also takes place in Dongbei, where these folks have a reputation of always wanting to fight (whether it be verbal or physical), and you\'ll definitely get a sense of that cultural side of things when watching the show.\n\nYou may need an iQIYI account to watch it. Heads up: it's in 东北话. A friend recommended it early in my learning and I found it nearly impossible to follow with the thick accents and local dialect words. Now it's easier, but still challenging even with Chinese subtitles. 东北话 is very close to 普通话 and native speakers understand it fine, but my girlfriend said it would be like trying to learn English by listening to a bunch of people with Indian accents. Understandable to native speakers, but maybe not the best for someone learning the language. That said, there are lots of jokes about 东北 people and their funny ways of saying things, and most Chinese people I've talked to have seen it. This mini primer on the vocab helps, and if you use some of it with the folks in Shenzhen they'll probably find it funny coming from you.",
 [('https://www.youtube.com/watch?v=xs0OJVemJz4','Full series on YouTube (US)'),('https://www.imdb.com/title/tt27628576/','IMDb'),('https://www.youtube.com/watch?v=rILHU21K6EM','东北话 vocab primer (YouTube)')]),
]
st=[Paragraph('Chinese shows to watch',title),Spacer(1,2),
    Paragraph('For Andrew, from Theo',sub),Spacer(1,8)]
for i,(cn,meta,txt,links) in enumerate(shows,1):
    inner=[Paragraph(cn,h),Paragraph(meta,tag),Spacer(1,3),Paragraph(txt,body),Spacer(1,3),
           Paragraph('  ·  '.join(a(u,l) for u,l in links),lk)]
    t=Table([[Paragraph(str(i),num),inner]],colWidths=[8*mm,None])
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),
        ('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),9),
        ('LINEBELOW',(0,0),(-1,-1),0.4,colors.HexColor('#dddddd'))]))
    st.append(KeepTogether(t))
st+=[Spacer(1,8),Paragraph('<font name="B">Bonus:</font> 豆瓣 (Douban) is the Chinese equivalent of IMDb. There\'s an iOS app if you want to read reviews and discussions in Chinese.',body)]
doc.build(st)
