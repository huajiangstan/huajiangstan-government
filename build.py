"""Build static pages from data/*.json. Python 3 standard library only."""
import json
from pathlib import Path
from html import escape
from urllib.parse import quote, urlparse
from datetime import datetime, timezone, timedelta
from country import build_country
from royal import build_royal
from government import build_government
from diplomacy import build_diplomacy
from homeextras import weather_panel,trivia_panel
from seo import write_seo
ROOT=Path(__file__).parent
def read(name): return json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8'))
site, sections, institutions=map(read,['site','sections','institutions'])
# One build timestamp for every page, independent of each visitor's clock.
UPDATED_AT=datetime.now(timezone(timedelta(hours=8))).replace(second=0,microsecond=0)
e=escape
def url(v): return e(v,quote=True)
def bi(zh,en,cls=''): return f'<span class="{cls} bilingual"><span lang="zh-Hant">{e(zh)}</span><span lang="en">{e(en)}</span></span>'
def media(video,zh,en):
    return f'<div class="video-block"><button class="video-load" type="button" data-youtube="{e(video)}" aria-label="{e(zh)} {e(en)}"><span class="play-icon" aria-hidden="true">▶</span>{bi(zh,en)}</button><p class="media-note">{ext("https://www.youtube.com/watch?v="+video,"在 YouTube 開啟","Open on YouTube","source-link")}</p></div>'
def ext(href,zh,en,cls=''): return f'<a class="{cls}" href="{url(href)}">{bi(zh,en)}<span aria-hidden="true" class="arrow">↗</span></a>'
def internal(href,zh,en,cls=''): return f'<a class="{cls}" href="{url(href)}">{bi(zh,en)}<span aria-hidden="true" class="arrow">→</span></a>'
def page_href(ident,p): return p+f'pages/{ident}.html'
def title(zh,en): return f'<h2>{bi(zh,en)}</h2>'
def heading(zh,en,desc='',desc_en=''): return f'<section class="page-heading"><div class="container"><a class="breadcrumb" href="../index.html">首頁 Home</a><h1>{bi(zh,en)}</h1>'+ (f'<p>{bi(desc,desc_en)}</p>' if desc else '')+'</div></section>'
def resource_card(i,p=""):
    labels={'library':'文','museum':'博','academy':'研','telegraph':'訊'}
    mark=f'<img class="resource-emblem" src="{p}assets/images/{e(i["image"])}" alt="" loading="lazy">' if i.get('image') else f'<div class="resource-mark" aria-hidden="true">{labels.get(i["id"],"國")}</div>'
    content=f'{mark}<h3>{bi(i["zh"],i["en"])}</h3><p>{bi(i["description"],i["descriptionEn"])}</p>'
    if i.get('url'): return f'<a class="resource-card available" href="{url(i["url"])}">{content}<span class="resource-action">前往網站 <span lang="en">Visit website</span> ↗</span></a>'
    return f'<article class="resource-card">{content}<span class="resource-status">{e(i.get("status","正式網址待補"))} · {e(i.get("statusEn","Link pending"))}</span></article>'
def header(p,active):
    nav=''.join(f'<a href="{page_href(s["id"],p)}"'+(' aria-current="page"' if active==s['id'] else '')+f'>{bi(s["zh"],s["en"])}</a>' for s in sections if s['id']!='resources')
    return f'''<a class="skip" href="#main">跳至主要內容 / Skip to content</a>
<header class="site-header"><div class="utility"><div class="container utility-inner"><span>華江斯坦君憲國 · Sultanate of Huajiangstan</span><div class="utility-actions"><button type="button" class="language-order" hidden aria-pressed="false" aria-label="English first / 英文優先">English first</button><a href="{p}pages/contact.html">聯絡政府 Contact</a></div></div></div>
<div class="container identity"><a class="brand" href="{p}index.html"><img src="{p}assets/images/emblem.png" alt="華江斯坦國徽" width="64" height="58"><div>{bi(site['name'],site['nameEn'])}</div></a><div class="identity-actions"><img class="flag" src="{p}assets/images/flag.png" alt="華江斯坦國旗" width="66" height="41"><button class="search-trigger" type="button" aria-label="搜尋網站 Search website"><span class="search-icon" aria-hidden="true"></span><span class="search-label">搜尋 Search</span></button><button class="menu-trigger" type="button" aria-controls="navigation" aria-expanded="false"><span aria-hidden="true">☰</span><span>選單 Menu</span></button></div></div>
<nav id="navigation" class="nav" aria-label="主要導覽 Main navigation"><div class="container nav-inner">{nav}</div></nav></header>'''
def https_url(value):
    return isinstance(value,str) and urlparse(value).scheme=='https' and bool(urlparse(value).hostname)
