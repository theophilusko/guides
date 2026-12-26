#!/usr/bin/env python3
"""Builds guide.html from structured content."""

def z(zh, py):  # inline Chinese + pinyin
    return f'<span class="z">{zh}<i>{py}</i></span>'

CHK = ''

def dish(zh, py, en, note="", check=False):
    return f'''<div class="dish"><div class="dz"><b>{zh}</b>{CHK if check else ""}<i>{py}</i></div>
<div class="de"><b>{en}</b>{(" " + note) if note else ""}</div></div>'''

def near(txt):
    return f'<p class="near"><b>Nearby from this guide:</b> {txt}</p>'

def card(zh, py, en, meta="", body="", tags=(), small=False, photo=None, cap=""):
    t = "".join(f'<span class="tag {c}">{x}</span>' for x, c in tags)
    m = f'<p class="meta">{meta}</p>' if meta else ""
    return f'''<div class="card{' small' if small else ''}">
<div class="top"><div class="head"><div class="hz"><b>{zh}</b>{f"<i>{py}</i>" if py else ""}</div><div class="he">{en}{t}</div></div>
{m}{phot(photo,cap)}</div>{body}</div>'''

def phot(photo,cap):
    if not photo: return ""
    ps = photo if isinstance(photo,(list,tuple)) else [photo]
    cls = "ph two" if len(ps)>1 else "ph"
    from PIL import Image as _I
    def ar(p):
        w,h=_I.open(p).size; return w/h
    return f'<figure class="{cls}"><div class="row">' + "".join(f'<img src="{p}" style="flex:{ar(p):.4f} 1 0">' if len(ps)>1 else f'<img src="{p}">' for p in ps) + f'</div><figcaption>{cap}</figcaption></figure>'

def label(x): return f'<div class="label">{x}</div>'
def dishes(*d): return '<div class="dishes">' + "".join(d) + '</div>'

# ---------- shared cards ----------
FEI = card("费大厨辣椒炒肉", "Fèi Dàchú Làjiāo Chǎoròu", "Fei Da Chu · Hunan food",
  "Really good Hunan food · lots of locations in Shanghai and Shenzhen · lines are often long in both cities · needs at least a little spice tolerance",
  label("Order") + dishes(
    dish("辣椒炒肉", "làjiāo chǎoròu", "Stir-fried pork with green chili peppers.", "Their classic, signature dish."),
    dish("小炒黄牛肉", "xiǎochǎo huáng niúròu", "Stir-fried fresh beef with red chili peppers.", "Some people I meet prefer this one; also worth trying."),
    dish("皮蛋青椒擂茄子", "pídàn qīngjiāo léi qiézi", "Eggplant mashed with green chili peppers and century egg (served cold).", "A bit polarizing for foreigners, but I absolutely love it and it's one of their top hits. Highly recommend."),
    dish("大王冰冻柠檬茶", "dàwáng bīngdòng níngméng chá", "“King-size” iced lemon tea.", "It's massive and complements the meal nicely."),
  ) + "<p>Plus anything else that looks good on their menu. Everything tastes so good there, you can't go wrong with ordering anything.</p>", photo=['img/feidachu.jpg', 'img/feidachu2.jpg'], cap='辣椒炒肉 · 皮蛋青椒擂茄子')

HJYQ = card("很久以前羊肉串", "Hěn Jiǔ Yǐqián Yángròuchuàn", "“Long, Long Ago” lamb skewers",
  "Fucking amazing skewers · line up early for lunch or dinner, or go on a weekday",
  label("Order") + dishes(
    dish("呼伦贝尔羊肉串", "Hūlúnbèi'ěr yángròuchuàn", "Great lamb skewers.", "Their signature."),
    dish("牛肉串", "niúròu chuàn", "Great beef skewers."),
    dish("疙瘩汤", "gēda tāng", "Dough-drop soup:", "little fresh, doughy noodle drops in hot soup. I recommend ordering it."),
  ) + "<p>Also get at least one of each of these. People tend to pass on them, but they're exceeds-expectations delicious:</p>" + dishes(
    dish("蒜香鸡翅", "suànxiāng jīchì", "Garlic chicken wings.", "Might actually be my favourite skewer here."),
    dish("烤鳗鱼", "kǎo mányú", "Grilled eel", check=True),
    dish("烤土豆", "kǎo tǔdòu", "Grilled potato", check=True),
    dish("北海道吐司", "Běihǎidào tǔsī", "Grilled Hokkaido bread", check=True),
  ) + label("The line") + "<p>I once tried to go in Shanghai on a Saturday and the wait was about 6 hours. Line up early for lunch or dinner, or go on a weekday.</p>" + label("Service") + """<ul>
<li>Excellent. They even take the chicken wing off the bone for you.</li>
<li>They put the skewers on an auto-rotating grill in front of you, then position them so everyone at the table can reach.</li>
<li>Tipping is optional if you're happy with the service. Do it in the app you pay with (e.g. Alipay or WeChat Pay), not in cash; nobody uses cash in China.</li></ul>""", photo=['img/hjyq_u1.jpg','img/hjyq_u2.jpg','img/hjyq_geda.jpg'], cap='Skewers · 疙瘩汤')

# ---------- Shanghai ----------
XJ = card("新疆菜", "Xīnjiāng cài", "Xinjiang food",
  f"No specific place in mind: punch {z('新疆菜','Xīnjiāng cài')} into Dianping and go to a nearby one · Uyghur food; they're Muslim, so no pork",
  label("Order") + dishes(
    dish("烤包子", "kǎo bāozi", "Baked buns with meat inside,", "often lamb."),
    dish("大盘鸡", "dàpánjī", "“Big plate chicken”:", "a big plate of chicken with hand-pulled noodles and lots of spices."),
  ) + "<p>Then just order whatever looks good; you can't go wrong with any of the options. These restaurants usually have traditional dancing/music while you eat.</p>", photo=['img/xj_kbz.jpg','img/xj_pot.jpg','img/xj_bm.jpg','img/xj_big.jpg'], cap='烤包子 · 大盘鸡 · 拌面 · 大盘鸡')

DHC = card("大壶春", "Dà Hú Chūn", "Da Hu Chun · my favourite place for 生煎包 shēngjiānbāo (pan-fried pork buns)", "Good for a snack · mostly in downtown-ish areas · the one actual Shanghai food on this list",
  label("Order") + dishes(
    dish("生煎包", "shēngjiānbāo", "Pan-fried pork buns.", "The best I've had in Shanghai. Traditional, with a nice crispy char on the bottom."),
  ) + "<p>The Dianping reviews aren't that high, but I think that's because of their other, non-shengjianbao food.</p>"
  + label("On xiaolongbao") +
  f"<p>If you grew up in Vancouver, I don't think Shanghai xiaolongbao is anything that special compared to what we get at, say, Crystal Mall. I never found one here that blew my mind. Shanghai does like to put a lot of crab in them, so you can try those if you're interested. Note: in Shanghai, {z('小笼包','xiǎolóngbāo')} usually come without soup; the soup-filled ones we call xiaolongbao back home are more often called {z('汤包','tāngbāo')} (soup dumplings).</p>", photo='img/dahuchun.jpg', cap='生煎包')

SQ = card("稻山村苏州菜松鼠桂鱼 <span class=\"znote\">(in Suzhou, not Shanghai)</span>", "Dào Shān Cūn Sūzhōu Cài Sōngshǔ Guìyú", "Dao Shan Cun · Suzhou food",
  "Type the name into Dianping in Suzhou and go to the nearest location",
  label("Order") + dishes(
    dish("松鼠桂鱼", "sōngshǔ guìyú", "“Squirrel fish”: sweet-and-sour fried mandarin fish.", "A really popular regional dish, originally from Suzhou."),
  ) + f"<p>I don't even like sweet-and-sour dishes that much, but this one is absolutely stellar. Recommend it even if you're hesitant.</p><p><b>Go to Suzhou</b> {z('苏州','Sūzhōu')} for it if you can. Suzhou is fucking amazing: absolutely beautiful scenery and a peaceful vibe, and it has the best squirrel fish. If you can't make the trip, you can try it at a restaurant in Shanghai.</p>",
  tags=(("Suzhou day trip", "blue"),), photo='img/dsc.jpg', cap='松鼠桂鱼')

BHL = card("八合里", "Bā Hé Lǐ", "Ba He Li · Chaoshan beef hot pot",
  "Really popular chain, also with several locations in Shenzhen",
  f"<p>Chaoshan {z('潮汕','Cháoshàn')}, a region in the south, is all about fresh beef. In Shenzhen it's killed maybe a day before you eat it. <b>If you're going to Shenzhen or Guangzhou, skip this and have the fresh beef hot pot there instead</b> (see Shenzhen). If Shanghai is your only stop and you want to experience it, consider coming here.</p><p>Expect a fairly bland broth: you cook the fresh beef in it (sometimes it doesn't even fully turn from red to brown) and get flavour from the sauces. Fresh beef tastes better when you know it's fresh. Let that placebo kick in and convince you you're eating some good-quality shit.</p>",
  tags=(("Only if you're not going south", "grey"),), photo="img/baheli.jpg", cap="八合里")

BOT = card("Bottega", "", "Italian · Neapolitan pizza and pasta",
  "Yes, an Italian restaurant in Shanghai",
  "<p>It may be surprising that I'm recommending an Italian restaurant in Shanghai, but honestly I think it's just that good. I think Shanghai may actually have better Italian food than North America, but maybe you'll disagree. Highly recommend trying it if you get the chance.</p>"
  + label("Order") + dishes(
    dish("牛肉意面", "niúròu yìmiàn", "Bolognese pasta.", "Highly, highly recommend."),
    dish("披萨", "pīsà", "Any pizza you desire."),
  ))

RHG = card("人和馆", "Rén Hé Guǎn", "Ren He Guan · classic Shanghai food", "Popular with tourists",
  "<p>Honestly, just look online for what to get; the internet will have better suggestions than me. I'm just OK with it.</p>", small=True)

SXM = card("三虾面", "sān xiā miàn", "Three-shrimp noodles", "One of Suzhou's popular crab/shrimp dishes",
  "<p>Noodles topped with shrimp meat, roe and “brains.” It's a touristy thing to do and cool just to say you tried it, but it tasted a bit bland to me, lol. Look up some images and find a place on Dianping if you want to try it.</p>",
  tags=(("Suzhou", "blue"),), small=True)

# ---------- Shenzhen ----------
CDAS = card("潮德阿水牛肉火锅", "Cháo Dé Ā Shuǐ Niúròu Huǒguō", "Chaode A Shui · classic Chaoshan hot pot",
  "My girlfriend is from Chaoshan and says this is better than most hot pot places in Chaoshan itself",
  label("Order") + dishes(
    dish("牛转乾坤大拼盘", "niú zhuǎn qiánkūn dà pīnpán", "Big beef platter on a cow-shaped wooden board,", "so you can see exactly which part of the cow each cut comes from. If you can't find it on the menu, just ask for the cow-board platter.", check=True),
    dish("牛肉丸", "niúròu wán", "Fresh beef balls,", "famous in that region."),
    dish("雪花牛肉", "xuěhuā niúròu", "Marbled “snowflake” beef", "and other high-end fatty cuts. Closest to the fatty, expensive stuff we order at hot pot places in North America."),
  ) + label("Tip") + "<ul><li>Don't come too late for dinner. Around 6:30 PM is ideal, as the 雪花肉 can sell out quickly.</li></ul>", photo=['img/cdas.jpg', 'img/cdas2.jpg'], cap='')

