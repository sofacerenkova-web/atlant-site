import re, json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pages import PAGES
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM = "https://atlant-yurist.ru/"
BY = {p["slug"]: p for p in PAGES}
idx = open(f"{ROOT}/index.html", encoding="utf-8").read()

# 1. Shared stylesheet: all style blocks of the main page, in order
styles = re.findall(r"<style[^>]*>(.*?)</style>", idx, re.S)
SUB_CSS = r"""
/* ---- service pages ---- */
.sph{position:relative;background:radial-gradient(900px 600px at 78% 30%,rgba(197,160,89,.14),transparent 65%),linear-gradient(180deg,#0A1428,#0C1830);padding:clamp(130px,15vh,170px) 0 calc(var(--ov) + clamp(48px,6vh,80px));overflow:hidden}
.sph::before{content:"";position:absolute;inset:0;background:url(../img/logo-emblem.png) no-repeat right -6% bottom -30%/min(40vw,620px);opacity:.035;pointer-events:none}
.sph .w{position:relative;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(32px,5vw,96px);align-items:center}
.bc{display:flex;flex-wrap:wrap;gap:8px;font:400 13px/1.4 'Roboto',sans-serif;color:#8E99AE;margin-bottom:26px}.bc a{color:#C9D0DC;text-decoration:none}.bc a:hover{color:var(--gl)}.bc span{color:var(--g)}
.sph h1{font-size:clamp(32px,3.4vw,62px);line-height:1.06;margin:18px 0 22px;color:#fff;text-transform:uppercase;letter-spacing:.03em;text-wrap:balance}
.sph .lead{max-width:640px;font-size:clamp(16px,1.15vw,19px);color:#C4CCDA;line-height:1.65}
.sph .ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}.sph .ctas .btn{margin:0;width:auto;min-height:54px;padding:0 30px;display:inline-flex}
.chips{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:30px;font-size:14px;color:#AEB7C8}.chips b{color:var(--gl);font-weight:500}
.chips span{display:inline-flex;align-items:center;gap:10px}.chips span::before{content:"";width:6px;height:6px;transform:rotate(45deg);background:var(--g)}
.ph-fr{position:relative;border-radius:24px;overflow:hidden;aspect-ratio:1/1;max-height:620px;box-shadow:0 50px 100px -40px rgba(0,0,0,.9),0 0 0 1px rgba(197,160,89,.35)}
.ph-fr img{width:100%;height:100%;object-fit:cover;display:block}
.ph-fr::after{content:"";position:absolute;inset:14px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(227,201,142,.55);pointer-events:none}
.ph-fr .pt{position:absolute;left:28px;bottom:28px;padding:14px 20px;border-radius:12px;background:rgba(12,24,48,.78);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);box-shadow:inset 0 0 0 1px rgba(197,160,89,.45);z-index:1}
.ph-fr .pt small{display:block;font:500 11px/1 'Roboto',sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#AEB7C8}.ph-fr .pt b{display:block;margin-top:8px;font:500 24px/1 'Roboto',sans-serif;color:var(--gl)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,3vw,48px);align-items:start}
.two h2{font-size:clamp(28px,2.4vw,44px);text-transform:uppercase;letter-spacing:.03em;margin:12px 0 26px;line-height:1.08}
.ck{list-style:none;padding:0;margin:0;display:grid;gap:4px}.ck li{position:relative;padding:14px 0 14px 34px;border-bottom:1px solid var(--ln);font-size:17px;line-height:1.5}
.ck li::before{content:"";position:absolute;left:4px;top:22px;width:9px;height:9px;transform:rotate(45deg);background:linear-gradient(135deg,#E3C98E,#A9843F)}
.prc{border-radius:20px;padding:clamp(24px,2.6vw,40px)}
.prc .row{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:16px 0;border-bottom:1px dashed var(--ln)}.prc .row:last-of-type{border-bottom:0}
.prc .row span{font-size:16.5px;line-height:1.45}.prc .row b{flex:none;font:500 17px/1.2 'Roboto',sans-serif;color:#8A6828;white-space:nowrap}
.prc .nt{margin-top:18px;font-size:14px;color:var(--mut)}.prc .btn{display:flex;margin:22px 0 0;width:100%}
.sg3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 48px}.sg3 article{padding-top:26px;border-top:1px solid rgba(197,160,89,.35)}
.sg3 h3{font-size:clamp(22px,1.6vw,28px);text-transform:uppercase;letter-spacing:.02em;margin:0 0 14px;line-height:1.1}.sg3 p{color:var(--mut);font-size:16px;line-height:1.7}
.pg.p3{grid-template-columns:repeat(3,minmax(0,1fr))}
.kw{margin-top:28px;font-size:13px;color:var(--mut);text-align:center}
@media(max-width:980px){.sph .w,.two,.sg3,.pg.p3{grid-template-columns:minmax(0,1fr)}.ph-fr{aspect-ratio:4/3}.sph{padding-top:120px}}
@media(max-width:520px){.sph .ctas .btn{width:100%}.prc .row{flex-direction:column;gap:6px}}
"""
os.makedirs(f"{ROOT}/css", exist_ok=True)
SLCSS=open(f"{ROOT}/build/slider.css",encoding="utf-8").read()
SLJS=open(f"{ROOT}/build/slider.js",encoding="utf-8").read()+open(f"{ROOT}/build/fx.js",encoding="utf-8").read()
PRCSS=open(f"{ROOT}/build/premium.css",encoding="utf-8").read()+open(f"{ROOT}/build/legal.css",encoding="utf-8").read()+open(f"{ROOT}/build/modern.css",encoding="utf-8").read()
SLJS+=open(f"{ROOT}/build/consent.js",encoding="utf-8").read()
styles=[x for x in styles if "/* ---- horizontal sliders" not in x and "/* ---- premium polish" not in x]
open(f"{ROOT}/css/site.css", "w", encoding="utf-8").write("\n".join(styles) + SUB_CSS + SLCSS + PRCSS.replace("IMG/","../img/").replace("FONTS/","../fonts/"))