def visitor_counter():
    counter=site.get('visitorCounter',{})
    image,page=counter.get('imageUrl'),counter.get('pageUrl')
    if not (https_url(image) and https_url(page)):
        return f'<p class="counter-status">{bi("統計尚未啟用","Not yet active")}</p>'
    return f'<div class="visitor-counter"><a href="{url(page)}"><img src="{url(image)}" alt="Flag Counter" border="0"></a></div><p class="counter-note">{bi("依連線地區估算，非國籍。","Estimated by connection region, not nationality.")} <a href="https://flagcounter.com/privacy.html">Flag Counter 隱私政策 · Privacy</a></p>'
def portal_icon(kind,label):
    return f'<span class="portal-icon icon-{e(kind)}" aria-hidden="true">{e(label)}</span>'
def contact_buttons(items,cls):
    marks={'Facebook':('facebook','f'),'Instagram':('instagram',''),'Threads':('threads','@'),'TikTok':('tiktok','♪'),'Discord':('discord','DC'),'X / Twitter':('x','X'),'YouTube':('youtube','')}
    buttons=[]
    for item in items:
        name=item['name']; href=item.get('url')
        kind,label=marks.get(name,('default','↗'))
        icon=f'<span class="portal-icon social-icon brand-{kind}" aria-hidden="true"><span class="brand-crop"><img src="../assets/images/social/{kind}.webp" alt="" width="42" height="42"></span></span>' if name in marks else portal_icon(kind,label)
        if https_url(href):
            buttons.append(f'<a class="contact-button platform-{kind}" href="{url(href)}">{icon}<span class="portal-copy">{e(name)}</span><span class="portal-arrow" aria-hidden="true">↗</span></a>')
        else:
            buttons.append(f'<button class="contact-button contact-pending platform-{kind}" type="button" disabled>{icon}<span class="portal-copy">{e(name)}<small>{bi("連結待補","Link pending")}</small></span></button>')
    return f'<div class="contact-grid {cls}">'+''.join(buttons)+'</div>'
def contact_body():
    mail=portal_icon("mail","")
    return f'<section class="container section contact-section"><div class="contact-mail"><div class="contact-button email-button email-display">{mail}<span class="portal-copy"><strong>{bi("政府電子郵件","Government email")}</strong><small id="government-email">{e(site["email"])}</small></span><button class="email-copy" type="button" data-copy-email="{url(site["email"])}" aria-label="複製政府電子郵件 Copy government email">{bi("複製","Copy")}</button></div><p class="copy-status" id="email-copy-status" role="status" aria-live="polite"></p></div><section class="contact-group" id="official-channels"><h2>{bi("國家官方社群","Official channels")}</h2>{contact_buttons(site["social"],"official-links")}</section><section class="contact-group" id="media-channels"><h2>{bi("華江斯坦電訊報","The Telegraph of Huajiangstan")}</h2>{contact_buttons(site["mediaSocial"],"media-links")}</section></section>'