CF = card("潮发潮汕牛肉店", "Cháo Fā Cháoshàn Niúròu Diàn", "Chaofa · Chaoshan beef hot pot",
  "Slightly non-authentic but absolutely delicious",
  "<p>Their broth has more flavour than the bland original Chaoshan broth, which by North American standards is probably actually a more normal soup-base strength. Fucking love this place for a good bite.</p>"
  + label("Order") + dishes(
    dish("牛肉丸", "niúròu wán", "Fresh beef balls. At all costs, you MUST try these.", "Best beef balls I've ever had in my life."),
    dish("雪花牛肉", "xuěhuā niúròu", "雪花肉:", "the best and most popular cut, plus whatever other meats look good to you."),
  ))

SUSHIRO = card("寿司郎", "Shòusī Láng", "Sushiro · Japanese sushi chain",
  "Popular chain from Japan · cheaper than North America, but still expensive by Shenzhen standards",
  "<p>Good sushi, plus quite a few other options like ramen and udon. I love this place and went here very frequently during my time in Shenzhen.</p>", small=True, photo=['img/sushiro.jpg', 'img/sushiro2.jpg'], cap='')

SLF = card("酸辣粉", "suānlà fěn", "Hot and sour glass noodles", "Order it for delivery · no particular shop",
  "<p>Honestly, I just love this sour/spicy glass noodle dish. If you're ever looking for a snack, try ordering it for delivery. Not very nutritious, but absolutely delicious.</p><p>I don't have a particular place to recommend since there are so many shops. Just order from a place nearby and hope for the best, haha.</p>",
  tags=(("Takeout", "blue"),), small=True)

PJ = card("珮姐重庆火锅", "Pèi Jiě Chóngqìng Huǒguō", "Pei Jie · Chongqing hot pot", "Chain",
  "<p>Do you want possibly the spiciest hot pot you've ever tried? So spicy that even the least-spicy level will still possibly give you some bad shits? Go here.</p>",
  tags=(("Extremely spicy", "grey"),), small=True, photo='img/peijie.jpg', cap='珮姐')

HOTEL = card("深圳君悦酒店", "Shēnzhèn Jūnyuè Jiǔdiàn", "Grand Hyatt Shenzhen · where I recommend staying",
  f"Connected to the {z('万象城','Wànxiàng Chéng')} mall (MixC)",
  "<p>I know five-star hotels are expensive, but I think it's worth it in China. A five-star hotel here costs about the same as a shitty average hotel in San Francisco, so I think it makes sense to splurge a little to be extra comfortable in an unknown country that isn't very English-friendly anyhow. It's a nice, comfortable home base.</p>"
  + label("If it's full") +
  f"<p>Sometimes the Grand Hyatt gets full, or prices get driven up by all the people on Apple business trips (that's how I discovered it in the first place). Other good options: <b>St. Regis</b> {z('瑞吉','Ruìjí')} and <b>Park Hyatt</b> {z('柏悦','Bóyuè')}. I've also heard quite good things about the <b>Conrad</b> {z('康莱德','Kāngláidé')} (Hilton).</p>"
  + near(f"Fei Da Chu and Sushiro inside {z('万象城','Wànxiàng Chéng')}; Chaofa beef hot pot and Pei Jie hot pot in KK Mall next door; a No. 79 Fishing Boat nearby (best with a group)."))

MALLS = '<div class="card">' + label("Malls") + dishes(
  dish("万象城", "Wànxiàng Chéng", "MixC, connected to the Grand Hyatt.", "<span class='gs'>Guide spots: Fei Da Chu, Sushiro; Chaofa and Pei Jie next door in KK Mall.</span>"),
  dish("万象天地", "Wànxiàng Tiāndì", "MixC World, Nanshan.", "A pretty popular mall."),
  dish("海上世界", "Hǎishàng Shìjiè", "Sea World, Nanshan.", "Where you'll see the most foreigners in Shenzhen, with lots of food options. <span class='gs'>Guide spots: Chaode A Shui, No. 79 Fishing Boat.</span>"),
  dish("K11", "", "K11 mall, Nanshan.", "Walkable from Sea World. <span class='gs'>Guide spot: Fei Da Chu.</span>"),
) + "<p>I really like the Sea World and K11 area. You can walk between the two with a nice view of the water. The K11 mall itself isn't that mind-blowing, but the area is beautiful during the day when the sun is out. Great for a walk.</p></div>"

MALL2 = card("壹方天地", "Yīfāng Tiāndì", "Longhua · if you have more time",
  "Second tier: not a must, but cool if you have extra time",
  f"<p>This may seem like a slightly weird recommendation since it's a bit out of the way, but I think it's nice for two reasons:</p><ul>"
  f"<li><b>The ride there.</b> Call a DiDi {z('滴滴','Dīdī')} (China's Uber) to a different part of the city. If you're interested, you'll see the surroundings change as you ride.</li>"
  "<li><b>It's a really nice mall,</b> with basketball courts, indoor free-fall skydiving, horseback riding, and lots of Chinese electric vehicle companies.</li>"
  "<li><b>There's a Fei Da Chu here too</b> <span class='gs'>(plus Sushiro and Pei Jie).</span></li></ul>", small=True)

YC79 = card("79号渔船", "79 Hào Yúchuán", "No. 79 Fishing Boat · Cantonese seafood",
  "Popular seafood chain with lots of locations around Shenzhen",
  "<p>All the seafood is alive and crawling around in tanks, and above each tank is a photo of the dish they'll cook if you choose it. Pick what you want, they'll grab it fresh and cook it for you.</p>"
  + label("Tips") + "<ul><li>Best to go in a group so you can try more items.</li><li>Staying at the Grand Hyatt with a decent number of people? There's a location near the hotel too.</li></ul>")

def stop(time, what, note=""):
    return f'<div class="dish"><div class="dz"><b>{time}</b></div><div class="de"><b>{what}</b>{(" " + note) if note else ""}</div></div>'

def day(title, sub, *stops, tip=""):
    t = f'<p class="tipline">{tip}</p>' if tip else ""
    return f'<div class="card"><div class="head"><div class="hz"><b style="font-family:inherit">{title}</b><i>{sub}</i></div></div>' + '<div class="dishes">' + "".join(stops) + '</div>' + t + '</div>'

ITIN = f'''<h1 class="city" style="break-before: page">3 Days in Shenzhen <span class="z big">Theo's way</span></h1>
<p class="subnote">If I had full control over every variable. Assumes you arrive in the evening (most people cross over from Hong Kong during the day). Base yourself at the Grand Hyatt (connected to {z("万象城","Wànxiàng Chéng")}) and try to do this on weekdays: lines are shorter and the bikes in Day 2 are easier to get. Nothing starts before 10 AM.</p>
''' + day("Arrival evening", "Most people come over from Hong Kong during the day",
  stop("Evening", "Check in at the Grand Hyatt", "and drop your bags. This is home base for the whole trip."),
  stop("Dinner", "Eat right by the hotel", f"With a group: No. 79 Fishing Boat {z('79号渔船','79 Hào Yúchuán')} nearby, pick your seafood live from the tanks. Otherwise: Chaofa beef hot pot {z('潮发潮汕牛肉店','Cháo Fā Cháoshàn Niúròu Diàn')} next door in KK Mall, or Fei Da Chu inside MixC."),
  stop("If you have energy", f"Walk to {z('东门老街','Dōngmén Lǎojiē')}", "(Dongmen Old Street) for the street food night market craziness. Otherwise save it for tomorrow night."),
  stop("Late night", f"{z('酸辣粉','suānlà fěn')} delivered to the room", "if you're still hungry."),
) + day("Day 1 · Settle in", "Luohu, around the hotel",
  stop("Late morning", "Sleep in, then sort out your SIM card", "so delivery apps work for the rest of the trip."),
  stop("~12:30", f"Lunch at Fei Da Chu {z('费大厨','Fèi Dàchú')}", "inside MixC, right under the hotel. Pork with green chilies, the cold eggplant and century egg, and the giant lemon tea."),
  stop("Afternoon", "Chill", f"Nap, rest, walk around the area. Wander into {z('万象城','Wànxiàng Chéng')} for a bit."),
  stop("Night", f"{z('东门老街','Dōngmén Lǎojiē')}", "night market if you skipped it on arrival; snack your way through for dinner. Otherwise, any rec near the hotel you haven't tried. <span class='gs'>Near 国贸 (Guómào) station, close by: Hen Jiu Yi Qian and Fei Da Chu in 金光华广场, plus Pei Jie and Fan Lou dim sum.</span>"),
) + day("Day 2 · Bike to the sea", "Futian → Nanshan waterfront",
  stop("~10:30", f"Metro to {z('购物公园','Gòuwù Gōngyuán')}", "(Shopping Park) in Futian and grab shared bikes. Unlock them with an app on your phone. <span class='gs'>Fuel up first nearby: Fei Da Chu and Hen Jiu Yi Qian in COCO Park, Pei Jie right by the station.</span>"),
  stop("1.5–2 hrs", "Bike to Sea World", f"along the {z('深圳湾','Shēnzhèn Wān')} waterfront. Absolutely beautiful views of a seawall-type area. Grab the bikes on a weekday if you can; on weekends they're sometimes all taken when the area is busy."),
  stop("~1 PM", f"Lunch at Chaode A Shui {z('潮德阿水','Cháo Dé Ā Shuǐ')}", f"There's one right at {z('海上世界','Hǎishàng Shìjiè')} (Sea World), so eat as soon as you get off the bikes. Cow-board platter, beef balls, 雪花肉."),
  stop("Afternoon", "Walk Sea World ↔ K11", "along the water while the sun is out. The K11 mall itself isn't mind-blowing, but the area is beautiful."),
  stop("Dinner", "Stay at Sea World", "Lots of Western options if you want a break from Chinese food, or Sea World's 79 Fishing Boat if you didn't do it on arrival night. <span class='gs'>Fei Da Chu is in K11 too.</span>"),
) + day("Day 3 · Skewers and beef balls", "Around town, ending back at the hotel",
  stop("~11 AM", f"Early lunch at Hen Jiu Yi Qian {z('很久以前','Hěn Jiǔ Yǐqián')}", "Get there right around opening to beat the line. Lamb skewers, garlic chicken wings, eel, potato, Hokkaido bread. <span class='gs'>Closest to the hotel: 金光华广场 (国贸) or COCO Park (Futian).</span>"),
  stop("Afternoon", f"Shop {z('万象天地','Wànxiàng Tiāndì')}", "(MixC World), Nanshan's popular mall, or head back to the hotel and chill."),
  stop("Dinner", f"Chaofa {z('潮发潮汕牛肉店','Cháo Fā Cháoshàn Niúròu Diàn')}", "in KK Mall right next to the hotel, if you didn't have it on arrival night (if you did, do 79 Fishing Boat or Fei Da Chu instead). The beef balls are the best I've ever had, so you MUST get them."),
) + day("Day 4 (optional) · Extra credit", "If you have another day",
  stop("Late morning", f"Dim sum {z('广式早茶','Guǎngshì zǎochá')}", "at Fan Lou 蘩楼 near 国贸, if anyone in the group loves dim sum."),
  stop("Afternoon", f"{z('壹方天地','Yīfāng Tiāndì')}", "in Longhua, another mall I really like."),
  stop("Anytime", f"{z('酸辣粉','suānlà fěn')} delivered to the hotel", "as a snack."),
  stop("Waterfront fans", f"OH Bay {z('欢乐港湾','Huānlè Gǎngwān')}", "in Bao'an for the Ferris wheel, a short waterfront bike ride and its Michelin food street (see Other recs)."),
  stop("Dinner", f"Pei Jie hot pot {z('珮姐','Pèi Jiě')}", "if you want possibly the spiciest hot pot of your life. <span class='gs'>There's one right in 壹方天地, along with Sushiro and Fei Da Chu if you'd rather not.</span>"),
)