head_static = "".join(re.findall(r'<link rel="preload" href="fonts/[^>]*>', idx))
header = re.search(r"<header id=\"hdr\">.*?</header>", idx, re.S).group(0)
band = re.search(r"<section class=\"band[^\"]*\" id=\"kontakty\">.*?</section>", idx, re.S).group(0)
footer = re.search(r"<footer>.*?</footer>", idx, re.S).group(0)
cbar = re.search(r"<div class=\"cbar\".*?</div></div>", idx, re.S).group(0)
steps_sec = re.search(r"<section class=\"[^\"]*how[^\"]*\">.*?</section>", idx, re.S).group(0)
fav = re.search(r'<link rel="icon"[^>]*>', idx)
fav = fav.group(0) if fav else '<link rel="icon" href="img/favicon.png">'

# header links -> main page anchors
sub_header = header.replace('href="#top"', 'href="index.html"')
for a in ["uslugi", "keisy", "komanda", "otzyvy"]:
    sub_header = sub_header.replace(f'href="#{a}"', f'href="index.html#{a}"')

# footer: service links to pages
order = [p["slug"] for p in PAGES]
def foot_links(slugs):
    return "".join(f'<a href="{s}.html">{BY[s]["short"]}</a>' for s in slugs)
def make_footer(prefix_main):
    f = footer
    cols = re.findall(r'(<div><h4 class="cap">(?:Услуги|&nbsp;)</h4>)(.*?)(</div>)', f, re.S)
    f = f.replace(cols[0][0] + cols[0][1] + cols[0][2], cols[0][0] + foot_links(order[:7]) + cols[0][2])
    f = f.replace(cols[1][0] + cols[1][1] + cols[1][2], cols[1][0] + foot_links(order[7:]) + cols[1][2])
    f = f.replace('href="#top"', f'href="{prefix_main}"')
    return f