def holiday_calendar():
    data=read('holidays')
    labels={'national':('全國假期','National holiday'),'state':('州內節日','State holiday'),'commemorative':('紀念日（不放假）','Commemoration (no holiday)'),'religious':('宗教期間','Religious period')}
    def date_text(start,end):
        a=datetime.fromisoformat(start);b=datetime.fromisoformat(end) if end else None
        zh=f'{a.month}月{a.day}日';en=a.strftime('%b ') + str(a.day)
        if b:
            zh+=f' – {b.day}日' if a.month==b.month else f' – {b.month}月{b.day}日'
            en+=f'–{b.day}' if a.month==b.month else f' – {b.strftime("%b ")}{b.day}'
        return bi(zh,en)
    legend=''.join(f'<span class="holiday-kind kind-{k}">{bi(*v)}</span>' for k,v in labels.items())
    rows=[]
    for i,x in enumerate(data['entries'],1):
        rows.append(f'<tr id="holiday-{i:02}" class="holiday-row"><td>{date_text(x["start"],x["end"])}</td><td>{bi(x["zh"],x["en"])}</td><td><span class="holiday-kind kind-{e(x["kind"])}">{bi(*labels[x["kind"]])}</span></td></tr>')
    return f'<section class="service-holidays" id="holidays">{title("2027年公眾假期一覽表","Public Holidays of Huajiangstan 2027")}<div class="holiday-legend">{legend}</div><div class="holiday-scroll"><table class="holiday-table"><thead><tr><th scope="col">{bi("日期","Date")}</th><th scope="col">{bi("節日及紀念日","Holiday / observance")}</th><th scope="col">{bi("性質","Category")}</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>'

def service_body(section):
    icons={"nationality":("id",""),"diplomatic-application":("globe",""),"laws":("book",""),"travel":("compass",""),"missions":("building",""),"contact-government":("mail","")}
    def service_link(x):
        href=x['url']; external=https_url(href); href=href if external else '../'+href
        icon=portal_icon(*icons[x["id"]])
        return f'<a class="service-entry" id="{e(x["id"])}" href="{url(href)}">{icon}<span class="service-entry-copy"><strong>{bi(x["zh"],x["en"])}</strong><small>{bi(x["source"],x["sourceEn"])}</small></span><span class="portal-arrow" aria-hidden="true">{"↗" if external else "→"}</span></a>'
    groups=[]
    for group,zh,en in [('application','申請與行政事務','Applications and administration'),('information','資訊查詢與聯絡','Information and contact')]:
        cards=''.join(service_link(x) for x in section['links'] if x['group']==group)
        groups.append(f'<section class="service-group">{title(zh,en)}<div class="service-grid service-{group}">{cards}</div></section>')
    one=section.get('oneStopUrl')
    portal=ext(one,'一站式公共服務系統','One-stop public services','directory-link') if https_url(one) else ''
    notice=bi('本網站僅提供服務入口，不收集申請資料；部分表單可能需要 Google 帳戶。','This portal provides service links only and does not collect application data. Some forms may require a Google account.')
    return '<section class="container section service-directory">'+portal+''.join(groups)+holiday_calendar()+f'<p class="service-notice">{notice}</p></section>'
def footer(p):
    updated=UPDATED_AT.strftime("%Y-%m-%d %H:%M")
    time=f'<time class="last-updated" datetime="{UPDATED_AT.isoformat()}">{updated} (UTC+8)</time>'
    return f'''<footer class="footer"><div class="container footer-grid"><div><div class="footer-brand"><img src="{p}assets/images/flag.png" alt="國旗 National flag" width="54" height="34"><div>{bi(site['country'],site['countryEn'])}</div></div><p>{bi("本網站由華江斯坦君憲國政府負責維護","Maintained by the Government of the Sultanate of Huajiangstan.")}</p><p><a href="{p}pages/contact.html">{bi("聯絡我們","Contact us")}</a></p></div><div><h3>{bi("網站資訊","Website information")}</h3><p><a href="{url(site['oldSite'])}">原政府資訊網 · Previous website ↗</a></p><p><a href="{p}pages/resources.html">國家資源 · National resources</a></p><p class="version">v{e(site['version'])}</p><p class="updated-label">{bi("最後更新","Last updated")}{time}</p></div><div class="visitor-panel"><h3>{bi("來訪地區統計","Visitors by country or region")}</h3>{visitor_counter()}</div></div><div class="container footer-bottom"><span>© 華江斯坦君憲國政府 · Government of Huajiangstan</span><a href="#top">返回頂端 Back to top ↑</a></div></footer>'''