AREAS = '<div class="card">' + label("Eat by area: my recs closest to each spot (chains add branches often, so check Dianping)") + dishes(
  dish("罗湖 · 万象城", "Luóhú · Wànxiàng Chéng", "Grand Hyatt / MixC / KK Mall:", "Fei Da Chu, Sushiro, Chaofa, Pei Jie, No. 79 Fishing Boat."),
  dish("罗湖 · 东门 / 国贸", "Dōngmén / Guómào", "Dongmen Old Street area:", "Hen Jiu Yi Qian and Fei Da Chu (金光华广场), Pei Jie, Fan Lou dim sum."),
  dish("福田 · 购物公园", "Fútián · Gòuwù Gōngyuán", "Shopping Park / COCO Park:", "Fei Da Chu, Hen Jiu Yi Qian, Pei Jie."),
  dish("福田 · 华强北", "Fútián · Huáqiángběi", "Electronics district:", "Hen Jiu Yi Qian, Chaofa, Pei Jie."),
  dish("南山 · 海上世界", "Nánshān · Hǎishàng Shìjiè", "Sea World / K11:", "Chaode A Shui, No. 79 Fishing Boat, Fei Da Chu."),
  dish("宝安 · 欢乐港湾", "Bǎo'ān · Huānlè Gǎngwān", "OH Bay:", "Chaofa, plus a Michelin food street."),
  dish("龙华 · 壹方天地", "Lónghuá · Yīfāng Tiāndì", "Yifang Tiandi:", "Fei Da Chu, Sushiro, Pei Jie."),
) + "</div>"

DIMSUM = card("广式早茶", "Guǎngshì zǎochá", "Cantonese dim sum",
  "Guangdong's specialty · late morning",
  "<p>Honestly, I'm not a huge dim sum guy, but I know people who love it, and it's a specialty of the Guangdong region, so it's worth doing once.</p>"
  + label("Where") + dishes(
    dish("蘩楼", "Fán Lóu", "Fan Lou, the popular pick.", "Old-school Lingnan-style teahouse, dim sum made to order. Lines get long, so go early. Branch near 国贸 (Guómào) station, close to the hotel and Dongmen."),
    dish("点都德", "Diǎn Dū Dé", "Dian Dou De, the easy fallback.", "Guangzhou chain with lots of branches; search it on Dianping for the closest one."),
  ) + label("Classics to order") + dishes(
    dish("虾饺", "xiājiǎo", "Shrimp dumplings (har gow)."),
    dish("红米肠", "hóngmǐ cháng", "Crispy shrimp red rice noodle roll."),
    dish("叉烧包", "chāshāo bāo", "BBQ pork buns."),
  ))

HQB = card("华强北", "Huáqiángběi", "Huaqiangbei · electronics district",
  "Not a food rec, and not for everyone, but fun if you're into it",
  "<p>For those interested in seeing cheap, rip-off electronics: fake $15 AirPods, $15 Apple Watches, etc. It's also just a general area to buy electronics.</p>"
  + label("Practice your haggling")
  + "<p>It's a cool way to practice your negotiation skills, and even as a foreigner it's not too bad. I know plenty of white people who've done this as a fun activity. They say a number, you say a lower number, they say no, you start to walk away, and see what happens as they try to keep you there and start shouting lower prices.</p>"
  + "<p>For fun, you may want to learn how to say numbers in Chinese so the back-and-forth goes more smoothly, but many of them speak English easily, or you can just type numbers on your phone. No pressure to learn the Chinese.</p>"
  + "<p class='tipline'><b>Numbers if you want them:</b> 一 yī 1 · 二 èr 2 · 三 sān 3 · 四 sì 4 · 五 wǔ 5 · 六 liù 6 · 七 qī 7 · 八 bā 8 · 九 jiǔ 9 · 十 shí 10 · 百 bǎi 100 · 太贵了 tài guì le = too expensive</p>"
  + near("Hen Jiu Yi Qian and Chaofa in 中航城君尚 (Zhōnghángchéng Jūnshàng), Pei Jie on 华强北路."))

def link(url, txt="More info"):
    return f'<a href="{url}">{txt} ↗</a>'

MUSEUMS = card("博物馆", "bówùguǎn", "Museums · for the interested reader",
  "Side rec, not in the main itinerary",
  "<p>I was never a huge fan of museums, so I didn't put them in the main itinerary, but everyone has different interests. Shenzhen has some big new ones, from dinosaurs to how the city itself was planned. Worth a look if that's your thing:</p>"
  + dishes(
    dish("深圳自然博物馆", "Shēnzhèn Zìrán Bówùguǎn", "Shenzhen Natural History Museum: dinosaurs and more.",
      "Opened July 2026 in Pingshan; South China's largest natural history museum, with a dinosaur hall, meteorites and eight themed galleries. Free, but you must reserve online with your real name; closed most Mondays. Far east of the city (Metro Line 16, Shaba station). " + link("https://www.sz.gov.cn/en_szgov/news/latest/content/post_12932404.html")),
    dish("当代艺术与城市规划馆", "Dāngdài Yìshù yǔ Chéngshì Guīhuà Guǎn", "Museum of Contemporary Art & Urban Planning (MOCAUP).",
      "How Shenzhen went from a small fishing town to a megacity: urban planning exhibits, contemporary art, and the Reform and Opening-Up Exhibition Hall, in a striking building in Futian's cultural center. " + link("https://www.sz.gov.cn/en_szgov/news/infocus/SZCitywalk/Explore/Attractions/content/post_12404821.html")),
    dish("深圳国际美术馆", "Shēnzhèn Guójì Měishùguǎn", "Shenzhen International Museum of Art.",
      "Opened May 2026 in Guangming Science City; big international art exhibitions. Also far out. Hours and reservation rules change, so check before going. " + link("https://www.sz.gov.cn/en_szgov/aboutsz/photos/content/post_12814577.html")),
  ))

OHBAY = card("欢乐港湾", "Huānlè Gǎngwān", "OH Bay · Bao'an waterfront",
  f"{z('宝安区','Bǎo\'ān Qū')}, even further out than Nanshan · if you have enough time in Shenzhen",
  "<p>If you have enough time in Shenzhen, I think it'd be really cool to check this out. It's a big waterfront area by the sea with the 湾区之光 (Wānqū Zhī Guāng) Ferris wheel, nice spots to watch the sunset, and a food street with a bunch of Michelin-recognized restaurants. You can also grab a bike for a short, easy ride along the waterfront.</p>"
  + near("Chaofa has a branch here too."), small=True)

SHNOTE = ""

def city(zh, py, en, first=False):
    st = ' style="break-before: page"' if not first else ' style="break-before: page"'
    return f'<h1 class="city"{st}>{en} <span class="z big">{zh}<i>{py}</i></span></h1>'

def sub(x, note=""):
    n = f'<p class="subnote">{note}</p>' if note else ""
    return f'<h2>{x}</h2>{n}'

TAKEOUT = f'''<h2 class="ht">Takeout {z("外卖","wàimài")}</h2><div class="tko">
<p>Honestly, one of the best parts of the China experience is ordering anything from your phone on Meituan {z("美团","Měituán")} and having it arrive within 15–30 minutes (depending on where you are). Great food, milk tea, smoothies, chopped/washed fruit, ice cream, chairs, pillows, toothbrushes, facial wash, air purifiers, whatever you can think of.</p>
<p>Yeah. It's amazing. Want sushi <i>and</i> pizza <i>and</i> Chongqing noodles for dinner? What about Beijing roast duck for like $10? Don't know what to choose? It's OK, just order all of them and they'll all arrive at your door in ~20 minutes. While you're at it, why not add some milk tea, and dessert for after your main course? You don't even need to leave your room.</p>
<p>And it's not just for your hotel room. They can deliver to you literally anywhere.</p>
<p>Eating hot pot in a mall and want milk tea from a shop on another floor, or from somewhere outside the mall that's deliverable by scooter? Just order it, and the delivery guy will walk straight into the restaurant and bring it to your table. This is pretty normal in China, so you don't need to worry about people saying you can't bring outside drinks.</p>
<p>The catch: you need a Chinese SIM card to use the apps (bring your passport to a carrier store, or grab one at the airport). Totally worth it. <a href="https://english.shanghai.gov.cn/en-Individuals-MobileandInternet-Mobilephone/20260813/cb62ccf29651428f995a92255cd3291a.html">How to get one ↗</a></p></div>'''

# ---------- paragraph-style cards (override) ----------
def P(*ps): return "".join(f"<p>{p}</p>" for p in ps)

def UL(*xs): return '<ul class="get">'+"".join(f"<li>{x}</li>" for x in xs)+'</ul>'
def TIPS(*xs): return '<p class="simhead">Tips:</p><ul class="get">'+"".join(f"<li>{x}</li>" for x in xs)+"</ul>"
def bcard(zh, py, en, body, photo=None, cap=""):
    return f'''<div class="card">
<div class="top"><div class="head"><div class="hz"><b>{zh}</b>{f"<i>{py}</i>" if py else ""}</div></div>
{phot(photo,cap)}</div><p class="lead">{en}</p>{body}</div>'''
D=lambda zh,py: z(zh,py)
HLB="Hūlúnbèi'ěr yángròuchuàn"; BAQ="Bǎo'ān Qū"

FEI = bcard("费大厨","Fèi Dàchú","Fei Da Chu · Hunan food", P(
 f"Really good Hunan food, with lots of locations in both Shanghai and Shenzhen. You'll want at least a little spice tolerance. It's not ridiculously spicy, but I'd still put it at moderate or so. Get their pork fried with green chili peppers, {D('辣椒炒肉','làjiāo chǎoròu')}, which is their classic; the eggplant mashed with green chili peppers and century egg, {D('皮蛋青椒擂茄子','pídàn qīngjiāo léi qiézi')}, served cold, a bit polarizing for foreigners but I absolutely love it and it's one of their top hits; and their massive lemon iced tea, {D('大王冰冻柠檬茶','dàwáng bīngdòng níngméng chá')}. Some people I meet prefer the fresh beef fried with red chili peppers, {D('小炒黄牛肉','xiǎochǎo huáng niúròu')}, so that's worth a try too.",
 "Then get anything else that looks good on their menu. Everything tastes so good there, you can't go wrong with ordering anything."),
 photo=['img/fei_pork.jpg','img/feidachu2.jpg','img/fei_tea.jpg','img/fei_store.jpg'], cap='辣椒炒肉 · 皮蛋青椒擂茄子 · 大王冰冻柠檬茶')

