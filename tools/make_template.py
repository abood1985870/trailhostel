import re
s=open('aljabal/index.html').read()
def rep(a,b,count=1,regex=False):
    global s
    if regex:
        n=len(re.findall(a,s,flags=re.S));assert n==count,(a[:50],n);s=re.sub(a,lambda m:b,s,flags=re.S)
    else:
        assert s.count(a)==count,(a[:50],s.count(a));s=s.replace(a,b)
rep(r'<title>.*?</title>','<title>{{NAME}} — {{CITY}} | احجز يومك</title>',regex=True)
rep(r'<meta name="description" content="[^"]*">','<meta name="description" content="{{DESC}}">',regex=True)
rep(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="{{NAME}} — {{CITY}}">',regex=True)
rep(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="{{OG_DESC}}">',regex=True)
rep(r'<meta property="og:image" content="[^"]*">','<meta property="og:image" content="https://abood1985870.github.io/trailhostel/{{SLUG}}/img/{{OG_IMG}}.jpg">',regex=True)
rep(r'<div class="slides" id="slides">.*?</div>','<div class="slides" id="slides">\n{{SLIDES}}\n  </div>',regex=True)
rep('<div class="loc">📍 حائل</div>','<div class="loc">📍 {{CITY}}</div>')
rep('<h1>شاليه الجبل</h1>','<h1>{{NAME}}</h1>')
rep(r'<div class="tags">.*?</div>','<div class="tags">{{TAGS}}</div>',regex=True)
rep('<h2>وش فيه الشاليه؟</h2>','<h2>وش فيه {{UNIT}}؟</h2>')
rep(r'<div class="feats">.*?</div>\n    <div class="who">','<div class="feats">\n{{FEATS}}\n    </div>\n    <div class="who">',regex=True)
rep(r'<div class="who">.*?</div>\n  </section>','<div class="who">{{WHO}}</div>\n  </section>',regex=True)
rep(r'  <section>\n    <h2>جولة بالفيديو</h2>.*?</section>\n','{{VIDEO}}',regex=True)
rep('  <section id="book">','{{MAP}}  <section id="book">')
rep('صاحب الشاليه','صاحب {{UNIT}}',count=3)
rep(r'<div class="seg" id="seg">.*?</div>','<div class="seg" id="seg">{{TYPES}}</div>',regex=True)
rep(r'(<details><summary>كيف أحجز؟</summary>.*?</details>)\n    <details>.*?</details>\n    <details>.*?</details>',r'\1\n{{FAQ}}',regex=True) if False else None
s=re.sub(r'(<details><summary>كيف أحجز؟</summary><p>.*?</p></details>)\n.*?\n  </section>',lambda m:m.group(1).replace('صاحب الشاليه','صاحب {{UNIT}}')+'\n{{FAQ}}\n  </section>',s,count=1,flags=re.S)
rep('<footer>صفحة الحجز من qanoai — حائل</footer>','<footer>صفحة الحجز من qanoai</footer>')
rep('href="tel:+966551256285"','id="callBtn" href="tel:+{{PHONE}}"')
rep('const PHONE="966551256285", NAME="شاليه الجبل";','let PHONE="{{PHONE}}";const NAME="{{NAME}}";')
rep("text:NAME+' — حائل · احجز يومك'","text:NAME+' — {{CITY}} · احجز يومك'")
rep(r'const PH=\[.*?\];','const PH={{PH}};',regex=True)
rep("Promise.all([loadBooked('aljabal'),loadPricing('aljabal')]).then(([l,pr])=>{BOOKED=new Set(l);P=pr;",
    "Promise.all([loadBooked('{{SLUG}}'),loadPricing('{{SLUG}}')]).then(([l,pr])=>{BOOKED=new Set(l);P=pr;if(P.phone){PHONE=P.phone;document.getElementById('callBtn').href='tel:+'+PHONE}if(!PHONE)document.getElementById('callBtn').style.display='none';")
rep("const m=minPrice(P),same=m===P.base&&!P.weekend_price&&!(P.rules||[]).length;","const m=minPrice(P),same=m===P.base&&!P.weekend_price&&!Object.keys(P.weekday_prices||{}).length&&!(P.rules||[]).length;")
rep("if(P.weekend_price)t+='، والويكند '+P.weekend_price+' ريال';","if(P.weekend_price)t+='، والويكند '+P.weekend_price+' ريال';Object.entries(P.weekday_prices||{}).forEach(([d,v])=>t+='، و'+DAYN[d]+' '+v+' ريال');")
assert 'aljabal' not in s and '966551256285' not in s, [l for l in s.split('\n') if 'aljabal' in l or '9665512' in l]
open('tools/template.html','w').write(s)
print('ok', s.count('{{'))