esc = html.escape
def ld(p):
    url = DOM + p["slug"] + ".html"
    return json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": p["short"], "url": url,
         "description": p["desc"], "image": DOM + "img/" + p["img"], "areaServed": {"@type": "City", "name": "Красноярск"},
         "provider": {"@id": DOM + "#org", "@type": "LegalService", "name": "Юридический центр «Атлант»", "telephone": "+7 904 898-45-55",
                      "address": {"@type": "PostalAddress", "streetAddress": "ул. Алексеева, 17, 1 этаж", "addressLocality": "Красноярск", "addressCountry": "RU"}},
         "offers": {"@type": "Offer", "priceCurrency": "RUB", "description": p["price"]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": DOM},
            {"@type": "ListItem", "position": 2, "name": "Услуги", "item": DOM + "#uslugi"},
            {"@type": "ListItem", "position": 3, "name": p["short"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    ]}, ensure_ascii=False)

ORN = '<div class="orn"><i></i><svg viewBox="0 0 12 12"><path d="M6 0l6 6-6 6-6-6z"/></svg><i></i></div>'
SCRIPT = """<script>{
const h=document.getElementById('hdr');const f=()=>h.classList.toggle('on',scrollY>40);addEventListener('scroll',f,{passive:true});f();
const cb=document.getElementById('cbar'),hero=document.querySelector('.sph'),ks=document.getElementById('kontakty');const vis={};
const io=new IntersectionObserver(es=>{es.forEach(e=>vis[e.target===hero?'h':'k']=e.isIntersecting);cb.classList.toggle('on',!vis.h&&!vis.k)},{threshold:.15});io.observe(hero);io.observe(ks);
document.querySelectorAll('form[data-f]').forEach(x=>x.addEventListener('submit',e=>{e.preventDefault();x.classList.add('sent');x.reset()}));
}</script>"""

CKB=(re.search(r'<div class="ckb".*?</div></div>', idx, re.S) or [""])[0]
def page(p):
    url = DOM + p["slug"] + ".html"
    steps = steps_sec
    st_texts = re.findall(r'(<div class="st">.*?</div>)', steps, re.S)
    # replace steps III and IV descriptions
    ps = re.findall(r"<p>(.*?)</p>", steps)
    st_ps = [x for x in ps]
    if len(st_ps) >= 4:
        steps = steps.replace(f"<p>{st_ps[-2]}</p>", f"<p>{esc(p['steps3'])}</p>", 1)
        steps = steps.replace(f"<p>{st_ps[-1]}</p>", f"<p>{esc(p['steps4'])}</p>", 1)
    b = band.replace('id="zayavka2"', 'id="zayavka"').replace('id="f2-', 'id="f3-')
    b = b.replace(f"<option>{p['topic']}</option>", f"<option selected>{p['topic']}</option>")
    rows = "".join(f'<div class="row"><span>{esc(a)}</span><b>{esc(c)}</b></div>' for a, c in p["work"])
    when = "".join(f"<li>{esc(x)}</li>" for x in p["when"])
    arts = "".join(f"<article><h3>{esc(h)}</h3><p>{esc(t)}</p></article>" for h, t in p["text"])
    faq = "".join(f"<details><summary>{esc(q)}<i>+</i></summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    rel = "".join(
        f'<a class="pc" href="{r}.html"><img src="img/{BY[r]["img"]}" alt="{esc(BY[r]["h1"])}" loading="lazy"><h3>{esc(BY[r]["short"])}</h3><p>{esc(BY[r]["lead"][:118].rsplit(" ",1)[0])}…</p><div class="pr"><em>{esc(BY[r]["price"])}</em><span>Подробнее →</span></div></a>'
        for r in p["rel"])
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="Юридический центр «Атлант»">
<meta property="og:title" content="{esc(p['title'])}"><meta property="og:description" content="{esc(p['desc'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOM}img/{p['img']}">
<meta name="geo.region" content="RU-KYA"><meta name="geo.placename" content="Красноярск">
{fav}
{head_static}
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">{ld(p)}</script>
</head>
<body>
{sub_header}
<main id="top">
<section class="sph"><div class="w">
<div>
<nav class="bc" aria-label="Хлебные крошки"><a href="index.html">Главная</a><span>/</span><a href="index.html#uslugi">Услуги</a><span>/</span>{esc(p['short'])}</nav>
<span class="cap">Юридический центр «Атлант» · Красноярск</span>
<h1>{esc(p['h1'])}</h1>
<p class="lead">{esc(p['lead'])}</p>
<div class="ctas"><a class="btn b1" href="#zayavka">Бесплатная консультация</a><a class="btn b2" href="tel:+79048984555">+7 904 898-45-55</a></div>
<div class="chips"><span><b>5,0</b> в 2ГИС, 70 оценок</span><span><b>4,9</b> на Яндекс Картах</span><span>Цена фиксируется в договоре</span></div>
</div>
<div class="ph-fr"><img src="img/{p['img']}" alt="{esc(p['h1'])} — юридический центр «Атлант»" fetchpriority="high"><div class="pt"><small>Стоимость</small><b>{esc(p['price'])}</b></div></div>
</div></section>