HJYQ = bcard("很久以前羊肉串","Hěn Jiǔ Yǐqián Yángròuchuàn","Hen Jiu Yi Qian · “Long, Long Ago” lamb skewers", P(
 "Fucking amazing skewers.",
 f"Great lamb skewers ({D('呼伦贝尔羊肉串',HLB)}) and great beef skewers, but also try the garlic chicken skewers ({D('蒜香鸡翅','suànxiāng jīchì')}, might actually be my favourite here), eel ({D('烤鳗鱼','kǎo mányú')}{CHK}), Hokkaido bread ({D('北海道吐司','Běihǎidào tǔsī')}{CHK}) and potato ({D('烤土豆','kǎo tǔdòu')}{CHK}). People tend to pass on those, but they're all exceeds-expectations. I also recommend ordering {D('疙瘩汤','gēda tāng')}, fresh doughy noodle drops in hot soup.",
 "The service is excellent. They cook everything on an auto-rotating grill in front of you, position the skewers so everyone at the table can reach, and even take the chicken wing off the bone for you. If you're happy with the service, there's even a tipping option where you place your orders if you wanna send them some bonus."),
 photo=['img/hjyq_u1.jpg','img/hjyq_u2.jpg','img/hjyq_geda.jpg'], cap='Skewers · 疙瘩汤')

XJ = bcard("新疆菜","Xīnjiāng cài","Xinjiang food", P(
 f"No specific place in mind: honestly just go into Dianping, punch in {D('新疆菜','Xīnjiāng cài')}, and go to a nearby one with good ratings. Make sure to get {D('烤包子','kǎo bāozi')} (baked buns with meat inside, often lamb) and {D('大盘鸡','dàpánjī')} (a big plate of chicken with hand-pulled noodles and lots of spices), then order whatever else looks good. You can't go wrong.",
 "This is Uyghur food, and they're Muslim, so there won't be any pork. These restaurants often have traditional dancing and music while you eat."),
 photo=['img/xj_kbz.jpg','img/xj_pot.jpg','img/xj_bm.jpg','img/xj_big.jpg'], cap='烤包子 · 大盘鸡 · 拌面 · 大盘鸡')

DHC = bcard("大壶春","Dà Hú Chūn","Da Hu Chun · my favourite place for 生煎包 shēngjiānbāo (pan-fried pork buns)", P(
 f"Good for a snack. Traditional style with a nice crispy char on the bottom; the best I've had in Shanghai. Locations are mostly in downtown-ish areas. The Dianping reviews aren't that high, but I think that's because of their other, non-shengjianbao food.",
 f"On xiaolongbao: if you grew up in Vancouver, I don't think Shanghai xiaolongbao is anything that special compared to what we get at, say, Crystal Mall, and I never found one here that blew my mind. Shanghai does like to put a lot of crab in them, so you can try those if you're interested."),
 photo='img/dahuchun.jpg', cap='生煎包')

BOT = bcard("Bottega","","Italian · Neapolitan pizza and pasta", P(
 f"It may be surprising that I'm recommending an Italian restaurant in Shanghai, but honestly I think it's just that good. Highly, highly recommend the bolognese pasta, {D('牛肉意面','niúròu yìmiàn')}, and order any pizza you desire. I think Shanghai may actually have better Italian food than North America, but maybe you'll disagree. Highly recommend trying it if you get the chance."))

SQ = bcard("稻山村苏州菜松鼠桂鱼 <span class=\"znote\">(in Suzhou, not Shanghai)</span>","Dào Shān Cūn Sūzhōu Cài Sōngshǔ Guìyú","Dao Shan Cun · squirrel fish", P(
  f"{D('松鼠桂鱼','sōngshǔ guìyú')} (“squirrel fish”) is a sweet-and-sour fried fish from <span class=\"zplain\">Suzhou</span>, and it's stellar. <span class=\"zplain\"><b>稻山村</b></span> is a chain there, so go if you visit <span class=\"zplain\">Suzhou</span>. If you don't go to <span class=\"zplain\">Suzhou</span> and are only in Shanghai, you can still try it. I have no specific place to recommend if you end up trying it in Shanghai instead of <span class=\"zplain\">Suzhou</span>, but you can just search {D('松鼠桂鱼','sōngshǔ guìyú')} on Dianping."),
 photo='img/dsc.jpg', cap='松鼠桂鱼')

BHL = bcard("八合里","Bā Hé Lǐ","Ba He Li · Chaoshan beef hot pot", P(
  'A popular fresh-slaughter hot pot chain all over Shenzhen (it\'s a speciality from a nearby region in Guangdong called Chaoshan <span class="zplain">潮汕</span>). In Shanghai there actually happens to be one location, and I\'ve been to it, and I think the taste was similar.',
  "It's killed probably within a day of you eating it. The soup is deliberately quite bland so you can taste the freshness of the beef, and you can always use sauces to add some flavour if you want. If you're going to the south anyway, then there are much better fresh-slaughter <span class=\"zplain\">Chaoshan</span> hot pot places to try there, so skip it in Shanghai. But if you'll only be in Shanghai and want to try it, this could be worth a visit."),
 photo=['img/baheli.jpg','img/baheli2.jpg'], cap='')

CCSA = '<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, resized'
RHG = bcard("人和馆","Rén Hé Guǎn","Ren He Guan · classic Shanghai food", P(
 "Really popular with tourists, and quite a few people like it. Honestly, the internet will have better suggestions than me. I've only been there once, and I'm not crazy about it. Look at these for recommendations: "
 '<a href="https://rachelgouk.com/ren-he-guan-shanghainese-food-best-hong-shao-rou/">Rachel Gouk</a>, '
 '<a href="https://guide.michelin.com/en/shanghai-municipality/shanghai/restaurant/ren-he-guan-zhaojiabang-road">Michelin Guide</a>, '
 '<a href="https://sg.trip.com/moments/poi-ren-he-guan-shanghai-cuisine-28576182/">Trip.com</a>. '
 f"In addition to the generic stuff recommended there, I would also second eating the sizzling eel ({D('茭白响油鳝丝','jiāobái xiǎngyóu shànsī')}).",
 ),
 photo=['img/rhg_pork.jpg','img/rhg_crab.jpg','img/eel.jpg'], cap='红烧肉 · 醉蟹 · Sizzling eel at another restaurant, photo: <a href="https://commons.wikimedia.org/wiki/File:Stir-fried_shredded_eel_with_hot_oil_and_ginger_at_Songhelou_Suzhou_Noodles,_Parkview_Green_%2820210126165145%29.jpg">N509FZ</a>, '+CCSA)

SXM = bcard("三虾面","sān xiā miàn","Three-shrimp noodles, in Suzhou", P(
 "One of Suzhou's popular crab/shrimp dishes: noodles topped with shrimp meat, roe and “brains.”",
 "<b class=\"warn\">Straight up, I think it's very bland, so I personally didn't like it much.</b> But it's something to try just so you can say you tried it in Suzhou, if you have any interest. Look up some images and find a place on Dianping if you want to try it."), photo='img/sanxia.jpg', cap='三虾面')

HAIRY = bcard("大闸蟹","dàzháxiè","Hairy crab", P(
 "Hairy crab is a must-try if you're in Shanghai. TBH I went with other people and they showed me how to eat it, so I was quite lucky. I don't know which place is the best, but you can look online for where is good, for example "
 '<a href="https://rachelgouk.com/best-restaurants-for-hairy-crab-in-shanghai/">this list from Rachel Gouk</a>.'))

HOTPOT_INTRO = "<p>Both beef hot pot places below get 3–4 beef shipments straight from the farm every day, killed hours before you eat it. If you only have time for one, you can't go wrong with either; I'd lean slightly toward Chaode A Shui for something more classic and special, but honestly both are stellar.</p>"

CDAS = bcard("潮德阿水牛肉火锅","Cháo Dé Ā Shuǐ Niúròu Huǒguō","Chaode A Shui · classic Chaoshan beef hot pot", P(
 f"My girlfriend is from Chaoshan and says this place is better than most hot pot places in Chaoshan itself. Get the big beef platter ({D('牛转乾坤大拼盘','niú zhuǎn qiánkūn dà pīnpán')}{CHK}), which comes on a wooden board shaped like a cow so you can see exactly which part of the cow each cut comes from. Then get their fresh beef balls, {D('牛肉丸','niúròu wán')}, famous in that region, and the high-end fatty cuts like {D('雪花肉','xuěhuā ròu')}, which is closest to the fatty, expensive stuff we order at hot pot places in North America."),
 photo=['img/cdas.jpg','img/cdas2.jpg'], cap='')

CF = bcard("潮发潮汕牛肉店","Cháo Fā Cháoshàn Niúròu Diàn","Chaofa · Chaoshan beef hot pot", P(
 f"Absolutely delicious, but doesn't use the traditional bland Chaoshan broth, as this one has more flavor (which, by North American standards, is probably a more normal soup-base strength). At all costs, you MUST try their fresh beef balls, {D('牛肉丸','niúròu wán')}: the best beef balls I've ever had in my life. Then get {D('雪花肉','xuěhuā ròu')}, the best and most popular cut, plus whatever other meats look good to you. Fucking love this place for a good bite. There's one in KK Mall, right next to the Grand Hyatt."))

YC79 = bcard("79号渔船","79 Hào Yúchuán","No. 79 Fishing Boat · authentic Cantonese-style fresh seafood", P(
 "Really delicious, and a common spot for people on Apple business trips. Locals love it, tourists love it.",
 "The seafood is crawling around in tanks at the restaurant, and above each tank there's a board showing what they plan to cook with it if you choose it. They'll pull the seafood out live for you and then prepare it for your table.",
 "It'll be a bit on the pricier side, maybe 40–60 USD a person depending on what you order. I don't really have any specific recs for this place because everything is quite good, so try what you think looks good. The restaurant puts stars over the items that are most popular, or you can ask the staff for recs as well.") + TIPS("If you happen to be staying at the Grand Hyatt, there's one within walking distance of the hotel."), photo=['img/y79_sign.jpg','img/y79_tanks.jpg','img/y79_lobster.jpg','img/y79_spread.jpg'], cap='Photos from <a href="https://xhslink.cn/o/2VgYqil8L5">this Xiaohongshu post ↗</a>')

OHBAY = bcard("欢乐港湾","Huānlè Gǎngwān","OH Bay · Bao'an waterfront", P(
 f"If you have enough time in Shenzhen, I think it'd be really cool to check this out. It's in {D('宝安区',BAQ)}, even further out than Nanshan: a big waterfront area by the sea with the {D('湾区之光','Wānqū Zhī Guāng')} Ferris wheel, nice spots to watch the sunset, and a food street with a bunch of Michelin-recognized restaurants. You can also grab a bike for a short, easy ride along the waterfront. Chaofa has a branch here too."))

SUSHIRO = bcard("寿司郎","Shòusī Láng","Sushiro · Japanese sushi chain", P(
 "A popular chain from Japan. Good sushi, plus quite a few other options like ramen and udon. Cheaper than North America, but still expensive by Shenzhen standards. I love this place and went here very frequently during my time in Shenzhen."),
 photo=['img/sushiro.jpg','img/sushiro2.jpg','img/sushiro3.jpg'], cap='Salmon sashimi · salmon nigiri · tuna')