def layout(p,active,main,page_title):
    extra_js=f'<script defer src="{p}assets/js/home-v101.js?v=1.0.1"></script>' if active=="home" else ""
    intro='<div class="entry-intro" aria-hidden="true"><div class="entry-identity"><img src="assets/images/emblem.png" alt="" width="94" height="94" fetchpriority="high"><span>華江斯坦政府資訊網</span></div></div>' if active=="home" else ""
    return f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(page_title)} | {e(site['name'])}</title><meta name="description" content="華江斯坦政府資訊網：國家資訊、政府、外交、公共服務及官方社群。"><meta name="theme-color" content="#203b34"><link rel="icon" href="{p}assets/images/emblem.png" type="image/png"><link rel="stylesheet" href="{p}assets/css/main.css?v=1.0.1"><link rel="stylesheet" href="{p}assets/css/portal-v101.css"><script defer src="{p}assets/js/search-data.js?v=1.0.1"></script><script defer src="{p}assets/js/main.js?v=1.0.1"></script>{extra_js}</head><body id="top" data-base="{p}">{intro}{header(p,active)}<main id="main" tabindex="-1">{main}</main>{footer(p)}<dialog class="search-dialog" aria-labelledby="search-heading"><div class="search-top"><h2 id="search-heading">網站搜尋 <span lang="en">Site search</span></h2><button class="search-close" type="button" aria-label="關閉 Close">×</button></div><label for="site-search">輸入關鍵字 Enter a keyword</label><input id="site-search" type="search" placeholder="外交、國旗、government…" autocomplete="off"><div id="search-results" aria-live="polite"></div></dialog></body></html>'''
p=''
hero=site['hero'][0]; motto_zh=e(site['motto'].replace('，','，\n')); motto=f'<span class="bilingual"><span lang="zh-Hant">{motto_zh}</span><span lang="{e(site.get("mottoLang","en"))}">{e(site["mottoEn"])}</span></span>'; facts=''.join(f'<div class="fact"><strong>{e(x["value"])}</strong>{bi(x["zh"],x["en"])}</div>' for x in site['facts'])
quick=''.join(f'<a class="quick-item" href="{href}"><span class="quick-mark" aria-hidden="true">{portal_icon(symbol,"")}</span>{bi(zh,en)}<span class="arrow" aria-hidden="true">→</span></a>' for href,symbol,zh,en in [('https://huajiangstan.github.io/index.html','book','法規查詢','Laws & archives'),('pages/foreign.html','globe','外交事務','Diplomatic affairs'),(next(x['url'] for sec in sections if sec['id']=='services' for x in sec['links'] if x['id']=='nationality'),'id','國籍申請','Nationality'),('pages/services.html#holidays','calendar','公眾假期','Public holidays')])
trivia=read("trivia")
home=f'''<section class="hero"><div class="container hero-grid"><div class="hero-copy"><div class="hero-rule"></div><h1>{motto}</h1><div class="hero-actions">{internal('pages/about.html','認識華江斯坦','About Huajiangstan','primary-button')}</div></div><div class="hero-art"><img src="{url(hero['image'])}" alt="{url(hero['alt'])}" width="2048" height="1307" fetchpriority="high"></div></div></section>
<section class="facts-section"><div class="container facts-inner"><div class="facts-intro"><img src="assets/images/flag.png" alt="華江斯坦國旗" width="105" height="65">{title('國家概況','National profile')}</div><div class="facts-grid">{facts}</div></div></section>
{weather_panel(bi,e,site)}
<section class="quick-section container" aria-label="快捷入口 Quick access"><div class="quick-grid">{quick}</div></section>
{trivia_panel(trivia,bi,e,ext)}
<section class="container section"><div class="section-heading">{title('探索國家資源','National resources')}{internal('pages/resources.html','所有資源','All resources','text-link')}</div><div class="resources-grid">{''.join(resource_card(i) for i in institutions)}</div></section>'''
(ROOT/'index.html').write_text(layout('','home',home,site['name']),encoding='utf-8')
for s in sections:
    ident=s['id']; intro=heading(s['zh'],s['en'],s['intro'],s['introEn'])
    if ident in ('about','palace','government','foreign'):
        continue
    if ident=='contact':
        body=contact_body()
    elif ident=='services':
        body=service_body(s)
    elif ident=='resources':
        body='<section class="container section resources-grid">'+''.join(f'<div id="{e(i["id"])}">{resource_card(i,"../")}</div>' for i in institutions)+'</section>'
    else:
        raise ValueError('Unexpected section '+ident)
    (ROOT/'pages'/f'{ident}.html').write_text(layout('../',ident,intro+body,s['zh']),encoding='utf-8')
# Retired news route: old bookmarks reach the official channels, without a news page.
(ROOT/'pages/news.html').write_text('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0; url=contact.html#official-channels"><title>官方社群 · Official channels</title></head><body><main><h1>官方社群 · Official channels</h1><p><a href="contact.html#official-channels">前往官方資訊發布渠道 · Go to official channels</a></p></main></body></html>',encoding='utf-8')
dip_index=build_diplomacy(read('diplomacy'),bi,ext,internal,title,heading,layout,ROOT,e)
gov_index=build_government(read('government'),bi,ext,internal,title,heading,layout,ROOT,e)
country_index=build_country(read('country'),next(s['links'] for s in sections if s['id']=='about'),bi,ext,internal,title,heading,layout,ROOT,e,media)
royal_index=build_royal(read('royal'),bi,ext,internal,title,layout,ROOT,e,media)
index=[{'title':site['name'],'en':site['nameEn'],'href':'index.html','keywords':'首頁 home 國旗 國徽'}]
for s in sections:
    if s['id']=='about': continue
    index.append({'title':s['zh'],'en':s['en'],'href':f'pages/{s["id"]}.html','keywords':s['intro']+' '+s['introEn']})
    if s['id']=='government': continue
    index.extend({'title':a['zh'],'en':a['en'],'href':a['url'],'keywords':s['zh']} for a in s['links'])
index.extend(country_index)
index.append({'title':'微國家百科：華江斯坦君憲國','en':'Micropedia: Sultanate of Huajiangstan','href':read('country')['micropediaUrl'],'keywords':'華江斯坦 百科 國家概況'})
index.append({'title':'2027年公眾假期','en':'Public holidays 2027','href':'pages/services.html#holidays','keywords':'假期 節日 紀念日 holiday calendar'})
index.extend({'title':x['zh'],'en':x['en'],'href':f'pages/services.html#holiday-{i:02}','keywords':'2027 '+x['start']+' 公眾假期 holiday'} for i,x in enumerate(read('holidays')['entries'],1))
index.extend(gov_index)
index.extend(dip_index)
index.extend(royal_index)
index.extend({'title':'國家官方 '+n['name'],'en':'Official '+n['name'],'href':n['url'],'keywords':'社群 聯絡 政府 social media official'} for n in site['social'] if n.get('url'))
index.extend({'title':'電訊報 '+n['name'],'en':'The Telegraph '+n['name'],'href':n['url'],'keywords':'媒體 新聞 報導 news media'} for n in site['mediaSocial'])
index.extend({'title':n['zh'],'en':n['en'],'href':'pages/resources.html#'+n['id'],'keywords':n['description']+' '+n['descriptionEn']} for n in institutions)
index.append({'title':'柳德波利亞一週天氣','en':'Lyudpolya weekly forecast','href':'index.html#weather','keywords':'七日 天氣 三峽 weather forecast'})
index.extend({'title':x['zh'],'en':x['en'],'href':'index.html#'+x['id'],'keywords':'無用小知識 Useless Trivia '+x['body']+' '+x['bodyEn']} for x in trivia)
write_seo(ROOT,site,UPDATED_AT)
(ROOT/'assets/js/search-data.js').write_text('window.SEARCH_INDEX = '+json.dumps(index,ensure_ascii=False)+';\n',encoding='utf-8')
print('Generated',len(list((ROOT/'pages').glob('*.html')))+1,'pages and',len(index),'search records.')