<section class="lt"><div class="w two">
<div><span class="cap">Когда обращаются</span><h2>С чем мы помогаем</h2><ul class="ck">{when}</ul></div>
<div class="prc fr"><span class="cap">Услуги и цены</span><h2>Что делаем</h2>{rows}<p class="nt">Первичная консультация бесплатная. Итоговая стоимость фиксируется в договоре, оплата наличными, картой, переводом или в рассрочку.</p><a class="btn b1" href="#zayavka">Узнать точную стоимость</a></div>
</div></section>

{steps}

<section class="lt"><div class="w">
<div class="sh"><span class="cap">Важно знать</span><h2>{esc(p['short'])}: на что обратить внимание</h2>{ORN}</div>
<div class="sg3" data-hs>{arts}</div>
</div></section>

<section class="alt"><div class="w">
<div class="sh"><span class="cap">Вопросы</span><h2>Частые вопросы</h2>{ORN}</div>
<div class="faq">{faq}</div>
</div></section>

<section class="lt"><div class="w">
<div class="sh"><span class="cap">Смотрите также</span><h2>Другие услуги юриста</h2>{ORN}</div>
<div class="pg p3" data-hs>{rel}</div>
</div></section>

{b}
</main>
{make_footer("index.html")}
{cbar}
{CKB}
{SCRIPT}
{SLJS}
</body>
</html>
"""

for p in PAGES:
    open(f"{ROOT}/{p['slug']}.html", "w", encoding="utf-8").write(page(p))


from legal_pages import LEGAL
LSCRIPT = """<script>{const h=document.getElementById('hdr');const f=()=>h.classList.toggle('on',scrollY>40);addEventListener('scroll',f,{passive:true});f();}</script>"""
for L in LEGAL:
    url = DOM + L["slug"] + ".html"
    ckb = re.search(r'<div class="ckb".*?</div></div>', idx, re.S)
    out = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(L['title'])}</title>
<meta name="description" content="{esc(L['desc'])}">
<link rel="canonical" href="{url}">
{fav}
{head_static}
<link rel="stylesheet" href="css/site.css">
</head>
<body>
{sub_header}
<main id="top">
<section class="sph sm"><div class="w"><div>
<nav class="bc" aria-label="Хлебные крошки"><a href="index.html">Главная</a><span>/</span>{esc(L['short'])}</nav>
<span class="cap">Юридический центр «Атлант» · правовая информация</span>
<h1>{esc(L['h1'])}</h1>
</div></div></section>
<section class="lt"><div class="w"><div class="lg">{L['body']}</div></div></section>
</main>
{make_footer("index.html")}
{ckb.group(0) if ckb else ''}
{LSCRIPT}
{SLJS}
</body>
</html>
"""
    open(f"{ROOT}/{L['slug']}.html", "w", encoding="utf-8").write(out)

# 2. main page: cards and footer link to pages
card_map = {"bankrotstvo": "bankrotstvo-fizicheskih-lic", "rosseti": "rosseti-tehprisoedinenie", "avtoyurist": "avtoyurist", "semeynye": "semeynyy-yurist"}
for cid, slug in card_map.items():
    idx = re.sub(rf'(<a class="pc" id="{cid}" href=")[^"]*"', rf'\g<1>{slug}.html"', idx)