DIMSUM = bcard("广式早茶","Guǎngshì zǎochá","Cantonese dim sum", P(
 f"Honestly, I'm not a huge dim sum guy, but I know people who love it, and it's a specialty of the Guangdong region, so it may be worth trying once, unless you've had dim sum in Hong Kong already, since I don't believe it's too much different. The most popular one is {D('蘩楼','Fán Lóu')}, but be ready to wait a very, very long time, sometimes 1+ hour."), photo=['img/fl1.jpg','img/fl2.jpg','img/fl3.jpg','img/fl4.jpg'], cap='蘩楼')

PJ = bcard("珮姐重庆火锅","Pèi Jiě Chóngqìng Huǒguō","Pei Jie · Chongqing hot pot", P(
 f"This is the spiciest hot pot I've ever had, and that's even when I ordered the lowest spice level, {D('微微辣','wēi wēi là')}. Not necessarily my favourite place to eat, but adding this for the daring spice lovers out there."),
 photo=['img/peijie.jpg','img/peijie2.jpg'], cap='')

SLF = bcard("酸辣粉","suānlà fěn","Hot and sour glass noodles", P(
 f"A popular Chongqing sour/spicy glass noodle dish. A nice snack that I like to order on Meituan for delivery when I want a little something. I don't have a specific place to recommend; I usually just order from whatever place is nearby. There's also a solid spot to get it in {D('东门老街','Dōngmén Lǎojiē')} if you happen to go there: {D('八哥酸辣粉','Bā Gē Suānlà Fěn')}, the one in the photos above."), photo=['img/slf3.jpg','img/slf1.jpg','img/slf2.jpg'], cap='八哥酸辣粉 in 东门老街')

HQB = bcard("华强北","Huáqiángběi","Huaqiangbei · electronics district", P(
 "Not a food rec, and not for everyone, but fun if you're into it. For those interested in seeing cheap, rip-off electronics: fake $15 AirPods, $15 Apple Watches, etc. It's also just a general area to buy electronics.",
 "It's a cool way to practice your negotiation skills, and even as a foreigner it's not too bad. I know plenty of white people who've done this as a fun activity. They say a number, you say a lower number, they say no, you start to walk away, and see what happens as they try to keep you there and start shouting lower prices. For fun, you may want to learn how to say numbers in Chinese so the back-and-forth goes more smoothly, but many of them speak English easily, or you can just type numbers on your phone. No pressure to learn the Chinese."))

MUSEUMS = bcard("博物馆","bówùguǎn","Museums, for the interested reader", P(
 "I was never a huge fan of museums, so I didn't put them in the main itinerary, but everyone has different interests. Shenzhen has some big new ones, from dinosaurs to how the city itself was planned.",
 f"For dinosaurs, the {D('深圳自然博物馆','Shēnzhèn Zìrán Bówùguǎn')} (Shenzhen Natural History Museum) opened in July 2026 in Pingshan. It's South China's largest natural history museum, free, but you must reserve online with your real name, and it's closed most Mondays. It's far east of the city. " + link("https://www.sz.gov.cn/en_szgov/news/latest/content/post_12932404.html"),
 f"For how Shenzhen went from a small fishing town to a megacity, try the {D('当代艺术与城市规划馆','Dāngdài Yìshù yǔ Chéngshì Guīhuà Guǎn')} (Museum of Contemporary Art & Urban Planning, MOCAUP) in Futian, with urban planning exhibits, contemporary art and the Reform and Opening-Up Exhibition Hall. " + link("https://www.sz.gov.cn/en_szgov/news/infocus/SZCitywalk/Explore/Attractions/content/post_12404821.html"),
 f"For big international art shows, the {D('深圳国际美术馆','Shēnzhèn Guójì Měishùguǎn')} (Shenzhen International Museum of Art) opened in May 2026 in Guangming, also far out. Hours and reservation rules change, so check before going. " + link("https://www.sz.gov.cn/en_szgov/aboutsz/photos/content/post_12814577.html")))

HOTEL = bcard("Grand Hyatt Shenzhen","","", P(
 "My main recommendation would be the Grand Hyatt, but I may be biased since that's the first hotel I ever stayed at in Shenzhen and my experience was great.",
 f"Connected to the {D('万象城','Wànxiàng Chéng')} mall. I know five-star hotels are expensive, but I think it's worth it in China. A five-star hotel here costs about the same as a shitty average hotel in San Francisco, so I think it makes sense to splurge a little to be extra comfortable in an unknown country that isn't very English-friendly anyhow. It's a nice, comfortable home base.",
 f"Sometimes the Grand Hyatt gets full, or prices get driven up by all the people on Apple business trips (that's how I discovered it in the first place). Other good options are the St. Regis {D('瑞吉','Ruìjí')} and Park Hyatt {D('柏悦','Bóyuè')}, and I've also heard quite good things about the Conrad {D('康莱德','Kāngláidé')} (Hilton)."))

MALLS = bcard("商场","shāngchǎng","Malls", P(
 f"{D('万象城','Wànxiàng Chéng')} (MixC) is connected to the Grand Hyatt and has Fei Da Chu and Sushiro, with Chaofa and Pei Jie next door in KK Mall. In Nanshan, {D('万象天地','Wànxiàng Tiāndì')} (MixC World) is a pretty popular mall.",
 f"I really like the {D('海上世界','Hǎishàng Shìjiè')} (Sea World) and K11 area in Nanshan. You can walk between the two with a nice view of the water. I think the inside of the K11 mall is actually quite boring, so you can skip going inside of it if you'd like. But the surrounding area and the water around it are worth taking a stroll around for some nice views. Sea World is where you'll see the most foreigners in Shenzhen, with lots of food options, plus Chaode A Shui and a 79 Fishing Boat; there's a Fei Da Chu in K11."))

MALL2 = bcard("壹方天地","Yīfāng Tiāndì","Longhua · if you have more time", P(
 f"This may seem like a slightly weird recommendation since it's a bit out of the way, and it's not a must, but I think it's nice. Call a DiDi {D('滴滴','Dīdī')} (China's Uber) there and, if you're interested, you'll see the surroundings change as you ride to a different part of the city. It's a really nice mall with basketball courts, indoor free-fall skydiving, horseback riding and lots of Chinese electric vehicle companies. There's a Fei Da Chu here too, plus Sushiro and Pei Jie."))

TAKEOUT = f'''<h2 class="ht">Takeout {z("外卖","wàimài")}</h2><div class="tko">
<p>Honestly, one of the best parts of the China experience is ordering anything from your phone on Meituan {z("美团","Měituán")} and having it arrive within 15–30 minutes (depending on where you are). Great food, milk tea, smoothies, chopped/washed fruit, ice cream, chairs, pillows, toothbrushes, facial wash, air purifiers, whatever you can think of.</p>
<p>Yeah. It's amazing. Want sushi <i>and</i> pizza <i>and</i> Chongqing noodles for dinner? What about Beijing roast duck for like $10? Don't know what to choose? It's OK, just order all of them and they'll all arrive at your door in ~20 minutes. While you're at it, why not add some milk tea, and dessert for after your main course? You don't even need to leave your room.</p>
<p>And it's not just for your hotel room. They can deliver to you literally anywhere.</p>
<p>Eating hot pot in a mall and want milk tea from a shop on another floor, or from somewhere outside the mall that's deliverable by scooter? Just order it, and the delivery guy will walk straight into the restaurant and bring it to your table. This is pretty normal in China, so you don't need to worry about people saying you can't bring outside drinks.</p>
<p>The catch: you need a Chinese SIM card to use the apps (bring your passport to a carrier store, or grab one at the airport). Totally worth it. <a href="https://english.shanghai.gov.cn/en-Individuals-MobileandInternet-Mobilephone/20260813/cb62ccf29651428f995a92255cd3291a.html">How to get one ↗</a></p></div>'''



FEI = bcard("费大厨","Fèi Dàchú","Fei Da Chu · Hunan food",
 P("Really good Hunan food, with lots of locations in both Shanghai and Shenzhen. You'll want at least a little spice tolerance. It's not ridiculously spicy, but I'd still put it at moderate or so. Get:")
 + UL(f"Their pork fried with green chili peppers, {D('辣椒炒肉','làjiāo chǎoròu')}, which is their classic",
      f"The eggplant mashed with green chili peppers and century egg, {D('皮蛋青椒擂茄子','pídàn qīngjiāo léi qiézi')}. A bit polarizing for foreigners, but I absolutely love it and it's one of their top hits",
      f"Their massive lemon iced tea, which helps cool things down",
      f"The fresh beef fried with red chili peppers, {D('小炒黄牛肉','xiǎochǎo huáng niúròu')}. Some people I meet prefer it, so it's worth a try too")
 + P("Then get anything else that looks good on their menu. Everything tastes so good there, you can't go wrong with ordering anything.") + TIPS("This is a chain with tons of locations. You'll usually wait less in line if you pick a less popular location at some smaller mall. There's also one right next to both the St. Regis and the Grand Hyatt malls, if you happen to be staying at either.", "Lines are often long in either city, so maybe try to come a little before typical lunch or dinner time to beat the lines, or be ready to grab a number and wait at least 20–60 minutes, depending on which location you go to and the time of day."),
 photo=['img/fei_pork.jpg','img/feidachu2.jpg','img/fei_tea.jpg','img/fei_store.jpg'], cap='辣椒炒肉 · 皮蛋青椒擂茄子 · 大王冰冻柠檬茶')

HJYQ = bcard("很久以前羊肉串","Hěn Jiǔ Yǐqián Yángròuchuàn","Hen Jiu Yi Qian · “Long, Long Ago” lamb skewers",
 P("Fucking amazing skewers. Line up early for lunch or dinner, or go on a weekday: I once tried to go in Shanghai on a Saturday and the wait was about 6 hours.")
 + UL(f"Great lamb skewers ({D('呼伦贝尔羊肉串',HLB)}) and great beef skewers",
      f"Garlic chicken skewers ({D('蒜香鸡翅','suànxiāng jīchì')}), might actually be my favourite here",
      f"Eel ({D('烤鳗鱼','kǎo mányú')}), Hokkaido bread ({D('北海道吐司','Běihǎidào tǔsī')}) and potato ({D('烤土豆','kǎo tǔdòu')}): people tend to pass on those, but they're all exceeds-expectations",
      f"{D('疙瘩汤','gēda tāng')}: fresh doughy noodle drops in a soup with tomato and eggs. Love this thing, a dish from the north")
 + P("The service is excellent. They cook everything on an auto-rotating grill in front of you, position the skewers so everyone at the table can reach, and even take the chicken wing off the bone for you. If you're happy with the service, there's even a tipping option where you place your orders if you wanna send them some bonus.") + TIPS("This is a chain, so search up the nearest one to you on Dianping. I personally like to go to the one at COCO Park in Futian, but it can get quite crowded.", "They have a mini-app. Just search the restaurant name <span class='zplain'><b>很久以前羊肉串</b></span> in WeChat 微信 and you can start lining up for any location remotely, and see how long the wait is."),
 photo=['img/hjyq_u1.jpg','img/hjyq_u2.jpg','img/hjyq_geda.jpg'], cap='Skewers · 疙瘩汤')

