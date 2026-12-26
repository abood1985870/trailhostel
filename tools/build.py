import json,sys,html,os
T=open(os.path.join(os.path.dirname(__file__),'template.html')).read()
def esc(x):return html.escape(x,quote=True)
def render(c):
    slides='\n'.join(f'    <img src="img/{f}.jpg" alt="{esc(a)}"'+(' loading="lazy"' if i else '')+'>' for i,(f,a) in enumerate(c['slides']))
    tags=''.join(f'<span>{esc(t)}</span>' for t in c['tags'])
    feats='\n'.join(f'      <div class="feat"><div class="ic">{i}</div><div><b>{esc(b)}</b><small>{esc(s)}</small></div></div>' for i,b,s in c['feats'])
    who=''.join(f'\n      <div><span>{i}</span>{esc(t)}</div>' for i,t in c['who'])+'\n    '
    vids=c.get('videos',[])
    video=''
    if vids:
        items=''.join((f'<p class="hint" style="text-align:center;margin:10px 0 6px">{esc(v["label"])}</p>' if len(vids)>1 else '')+
            f'<div class="vid"><video src="{v["src"]}" poster="{v["poster"]}" controls playsinline preload="none"></video></div>' for v in vids)
        video=f'  <section>\n    <h2>جولة بالفيديو</h2>\n    {items}\n  </section>\n\n'
    mp=''
    if c.get('map'):
        mp=(f'  <section>\n    <h2>الموقع</h2>\n    <div class="card"><p class="hint" style="margin:0">📍 {esc(c["map_label"])}</p>'
            f'<a class="btn" style="background:#3b6fd8;box-shadow:none" href="{esc(c["map"])}" target="_blank" rel="noopener">افتح الموقع في الخرائط</a></div>\n  </section>\n\n')
    types=''.join(f'\n        <button type="button"{" class=\"on\"" if i==0 else ""}>{esc(t)}</button>' for i,t in enumerate(c['types']))+'\n      '
    faq='\n'.join(f'    <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in c['faq'])
    ph=json.dumps(c['gallery'],ensure_ascii=False)
    r={'NAME':c['name'],'CITY':c['city'],'DESC':esc(c['desc']),'OG_DESC':esc(c['og_desc']),'OG_IMG':c['og_img'],'SLUG':c['slug'],
       'SLIDES':slides,'TAGS':tags,'FEATS':feats,'WHO':who,'VIDEO':video,'MAP':mp,'TYPES':types,'FAQ':faq,'PH':ph,'UNIT':c['unit'],'PHONE':c.get('phone','')}
    s=T
    for k,v in r.items():s=s.replace('{{'+k+'}}',v)
    assert '{{' not in s
    os.makedirs(c['slug'],exist_ok=True);open(os.path.join(c['slug'],'index.html'),'w').write(s);print('built',c['slug'])
for f in sys.argv[1:]:render(json.load(open(f)))
A=open(os.path.join(os.path.dirname(__file__),'admin_template.html')).read()
for f in sys.argv[1:]:
    c=json.load(open(f));os.makedirs(c['slug']+'/admin',exist_ok=True)
    open(c['slug']+'/admin/index.html','w').write(A.replace('{{SLUG}}',c['slug']).replace('{{NAME}}',c['name']));print('admin',c['slug'])