sc_map = {"Списание долгов по кредитам": "spisanie-dolgov", "Возврат страховки по кредиту": "vozvrat-strahovki", "Отмена судебного приказа": "otmena-sudebnogo-prikaza",
          "Юрист по наследству": "yurist-po-nasledstvu", "Трудовой юрист": "trudovoy-yurist", "Защита прав потребителей": "zashchita-prav-potrebiteley",
          "Неустойка с застройщика": "neustoyka-zastroyshchik", "Юрист по договорам": "yurist-po-dogovoram", "Представительство в суде": "predstavitelstvo-v-sude",
          "Юридическое сопровождение": "soprovozhdenie-biznesa"}
for t, slug in sc_map.items():
    idx = re.sub(rf'<a class="sc fr" href="[^"]*">(<span class="md">(?:(?!</a>).)*?<h3>{t}</h3>)', rf'<a class="sc fr" href="{slug}.html">\1', idx, flags=re.S)
cols = re.findall(r'(<div><h4 class="cap">(?:Услуги|&nbsp;)</h4>)(.*?)(</div>)', idx, re.S)
idx = idx.replace("".join(cols[0]), cols[0][0] + foot_links(order[:7]) + cols[0][2])
idx = idx.replace("".join(cols[1]), cols[1][0] + foot_links(order[7:]) + cols[1][2])

# ---- index: sliders + SEO carousel ----
def card(i,p):
    t=p["h1"].replace(" в Красноярске","").split(":")[0]
    li="".join(f"<li>{esc(x)}</li>" for x in p["when"][:3])
    return (f'<article class="sk skp" tabindex="0"><img class="sk-i" src="img/{p["img"]}" alt="{esc(t)}" loading="lazy">'
            f'<div class="sk-b"><span class="sk-n">{i:02d}</span><h3><a href="{p["slug"]}.html">{esc(t)}</a></h3>'
            f'<div class="sk-x"><p>{esc(p["lead"])}</p><ul>{li}</ul><div class="sk-f"><em>{esc(p["price"])}</em><a href="{p["slug"]}.html">Подробнее</a></div></div></div></article>')
cards="".join(card(i+1,p) for i,p in enumerate(PAGES))
idx=re.sub(r'<div class="sg2">.*?</div>(\s*</div></section>)', '<div class="sg2">SEOCARDS</div>\\1', idx, count=1, flags=re.S) if '<!--seo-s-->' not in idx else idx
idx=idx.replace('<div class="sg2">SEOCARDS</div>','<!--seo-s--><div class="seo-s" data-hs="all">SEOCARDS</div><!--seo-e-->')
idx=re.sub(r'<!--seo-s-->.*?<!--seo-e-->', lambda m:'<!--seo-s--><div class="seo-s" data-hs="all">'+cards+'</div><!--seo-e-->', idx, flags=re.S)
for cls in ['pg','cg','tg','rg']:
    idx=re.sub(rf'<div class="{cls}">', f'<div class="{cls}" data-hs>', idx)
idx=re.sub(r'<style id="v1[78]">.*?</style>\n?','',idx,flags=re.S)
idx=re.sub(r'<!--sljs-->.*?<!--/sljs-->\n?','',idx,flags=re.S)
i=idx.rfind('<script>{'); idx=idx[:i]+'<style id="v17">'+SLCSS+'</style>\n<style id="v18">'+PRCSS.replace('IMG/','img/').replace('FONTS/','fonts/')+'</style>\n'+idx[i:]
idx=idx.replace('</body>','<!--sljs-->'+SLJS+'<!--/sljs-->\n</body>')
open(f"{ROOT}/index.html", "w", encoding="utf-8").write(idx)

# 3. sitemap + robots
urls = [DOM] + [DOM + s + ".html" for s in order] + [DOM + L["slug"] + ".html" for L in LEGAL]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{u}</loc><lastmod>2026-12-17</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if u==DOM else '0.8'}</priority></url>\n" for u in urls) + "</urlset>\n"
open(f"{ROOT}/sitemap.xml", "w").write(sm)
open(f"{ROOT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /build/\n\nUser-agent: Yandex\nAllow: /\nClean-param: utm_source&utm_medium&utm_campaign&utm_content&utm_term\n\nSitemap: {DOM}sitemap.xml\n")
print("ok", len(PAGES), "pages")