XJ = bcard("新疆菜","Xīnjiāng cài","Xinjiang food",
 P(f"No specific place in mind: honestly just go into Dianping, punch in {D('新疆菜','Xīnjiāng cài')}, and go to a nearby one with good ratings. Make sure to get:")
 + UL(f"{D('烤包子','kǎo bāozi')}: baked buns with meat inside, often lamb",
      f"{D('大盘鸡','dàpánjī')}: a big plate of chicken with hand-pulled noodles and lots of spices")
 + P("Then order whatever else looks good. You can't go wrong.",
     "This is Uyghur food, and they're Muslim, so there won't be any pork. These restaurants often have traditional dancing and music while you eat."),
 photo=['img/xj_kbz.jpg','img/xj_pot.jpg','img/xj_bm.jpg','img/xj_big.jpg'], cap='烤包子 · 大盘鸡 · 拌面 · 大盘鸡')

BOT = bcard("Bottega","","Italian · Neapolitan pizza and pasta",
 P("It may be surprising that I'm recommending an Italian restaurant in Shanghai, but honestly I think it's just that good.")
 + UL(f"Bolognese pasta, {D('牛肉意面','niúròu yìmiàn')}: highly, highly recommend", "Any pizza you desire")
 + P("I think Shanghai may actually have better Italian food than North America, but maybe you'll disagree. Highly recommend trying it if you get the chance."), photo='img/bottega.jpg', cap='牛肉意面 · pizza')

CDAS = bcard("潮德阿水牛肉火锅","Cháo Dé Ā Shuǐ Niúròu Huǒguō","Chaode A Shui · classic Chaoshan beef hot pot",
 P("My girlfriend is from Chaoshan and says this place is better than most hot pot places in Chaoshan itself. They get 3–4 beef shipments straight from the farm every day, killed hours before you eat it. Between this and Chaofa (below), you can't go wrong with either, but I'd lean slightly toward this one for something more classic and special. Get:")
 + UL(f"The big beef platter ({D('牛转乾坤大拼盘','niú zhuǎn qiánkūn dà pīnpán')}): comes on a wooden board shaped like a cow so you can see exactly which part of the cow each cut comes from",
      f"Their fresh beef balls, {D('牛肉丸','niúròu wán')}: famous in that region",
      f"The high-end fatty cuts like {D('雪花肉','xuěhuā ròu')}: closest to the fatty, expensive stuff we order at hot pot places in North America")
 + TIPS("This is a chain, so search up the closest one to you on Dianping.", "Don't come too late for dinner; around 6:30 PM or earlier is ideal, since the 雪花肉 can sell out quickly.", f"There's also one at Sea World {z('海上世界','Hǎishàng Shìjiè')} in Nanshan, which is quite nice, so if you plan to go there (see the <span class=\"zplain\">Nanshan</span> section of this guide), you could hit this place up. I think the <span class=\"zplain\">Nanshan</span> location typically has less of a wait and sells out of its high-end cuts less quickly, since <span class=\"zplain\">Nanshan</span> is a bit far out for a lot of folks."),
 photo=['img/cdas.jpg','img/cdas2.jpg'], cap='')

CF = bcard("潮发潮汕牛肉店","Cháo Fā Cháoshàn Niúròu Diàn","Chaofa · Chaoshan beef hot pot",
 P("They get a couple of shipments straight from the farm every day (in the photo above, you can actually see they wrote down the times of the beef shipments arriving at the store), killed hours before you eat it. Absolutely delicious, but doesn't use the traditional bland Chaoshan broth, as this one has more flavor (which, by North American standards, is probably a more normal soup-base strength).")
 + UL(f"Fresh beef balls, {D('牛肉丸','niúròu wán')}: you MUST try them. Love the ones they sell here.",
      f"{D('雪花肉','xuěhuā ròu')}: the best and most popular cut",
      "Whatever other meats look good to you")
 + P("Love this place for a good bite.") + TIPS("This is a chain with several locations, so search up the closest one to you on Dianping.", "If you happen to be staying at the St. Regis, the KK Mall right next door has one."), photo=['img/cf1.jpg','img/cf2.jpg'], cap='')

CSS = open("/home/claude/style.css").read()

HEAD = lambda t: f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>{t}</title><style>{CSS}</style></head><body>
<header><h1 class="title">{t}</h1></header>
{TAKEOUT}'''

def region(zh, py, en, intro=""):
    i = f'<p class="regintro">{intro}</p>' if intro else ""
    return f'<h1 class="region">{en} <span class="z big">{zh}<i>{py}</i></span></h1>{i}'
def rh2(zh, py, en, intro=""):
    i = f'<p class="regintro">{intro}</p>' if intro else ""
    return f'<h2 class="ht">{en} <span class="z">{zh}</span></h2>{i}'
def rsub(t): return f'<h3 class="rsub">{t}</h3>'

LF_OVERVIEW = '<div class="card ov nopy">' + P("All of my food recs are chains and can easily be found in the <span class=\"zplain\">Luohu/Futian</span> area by just searching the nearest one to you. Below are some additional spots that you may be interested in visiting.") \
\
 + rsub(f"COCO Park <span class=\"zplain\">Futian</span> {z('购物公园','Gòuwù Gōngyuán')} + surrounding area") + P(f"Great vibes for walking around and enjoying the city views, especially with all the animated lights on the city buildings going on at night. There are also smaller malls nearby which you can walk to from COCO Park, just to get some steps in and enjoy the city views on the way. They are called {z('卓悦中心','Zhuóyuè Zhōngxīn')} and {z('领展中心城','Lǐngzhǎn Zhōngxīn Chéng')}. Also, <span class=\"zplain\"><b>很久以前羊肉串</b></span> from my main food recs is here, and I love going to this location (downside being the wait is long, so grab a number early or remotely line up on the WeChat mini-app).") \
 + '<div class="fullrow corow">' + phot(['img/coco2.jpg','img/coco1.jpg','img/coco3.jpg'], 'COCO Park') + '</div>' \
 + '<div class="keepls">' + P("Some views of the animated lights on buildings in <span class=\"zplain\">Futian</span>:") + '<div class="fullrow lsrow">' + phot(['img/smzx1.jpg','img/smzx2.jpg','img/smzx3.jpg'], "Taken at <span class=\"zplain\">市民中心</span>, but you don't need to go there; you'll see plenty of these just walking around outside COCO Park.") + '</div>' + '</div>' \
 + '<div style="break-before:page"></div>' + rsub(f"{z('东门老街','Dōngmén Lǎojiē')} <span class=\"zplain\">(Dongmen Old Street)</span>") + P(f"For street food/night-market vibes. I have no must-try food recs there, but I do occasionally enjoy having the {z('八哥酸辣粉','Bā Gē Suānlà Fěn')} <span class=\"zplain\">(Chongqing sour spicy noodles)</span>.") \
 + '<div class="fullrow dmrow">' + phot(['img/dm1.jpg','img/dm2.jpg','img/dm3.jpg'], '') + phot(['img/dm4.jpg','img/dm5.jpg','img/dm6.jpg','img/dm7.jpg'], '东门老街') + phot(['img/slf3.jpg','img/slf1.jpg','img/slf2.jpg'], '八哥酸辣粉') + '</div>' \
 + '<div style="break-before:page"></div>' + rsub(f"{z('万象城','Wànxiàng Chéng')} <span class=\"zplain\">(MixC mall)</span>") + P("A massive designer mall connected to the Grand Hyatt with plenty of food options. Also a 15–20 minute walk from <span class=\"zplain\"><b>东门老街</b></span>. It's a solid choice if you're looking for a big mall with high-end vibes, but at the end of the day it's just a big mall.") + '<div class="fullrow dmrow">' + phot(['img/mixc1.jpg','img/mixc2.jpg','img/mixc3.jpg'], '万象城') + '</div>' + rsub(f"{z('华强北','Huáqiángběi')} <span class=\"zplain\">(Huaqiangbei)</span>") + P("I pretty much never go here anymore after I came here for the first time I visited Shenzhen, but it's a classic for first-timers, so I should mention it. You can see a bunch of knockoff and cheap electronics, like $15 AirPods, Apple Watches, etc. It's a fun area to see electronics products and accessories, since it's such a big industry in Shenzhen.", "You can practice your negotiation skills with them to ask for lower prices! It doesn't matter if your Chinese is bad; the trick is just to walk away when you ask for a lower price and they refuse, and wait for them to yell a lower number as your back is turned.") + '<div class="fullrow hqrow">' + phot(['img/hqb2.jpg','img/hqb1.jpg','img/hqb4.jpg'], '') + phot(['img/hqb5.jpg','img/hqb6.jpg'], '华强北. The max price of any item in the bottom-right photo of things I bought from Huaqiangbei was $15.') + '</div>' \
 + '</div>'
NS_OVERVIEW = '<div class="card ov nopy">' \
 + '<div class="nobrk">' + rsub(f"Sea World {z('海上世界','Hǎishàng Shìjiè')} and K11") + P(
  "I really like this area. You can walk between Sea World and K11 with a nice view of the water. I think the inside of the K11 mall is actually quite boring, so you can skip going inside of it if you'd like. But the surrounding area and the water around it are worth taking a stroll around for some nice views. Sea World is where you'll see the most foreigners in Shenzhen, with lots of food options.", f"My suggestion would be to arrive at {z('海上世界','Hǎishàng Shìjiè')} for dinner, maybe early afternoon or evening, then you can navigate/walk to the K11 mall, where you will walk by some beautiful views of the water on the way at night. You can also bike to Sea World and get a nice view of the seawall and Hong Kong while you're at it. For that, see biking route details in the section right below.") + '<div class="fullrow swrow">' + phot(['img/sw10a.jpg'], '') + phot(['img/sw1.jpg','img/sw5.jpg'], '') + phot(['img/sw8.jpg','img/sw11.jpg'], '海上世界. The boat is not a real ferry; you can go on it and eat on it.') + '</div>' + rsub("Good food in this area:") + UL(
  "From the main food recs section: <span class=\"zplain\"><b>潮德阿水牛肉火锅</b></span> (hot pot) and <span class=\"zplain\"><b>79号渔船</b></span> (seafood) at Sea World",
  "Extra bonus rec: <span class=\"zplain\">Madloba</span> (Georgian food) at Sea World. I've been here a couple of times and really liked it. I have a Georgian friend who tried it and said the food was authentic. Nice vibes, and they sometimes have some live music. I like their kebabs/shashlik, cheese boat, soups and fries. I would stay away from the thing that looks like Chinese xiaolongbao. I tried it and thought it didn't taste very good." + '<div class="fullrow">' + phot(['img/mad5.jpg','img/mad1c.jpg','img/mad2.jpg','img/mad3.jpg'], 'Madloba') + '</div>') + '</div>' \
 + '<div style="break-before:page"></div>' + rsub("Bike to Sea World / K11 area (~1.5–2 hours)") + P(f"Take public transit or a Didi to <span class=\"zplain\"><b>深圳湾公园地铁站C口 or D2口</b></span> (Shenzhen Bay Park metro station, Exit C or D2). City bikes should be very close to the exit. Scan one with WeChat to rent it (foreigners like me can usually rent the yellow and blue ones, but not the green ones). Go on a weekday if you can, since on weekends the bikes are sometimes all taken.", f"From there, follow the {z('深圳湾','Shēnzhèn Wān')} seawall path to {z('海上世界','Hǎishàng Shìjiè')} (Sea World). You can also see Hong Kong across the water! The biking route is below, but you shouldn't need to constantly look at it, as it's a pretty clear path, and as long as you're biking in the correct direction you shouldn't get lost. You'll probably only need to check your phone to see how far you are from the destination. It takes me ~1.5–2 hours (and note I'm a pretty slow biker). The first ~20–25 minutes near the park are a bit of an obstacle course with all the people walking around, especially if you do this on a weekend, but after that it's smooth sailing with plenty of room to bike freely.") + "<p style=\"color:#c0392b\"><b>Note:</b> As of Sept 2026, I think there was construction on the path as you get closer to Sea World, so you may need a brief (~10 min) detour onto the road before getting back on the trail. At <span class=\"zplain\">海上世界</span> there are plenty of designated spots to park the bike. You can also see nearby drop-off spots in the rental mini-app (re-scan the code to pop it up again).</p>" + '<div class="fullrow bkrow">' + phot(['img/bike/map.jpg','img/bike/t1.jpg','img/bike/t2.jpg','img/bike/t3.jpg'], '') + phot(['img/bike/b2.jpg','img/bike/b6.jpg','img/bike/b7.jpg','img/bike/b8.jpg'], 'Photos of the bike path and views') + '</div>' \
 + rsub(f"MixC World {z('万象天地','Wànxiàng Tiāndì')}") + P(f"There's also a big mall, MixC World, in Nanshan that requires you to call a Didi to get to. IMO it's not much different than going to one of the big malls in <span class=\"zplain\">Luohu/Futian</span>, but good to know that it's there in case you want to go to another mall.") + '</div>'


MADLOBA = bcard("Madloba","","Madloba · Georgian food", P(
 "Georgian food in Shenzhen! I've been here a couple of times and really liked it. I have a Georgian friend who tried it and said the food was authentic. Nice vibes, and they sometimes have some live music. I like their:")
 + UL("Kebabs/shashlik", "Cheese boat", "Soups", "Fries")
 + P("I would stay away from the thing that looks like Chinese xiaolongbao. I tried it and thought it didn't taste very good.")
 + TIPS(f"It's at Sea World {z('海上世界','Hǎishàng Shìjiè')} in <span class=\"zplain\">Nanshan</span>."),
 photo=['img/mad4.jpg','img/mad1.jpg','img/mad2.jpg','img/mad3.jpg'], cap='')

def nobreak(x): return x
SH = ''
OH_OVERVIEW = '<div class="card ov nopy">' + rsub(f"OH Bay {z('欢乐港湾','Huānlè Gǎngwān')} + Michelin street") \
 + P("Want a bike ride and nice views, but not the crazy 1.5–2 hour ride from the <span class=\"zplain\">Nanshan</span> section? Come here for an easy, casual 20–25 min ride with a much calmer vibe than the rest of Shenzhen. Might be my favorite area to just decompress/destress. There's also a mall (top-right image) and Michelin street (next section) for good food and a rest. <span class=\"zplain\">宝安</span> is a little further from the city center than <span class=\"zplain\">Nanshan</span>, so it's best to call a Didi to get here.") \
 + '<div class="fullrow ohrow">' + phot(['img/oh/r1.jpg','img/oh/v6.jpg','img/oh/m2.jpg'], '') + phot(['img/oh/v8.jpg','img/oh/v9.jpg','img/oh/v10.jpg'], '') + phot(['img/oh/n2.jpg','img/oh/s2.jpg','img/oh/bk.jpg'], '欢乐港湾. Top-left: the view from the restaurant <span class="zplain">藏巷庭院</span>. Bottom-right: a spiral bookstore in this area that\'s popular on social media (I haven\'t been myself, but just putting as an FYI since some people like it and it\'s in this area).') + '</div>' \
 + '<div style="break-before:page"></div>' + rsub("Michelin street") + P("Also in the <span class=\"zplain\">欢乐港湾</span> area is Michelin street. It's a street that has ONLY Michelin-recommended food. You can sit in any of the Michelin-recommended restaurants and place orders at all the restaurants in the area, and they will walk over to where you're sitting and deliver it. For example, see these photos, where they got Michelin-recommended <span class=\"zplain\">卤肉饭</span> (braised pork rice), Chengdu noodles and ice cream all in one place.") \
 + '<div class="fullrow">' + phot(['img/oh/f1.jpg','img/oh/f2.jpg','img/oh/f3.jpg','img/oh/f4.jpg'], 'This is Michelin street. Every restaurant there is Michelin recommended, and they are also relatively quite cheap.') + '</div>' \
 + '</div>'
MADLOBA = MADLOBA.replace('<div class="card">','<div class="card sm">',1)
SZT = "Shenzhen Guide: Food & Places"
import datetime as _dt, zoneinfo as _zi
_now=_dt.datetime.now(_zi.ZoneInfo("Asia/Shanghai")); UPDATED=f"{_now:%b} {_now.day}, {_now.year}"
TOC_ITEMS = [("before","Takeout",0),("stay","Some Hotels to Stay At",0),("food","Main Food Recs",0),("areas","Areas to Visit",0),
 ("luohu","Luohu / Futian",1),("p-coco","COCO Park",2),("p-dongmen","东门老街 (Dongmen Old Street)",2),("p-mixc","万象城 (MixC mall)",2),("p-hqb","华强北 (Huaqiangbei)",2),
 ("nanshan","Nanshan",1),("p-seaworld","Sea World / K11",2),("p-bike","Bike to Sea World",2),("p-mixcworld","MixC World",2),
 ("ohbay","Bao'an",1),("p-ohbay","OH Bay + Michelin street",2),
 ("more","Secondary Food Recs - Honorable Mentions",0)]
def TOC(pages=None, items=None):
    rows="".join(f'<li class="lv{lv}"><a href="#{k}"><span class="zplain">{t}</span><span class="tocdots"></span><span class="tocpg">{(pages or {}).get(k,"")}</span></a></li>' for k,t,lv in (items or TOC_ITEMS))
    return f'<nav class="toc"><h2>Contents</h2><ul>{rows}</ul>__DL__</nav>'
def SZ_BUILD(pages=None):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{SZT}</title><style>{CSS}</style></head><body>
<header><h1 class="title">{SZT} <span class="byline">Written by Theo Ko · Last updated {UPDATED}</span></h1></header>
{TOC(pages)}
<section class="sec pagebrk"><h1 class="section" id="before">Takeout <span class="z">外卖</span></h1>
{TAKEOUT.replace(TAKEOUT[:TAKEOUT.index("</h2>")+5],"")}</section>
<section class="sec" style="margin-top:30px"><h1 class="section" id="stay">Some Hotels to Stay At</h1>
{HOTEL}</section>
<section class="sec pagebrk"><h1 class="section" id="food">Main Food Recs</h1>
{FEI}{HJYQ}{CDAS}{CF}{YC79}</section>
<section class="sec pagebrk"><h1 class="section" id="areas">Areas to Visit</h1>
<div class="arealead"><b>If you only have time for a few, these are my top 3 (in no particular order, since where you should go really depends on the vibe you\'re looking for):</b><ul><li><a href="#p-ohbay"><span class="zplain"><b>欢乐港湾</b> (OH Bay)</span></a> <span class="zplain">in Bao\'an: relaxing vibes and great views, away from the city. Michelin-recommended food and casual biking.</span></li><li><a href="#p-seaworld"><span class="zplain"><b>海上世界</b> (Sea World)</span></a> <span class="zplain">in Nanshan: nice views and lots of food options. Not as busy as the Futian city center, but still a bit lively. It\'s where the foreigners like to hang out in Shenzhen, and you can bike there along the seawall.</span></li><li><a href="#p-coco"><span class="zplain"><b>COCO Park</b> + surrounding area</span></a> <span class="zplain">in Futian: the city center. Very Shenzhen, and you\'ll see all the animated lights on the buildings.</span></li></ul></div>
<div id="luohu">''' + rh2("罗湖 / 福田","Luóhú / Fútián","Luohu / Futian", "This is where the Grand Hyatt, Park Hyatt, St. Regis and Shangri-La hotels are.") + f'''{LF_OVERVIEW}</div>
<div class="pagebrk" id="nanshan">''' + rh2("南山","Nánshān","Nanshan") + f'''{NS_OVERVIEW}</div>
<div class="pagebrk" id="ohbay">''' + rh2("宝安","Bǎo'ān","Bao'an") + f'''{OH_OVERVIEW}</div></section>
<section class="sec pagebrk"><h1 class="section" id="more">Secondary Food Recs - Honorable Mentions</h1>
<p class="regintro">Other things that may be of interest.</p>
{DIMSUM}{XJ}{SLF}{PJ}{SUSHIRO}</section>
</body></html>'''
SZ = SZ_BUILD()
import re as _r2
for _start,_id in [("COCO Park","p-coco"),("<span class=\"z\">东门老街","p-dongmen"),("东门老街","p-dongmen"),("<span class=\"z\">万象城","p-mixc"),("万象城","p-mixc"),("<span class=\"z\">华强北","p-hqb"),("华强北","p-hqb"),("Sea World","p-seaworld"),("Bike to Sea World","p-bike"),("MixC World","p-mixcworld"),("OH Bay","p-ohbay")]:
    if f'id="{_id}"' in SZ: continue
    _k=SZ.find('<h3 class="rsub">'+_start)
    if _k>=0: SZ=SZ[:_k]+f'<h3 class="rsub place" id="{_id}">'+SZ[_k+len('<h3 class="rsub">'):]
SZ = SZ.replace('<h2 class="ht">','<h2 class="ht area">')
SZ = SZ.replace('<h3 class="rsub">Good food in this area:</h3>','<h3 class="rsub minor">Good food in this area</h3>').replace('<h3 class="rsub">Michelin street</h3>','<h3 class="rsub minor">Michelin street</h3>')
SHT = "Shanghai Food Guide"
SH_TOC=[("before","Takeout",0),("food","Main Food Recs",0),("more","Secondary Food Recs - Honorable Mentions",0)]
SH = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{SHT}</title><style>{CSS}</style></head><body>
<header><h1 class="title">{SHT} <span class="byline">Written by Theo Ko · Last updated {UPDATED}</span></h1></header>
{TOC(None, SH_TOC)}
<section class="sec pagebrk"><h1 class="section" id="before">Takeout <span class="z">外卖</span></h1>
{TAKEOUT.replace(TAKEOUT[:TAKEOUT.index("</h2>")+5],"")}</section>
<section class="sec pagebrk"><h1 class="section" id="food">Main Food Recs</h1>
{SHNOTE}{SQ}{DHC}{FEI}{HJYQ}{XJ}{BOT}{BHL}</section>
<section class="sec pagebrk"><h1 class="section" id="more">Secondary Food Recs - Honorable Mentions</h1>
{RHG}{HAIRY}{SXM}</section>
</body></html>'''
SH = SH.replace("(see Shenzhen)", "(see my Shenzhen guide)")
SH = SH.replace(" There's also one right next to both the St. Regis and the Grand Hyatt malls, if you happen to be staying at either.", '')
SH = SH.replace(' I personally like to go to the one at COCO Park in Futian, but it can get quite crowded.', '')
SH = SH.replace('<p>The catch: you need a Chinese SIM card to use the apps (bring your passport to a carrier store, or grab one at the airport). Totally worth it. <a href="https://english.shanghai.gov.cn/en-Individuals-MobileandInternet-Mobilephone/20260813/cb62ccf29651428f995a92255cd3291a.html">How to get one ↗</a></p>', '<p class="simhead">BUT you need to get a Chinese SIM:</p><p>When I got mine, I just walked into a random carrier store in Shenzhen with my passport and they set it up for me. You can do the same, but I\'ve also seen in an online guide that you can get one at Shanghai Pudong airport. They have a service centre for foreigners there, so they probably speak English and can get you set up. <a href="https://english.shanghai.gov.cn/en-Latest-WhatsNew/20260424/88cde5e96ef242daa534102069450a03.html">See the guide ↗</a></p>')
SZ = SZ.replace('<p>The catch: you need a Chinese SIM card to use the apps (bring your passport to a carrier store, or grab one at the airport). Totally worth it. <a href="https://english.shanghai.gov.cn/en-Individuals-MobileandInternet-Mobilephone/20260813/cb62ccf29651428f995a92255cd3291a.html">How to get one ↗</a></p>', '<p class="simhead">BUT you need to get a Chinese SIM:</p><p>I just walked into a random carrier store in Shenzhen with my passport and they set me up. But AI also found these service centres for foreigners right where you arrive, which offer on-site SIM card services and look like they have English support. Probably more convenient. All you should need to bring is your passport.</p><ul class="get"><li><b>Shenzhen Bao\'an International Airport:</b> east side of the International Arrivals exit, Terminal 3. Open 24 hours.</li><li><b>Shenzhen Bay Checkpoint:</b> corridor outside the Immigration Hall. Open 6:00–24:00.</li><li><b>Futian Checkpoint:</b> exit of Gate 2. Open 9:00–21:00.</li></ul><p><a href="https://www.eyeshenzhen.com/content/2025-11/07/content_31759593.htm">Source: Eye Shenzhen ↗</a></p>')
SZ = SZ.replace("Chongqing noodles for dinner? What about Beijing roast duck for like $10? Don't know what to choose? It's OK, just order all of them", "Chongqing noodles for dinner? Don't know what to choose? It's OK, just order all three")
SH = SH.replace('<p class="simhead">BUT you need to get a Chinese SIM:</p>', '<div class="fullrow tkrow shtk">' + phot(['img/tk/logo.jpg','img/tk/riders.jpg','img/tk/claypot1.jpg','img/tk/claypot2.jpg'], '') + phot(['img/tk/combo.jpg','img/tk/tea.jpg','img/tk/bag.jpg'], "I ordered claypot rice and it literally came to my home in a claypot... Also, delivery fees are so cheap that I'll often order from a few places together, for example Japanese food and pizza in the bottom-left photo.") + '</div><p class="simhead">BUT you need to get a Chinese SIM:</p>', 1)
SH = SH.replace('<p class="simhead">BUT you need to get a Chinese SIM:</p>','<p class="simhead">BUT you need to get a Chinese SIM:</p><p>You need a Chinese phone number to sign up for the <span class="zplain"><b>美团</b></span> (Meituan) app and order takeout, so that\'s what the SIM card is for.</p>',1)
# Shanghai only: extra bullets + 抓饭 photo in the Xinjiang card (XJ is shared with Shenzhen)
_xj="a big plate of chicken with hand-pulled noodles and lots of spices</li>"
assert SH.count(_xj)==1
SH = SH.replace(_xj, _xj[:-5] + f" (can be a tad spicy depending on the place)</li><li>{D('羊肉串','yángròuchuàn')}: lamb skewers</li><li>{D('抓饭','zhuāfàn')}: rice cooked with lamb and carrots. It can look bland, but trust me, it's way more flavorful than it looks</li>")
_big='烤包子 · 大盘鸡 · 拌面 · 大盘鸡</figcaption>'
assert SH.count(_big)==1
_i=SH.index(_big); _j=SH.rindex('</div><figcaption>',0,_i)
from PIL import Image as _ZI
_w,_h=_ZI.open('img/zhuafan.jpg').size
SH = SH[:_j]+f'<img src="img/zhuafan.jpg" style="flex:{_w/_h:.4f} 1 0">'+SH[_j:_i]+'烤包子 · 大盘鸡 · 拌面 · 大盘鸡 · 抓饭 (抓饭 photo: <a href="https://commons.wikimedia.org/wiki/File:Polu_at_Yisilan_Restaurant_Beijing_%2820171027184234%29.jpg">N509FZ</a>, '+CCSA+')</figcaption>'+SH[_i+len(_big):]
# PDF only: slightly smaller Bottega photo keeps Xinjiang + Bottega on one page
SH = SH.replace('</style>','@media print{.ph img[src*="bottega"]{max-height:1.95in!important}.ph img[src*="sanxia"]{max-height:1.3in!important}.ph:has(img[src*="sanxia"]) figcaption{display:none}.ph.two:has(img[src*="rhg_"]) .row{width:65%;margin:0 auto}}</style>',1)
open("/home/claude/guide_sh.html","w").write(SH)
SZ = SZ.replace('<p class="simhead">BUT you need to get a Chinese SIM:</p>', '<div class="fullrow tkrow">' + phot(['img/tk/logo.jpg','img/tk/riders.jpg','img/tk/claypot1.jpg','img/tk/claypot2.jpg'], '') + phot(['img/tk/combo.jpg','img/tk/tea.jpg','img/tk/bag.jpg'], "I ordered claypot rice and it literally came to my home in a claypot... Also, delivery fees are so cheap that I'll often order from a few places together, for example Japanese food and pizza in the bottom-left photo.") + '</div><p class="simhead">BUT you need to get a Chinese SIM:</p>', 1)
SZ = SZ.replace('<p class="simhead">BUT you need to get a Chinese SIM:</p>','<p class="simhead">BUT you need to get a Chinese SIM:</p><p>You need a Chinese phone number to sign up for the <span class="zplain"><b>美团</b></span> (Meituan) app and order takeout, so that\'s what the SIM card is for.</p>',1)
open("/home/claude/guide_sz.html","w").write(SZ)
print("ok")

# ---------- post-process: every romanized name gets Chinese + pinyin, every bare Chinese name gets pinyin ----------
import re as _re
EN = [
 ("No. 79 Fishing Boat","79号渔船","79 Hào Yúchuán"), ("79 Fishing Boat","79号渔船","79 Hào Yúchuán"),
 ("Hen Jiu Yi Qian","很久以前","Hěn Jiǔ Yǐqián"), ("Chaode A Shui","潮德阿水","Cháo Dé Ā Shuǐ"),
 ("Fei Da Chu","费大厨","Fèi Dàchú"), ("Chaofa","潮发潮汕牛肉店","Cháo Fā Cháoshàn Niúròu Diàn"), ("Pei Jie","珮姐","Pèi Jiě"),
 ("Fan Lou","蘩楼","Fán Lóu"), ("Dian Dou De","点都德","Diǎn Dū Dé"), ("Sushiro","寿司郎","Shòusī Láng"),
 ("Ren He Guan","人和馆","Rén Hé Guǎn"), ("Da Hu Chun","大壶春","Dà Hú Chūn"), ("Ba He Li","八合里","Bā Hé Lǐ"),
 ("Dao Shan Cun","稻山村","Dào Shān Cūn"), ("Sea World","海上世界","Hǎishàng Shìjiè"), ("OH Bay","欢乐港湾","Huānlè Gǎngwān"),
 ("MixC World","万象天地","Wànxiàng Tiāndì"), ("MixC","万象城","Wànxiàng Chéng"), ("KK Mall","京基百纳空间","Jīngjī Bǎinà Kōngjiān"),
 ("Dongmen Old Street","东门老街","Dōngmén Lǎojiē"), ("Dongmen","东门","Dōngmén"),
 ("Shopping Park","购物公园","Gòuwù Gōngyuán"), ("Huaqiangbei","华强北","Huáqiángběi"), ("Yifang Tiandi","壹方天地","Yīfāng Tiāndì"),
 ("Chaoshan","潮汕","Cháoshàn"), ("Dianping","大众点评",""), ("Alipay","支付宝","Zhīfùbǎo"),
 ("WeChat Pay","微信支付","Wēixìn Zhīfù"), ("Futian","福田","Fútián"), ("Nanshan","南山","Nánshān"), ("Luohu","罗湖","Luóhú"),
 ("Longhua","龙华","Lónghuá"), ("Bao'an","宝安","Bǎo'ān"), ("Pingshan","坪山","Píngshān"), ("Guangming","光明","Guāngmíng"),
 ("Guomao","国贸","Guómào"), ("Xinjiang","新疆","Xīnjiāng"), ("Suzhou","苏州","Sūzhōu"),
]
ZH = [("金光华广场","Jīnguānghuá Guǎngchǎng"),("中航城君尚","Zhōnghángchéng Jūnshàng"),("华强北路","Huáqiángběi Lù"),
 ("湾区之光","Wānqū Zhī Guāng"),("万象天地","Wànxiàng Tiāndì"),("万象城","Wànxiàng Chéng"),("东门老街","Dōngmén Lǎojiē"),
 ("蘩楼","Fán Lóu"),("国贸","Guómào"),("大众点评",""),("壹方天地","Yīfāng Tiāndì"),("海上世界","Hǎishàng Shìjiè"),
 ("费大厨","Fèi Dàchú"),("潮汕","Cháoshàn"),("苏州","Sūzhōu")]
PROT = _re.compile(r'(<title>.*?</title>|<div class="(?:dz|hz|he)">.*?</div>|<p class="lead">.*?</p>|<span class="z[^"]*">.*?</span>|<style>.*?</style>|<a [^>]*>)', _re.S)
def _fix(h):
    parts = PROT.split(h); out=[]; pos=0
    enmap={e:(z_,p) for e,z_,p in EN}; zhmap=dict(ZH)
    pat=_re.compile('|'.join(_re.escape(k) for k in sorted(list(enmap)+list(zhmap), key=len, reverse=True)))
    for i,seg in enumerate(parts):
        if i%2==1 or not seg: out.append(seg); pos+=len(seg); continue
        def sub(m, seg=seg, base=pos):
            k=m.group(0); st=base+m.start(); en=base+m.end()
            if k in enmap:
                zh,py=enmap[k]
                if zh in h[max(0,st-220):st] or zh in h[en:en+60]: return k
                # skip text inside tags (e.g. attributes)
                return f'{k} <span class="z">{zh}{f"<i>{py}</i>" if py else ""}</span>'
            py=zhmap[k]
            if not py: return k
            if py in h[en:en+80]: return k
            return f'<span class="z">{k}<i>{py}</i></span>'
        # only replace in text, not inside tags
        sub_parts=_re.split(r'(<[^>]+>)', seg); acc=[]; off=pos
        for sp in sub_parts:
            if sp.startswith('<'): acc.append(sp)
            else: acc.append(pat.sub(lambda m, b=off: sub(m, base=b), sp))
            off+=len(sp)
        out.append(''.join(acc)); pos+=len(seg)
    return ''.join(out)
for _f in ("/home/claude/guide_sh.html","/home/claude/guide_sz.html"):
    _h=open(_f).read()
    open(_f,"w").write(_fix(_h))
print("fixed")
